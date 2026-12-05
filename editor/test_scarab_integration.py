"""Regression tests for Scarab version compatibility helpers."""
import unittest
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

import scarab_integration


class ScarabVersionTests(unittest.TestCase):
    def test_release_and_newer_versions_are_parsed(self):
        self.assertEqual(scarab_integration._version_tuple("scarab 1.7.4"), (1, 7, 4))
        self.assertGreater(
            scarab_integration._version_tuple("scarab v1.7.5"),
            scarab_integration._version_tuple(scarab_integration.MINIMUM_SCARAB),
        )

    def test_older_and_unknown_versions_are_distinct(self):
        self.assertLess(
            scarab_integration._version_tuple("scarab 1.7.3"),
            scarab_integration._version_tuple(scarab_integration.MINIMUM_SCARAB),
        )
        self.assertIsNone(scarab_integration._version_tuple("not a version"))


class BundledScarabTests(unittest.TestCase):
    def test_bundle_stages_in_writable_folder_and_validates_generated_catalogs(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            source = root / 'install' / 'bundled' / 'scarab'
            source.mkdir(parents=True)
            files = {'scarab.exe': b'backend-fixture', 'THIRD_PARTY_LICENSES.html': b'notices'}
            for name, data in files.items():
                (source / name).write_bytes(data)
            (source / 'LICENSE.txt').write_text('MIT License')
            game = root / 'game'
            game.mkdir()
            trusted = root / 'trusted'
            trusted.mkdir()
            for name in scarab_integration.catalog_source.REQUIRED:
                (trusted / (name + '.json')).write_text('{}')
            expected = root / 'data' / 'MW5SaveEditor' / 'Scarab' / scarab_integration.BUNDLED_VERSION

            def execute(command, **kwargs):
                self.assertEqual(command[0], str(expected / 'scarab.exe'))
                self.assertEqual(kwargs['cwd'], str(expected))
                if '--version' in command:
                    return subprocess.CompletedProcess(command, 0, 'scarab 1.9.8', '')
                self.assertEqual(command[command.index('--catalog-input-dir') + 1], str(trusted))
                output = expected / command[command.index('--output') + 1]
                output.mkdir()
                for name in scarab_integration.catalog_source.REQUIRED:
                    (output / (name + '.json')).write_text('{}')
                return subprocess.CompletedProcess(command, 0, 'generated', '')

            with patch('scarab_integration.bundled_executable', return_value=str(source / 'scarab.exe')), \
                 patch.dict(os.environ, {'LOCALAPPDATA': str(root / 'data')}), \
                 patch.dict(scarab_integration.BUNDLED_FILES,
                            {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}, clear=True), \
                 patch('scarab_integration.subprocess.run', side_effect=execute) as run:
                output = scarab_integration.output_dir_for(str(source / 'scarab.exe'), 'catalog')
                result = scarab_integration.run_scarab(str(source / 'scarab.exe'), str(game), 'catalog', str(trusted))
                self.assertTrue(result.ok, result.message)
                self.assertEqual(result.output_dir, output)
                self.assertEqual(run.call_count, 2)
            self.assertEqual((expected / 'scarab.exe').read_bytes(), files['scarab.exe'])
            self.assertTrue((expected / 'LICENSE.txt').is_file())
            self.assertFalse((source / 'catalog').exists())

    def test_altered_bundle_is_rejected_before_execution(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / 'scarab.exe'
            source.write_bytes(b'changed')
            with patch('scarab_integration.bundled_executable', return_value=str(source)), \
                 patch.dict(scarab_integration.BUNDLED_FILES, {'scarab.exe': '0' * 64}, clear=True), \
                 patch('scarab_integration.catalog_source.is_valid', return_value=True), \
                 patch('scarab_integration.subprocess.run') as run:
                result = scarab_integration.run_scarab(str(source), folder, 'catalog', folder)
            self.assertFalse(result.ok)
            self.assertIn('verification', result.message)
            run.assert_not_called()

    def test_custom_executable_is_kept_and_missing_old_path_falls_back_to_bundle(self):
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder) / 'scarab.exe'
            custom.write_bytes(b'custom')
            with patch('scarab_integration.bundled_executable', return_value='bundled.exe'):
                self.assertEqual(scarab_integration.default_executable(str(custom)), str(custom))
                self.assertEqual(scarab_integration.default_executable('missing.exe'), 'bundled.exe')

    def test_known_unpatched_upstream_executable_migrates_to_fixed_bundle(self):
        with tempfile.TemporaryDirectory() as folder:
            custom = Path(folder) / 'scarab.exe'
            custom.write_bytes(b'old-official-fixture')
            with patch('scarab_integration.bundled_executable', return_value='bundled-fixed.exe'), \
                 patch('scarab_integration.UPSTREAM_EXECUTABLE_SHA256',
                       hashlib.sha256(custom.read_bytes()).hexdigest()):
                self.assertEqual(scarab_integration.default_executable(str(custom)), 'bundled-fixed.exe')


if __name__ == "__main__":
    unittest.main()
