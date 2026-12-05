"""Exercise the built CLI with synthetic manual/Workshop mod metadata.

Uses the editor's trusted catalogs; no game or mod assets are distributed.
Run after tools/bundle_scarab.py. This also tests the editor's real wrapper.
"""
import gzip
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'editor'))
import scarab_integration


class BackendTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='scarab-load-order-')
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.game = self.root / 'steamapps/common/MW5/MW5Mercs'
        self.mods = self.game / 'Mods'
        self.mods.mkdir(parents=True)
        self.enabled = {}
        bundle = Path(scarab_integration.bundled_executable()).parent
        self.bin = self.root / 'backend'
        shutil.copytree(bundle, self.bin)
        self.exe = self.bin / 'scarab.exe'

    def mod(self, folder, raw_value, *, workshop=False, enabled=True):
        base = self.root / 'steamapps/workshop/content/784080' if workshop else self.mods
        target = base / folder
        target.mkdir(parents=True, exist_ok=True)
        text = '{"displayName":"Fixture"}' if raw_value is None else (
            '{"displayName":"Fixture","defaultLoadOrder":' + raw_value + '}')
        (target / 'mod.json').write_text(text, encoding='utf-8')
        self.enabled[folder] = {'bEnabled': enabled}
        (self.mods / 'modlist.json').write_text(json.dumps({'modStatus': self.enabled}), encoding='utf-8')
        return target / 'mod.json'

    def run_cli(self):
        return subprocess.run(
            [str(self.exe), '--mw5-dir', str(self.game), '--catalog-input-dir', str(ROOT / 'editor'),
             '--output', 'catalog', '--build-report'], capture_output=True, text=True, timeout=60,
            creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))

    def report(self):
        return json.loads((self.bin / 'catalog/catalog_build_report.json').read_text(encoding='utf-8'))

    def test_float_manual_and_workshop_orders_are_sorted_as_integers(self):
        paths = [self.mod('Manual36', '36.0'), self.mod('2507466797', '32.0', workshop=True),
                 self.mod('ZEqual36', '3.6e1')]
        before = [path.read_bytes() for path in paths]
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        mods = [source for source in self.report()['sources'] if source['load_order'] is not None]
        self.assertEqual([(row['source_name'], row['load_order']) for row in mods],
                         [('2507466797', 32), ('Manual36', 36), ('ZEqual36', 36)])
        self.assertEqual([path.read_bytes() for path in paths], before)
        for name in ('item_catalog', 'mech_catalog', 'trait_catalog', 'stock_templates'):
            self.assertTrue((self.bin / 'catalog' / (name + '.json.gz')).is_file())

    def test_fraction_overflow_and_string_fail_without_overwriting_good_catalogs(self):
        path = self.mod('Manual', '36')
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        before = {p.name: p.read_bytes() for p in (self.bin / 'catalog').iterdir()}
        for value in ('36.5', '2147483648.0', '36.000000000000000000001', '"36.0"'):
            with self.subTest(value=value):
                self.mod('Manual', value)
                result = self.run_cli()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('integer-valued JSON number', result.stderr)
                self.assertIn('mod.json', result.stderr)
                self.assertEqual({p.name: p.read_bytes() for p in (self.bin / 'catalog').iterdir()}, before)

    def test_integral_decimal_keeps_the_same_catalog_data_as_integer(self):
        self.mod('Manual', '36')
        first = self.run_cli()
        self.assertEqual(first.returncode, 0, first.stderr)
        files = ('item_catalog', 'mech_catalog', 'trait_catalog', 'stock_templates')
        def data():
            return {name: json.loads(gzip.decompress((self.bin / 'catalog' / (name + '.json.gz')).read_bytes()))
                    for name in files}
        before = data()
        self.mod('Manual', '36.0')
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(data(), before)

    def test_missing_and_null_still_report_missing_default_load_order(self):
        for value in (None, 'null'):
            with self.subTest(value=value):
                self.mod('Manual', value)
                result = self.run_cli()
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('defaultLoadOrder', result.stderr)
                self.assertNotIn('integer-valued JSON number', result.stderr)

    def test_editor_wrapper_stages_and_runs_the_patched_backend(self):
        self.mod('Manual36', '36.0')
        self.mod('2507466797', '32.0', workshop=True)
        with patch.dict('os.environ', {'LOCALAPPDATA': str(self.root / 'editor-data')}):
            result = scarab_integration.run_scarab(
                scarab_integration.bundled_executable(), str(self.game), 'catalog',
                str(ROOT / 'editor'), build_report=True)
        self.assertTrue(result.ok, result.message)
        self.assertIn(scarab_integration.BUNDLED_VERSION, result.output_dir)
        self.assertTrue((Path(result.output_dir) / 'catalog_build_report.json').is_file())


if __name__ == '__main__':
    unittest.main()
