"""Friendly trait presentation must retain exact asset identities and resize."""
from types import SimpleNamespace
import tkinter as tk
import unittest
from unittest.mock import Mock, patch

from gui import EditorApp, SearchablePicker, SearchChoiceDialog
import trait_catalog


class TraitPresentationTests(unittest.TestCase):
    def test_unknown_traits_have_honest_fallback_and_known_traits_have_help(self):
        self.assertIn('No description available', trait_catalog.help_text('Unknown_ModdedTrait'))
        self.assertIn('Community reference', trait_catalog.help_text('SpeedDemon_PilotTrait'))
        self.assertIn('12.5%', trait_catalog.help_text('SpeedDemon_PilotTrait'))
        with patch.dict(trait_catalog._DETAILS, {'SpeedDemon_PilotTrait': {'description': 'Mod-specific effect'}}):
            self.assertIn('Mod-specific effect', trait_catalog.help_text('SpeedDemon_PilotTrait'))
            self.assertNotIn('12.5%', trait_catalog.help_text('SpeedDemon_PilotTrait'))

    def test_remove_uses_underlying_asset_instead_of_friendly_row_text(self):
        pilot = SimpleNamespace(traits=lambda: ['Actual_Asset'], callsign='TEST')
        save = Mock()
        save.pilots.return_value = [pilot]
        app = SimpleNamespace(_guard=lambda: True, _selected_pilot_index=lambda: 0,
                              save=save, pilot_trait_list=Mock(),
                              _refresh_pilot_traits=Mock(), status=Mock())
        app.pilot_trait_list.curselection.return_value = (0,)
        app.pilot_trait_list.get.return_value = 'A readable name'
        EditorApp.on_remove_pilot_trait(app)
        save.remove_pilot_trait.assert_called_once_with(pilot, 'Actual_Asset')


class TraitPickerUiTests(unittest.TestCase):
    def setUp(self):
        if self._testMethodName == 'test_pilot_trait_list_shows_six_friendly_rows':
            return  # This test creates an EditorApp root instead.
        self.root = tk.Tk()
        self.root.geometry('600x500')
        self.root.update()

    def tearDown(self):
        self.root.update_idletasks()
        self.root.destroy()

    def test_resize_filter_details_and_duplicate_label_return_exact_asset(self):
        var = tk.StringVar(self.root, '')
        picker = SearchablePicker(self.root, textvariable=var, width=24, title='Traits',
                                  labeler=lambda value: value.split(' -- ')[0],
                                  details=lambda value: 'Effect for ' + value)
        picker['values'] = ('Shared name -- FirstAsset', 'Shared name -- SecondAsset')
        picker.pack()
        observations = []

        def choose():
            try:
                dialog = next(w for w in self.root.winfo_children() if isinstance(w, SearchChoiceDialog))
                dialog.update()
                before = dialog.results.winfo_width(), dialog.results.winfo_height()
                dialog.geometry(f'{dialog.winfo_width() + 300}x{dialog.winfo_height() + 180}')
                dialog.update()
                observations.append((before, (dialog.results.winfo_width(), dialog.results.winfo_height())))
                self.assertEqual(dialog.results.get(0, 'end'), ('Shared name', 'Shared name'))
                dialog.query.set('SecondAsset')  # Hidden IDs are still searchable.
                self.assertEqual(dialog.results.size(), 1)
                self.assertIn('SecondAsset', dialog.detail_var.get())
                dialog.show_ids.set(True)
                dialog._redraw()
                self.assertEqual(dialog.results.get(0), 'Shared name -- SecondAsset')
                dialog.show_ids.set(False)
                dialog._redraw()
                dialog.tooltip.show(0, 20, 20)
                self.assertIsNotNone(dialog.tooltip.window)
                dialog.tooltip.hide()
                dialog.ok()
            except Exception as exc:
                observations.append(exc)
                dialog.cancel()

        self.root.after(100, choose)
        picker._browse()
        self.assertEqual(len(observations), 1, observations)
        before, after = observations[0]
        self.assertGreater(after[0], before[0] + 200)
        self.assertGreater(after[1], before[1] + 100)
        self.assertEqual(var.get(), 'Shared name')
        self.assertEqual(picker.resolved_value(), 'Shared name -- SecondAsset')
        self.assertIsNone(self.root.grab_current())

    def test_ambiguous_typed_label_requires_choice_but_raw_assets_still_work(self):
        var = tk.StringVar(self.root, 'Shared name')
        picker = SearchablePicker(self.root, textvariable=var, width=24, title='Traits',
                                  labeler=lambda value: value.split(' -- ')[0])
        picker['values'] = ('Shared name -- FirstAsset', 'Shared name -- SecondAsset')
        self.assertIsNone(picker.resolved_value())
        var.set('Custom_ModTrait')
        self.assertEqual(picker.resolved_value(), 'Custom_ModTrait')

    def test_pilot_trait_list_shows_six_friendly_rows(self):
        with patch('gui.load_pref', side_effect=lambda key, default=None:
                   False if key == 'check_updates' else 'en' if key == 'language' else default):
            app = EditorApp()
        self.root = app
        assets = [asset for asset, label in trait_catalog.PILOT_TRAITS[:6]]
        app._refresh_pilot_traits(SimpleNamespace(traits=lambda: assets))
        app.update()
        self.assertEqual(int(app.pilot_trait_list.cget('height')), 6)
        self.assertEqual(app.pilot_trait_list.get(0, 'end'),
                         tuple(trait_catalog.friendly_name(asset) for asset in assets))
        self.assertEqual(app._pilot_trait_assets, assets)


if __name__ == '__main__':
    unittest.main()
