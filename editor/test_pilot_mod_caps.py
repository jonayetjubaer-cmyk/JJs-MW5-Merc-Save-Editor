"""Applying POE-style caps must preserve valid values and reject invalid edits atomically."""
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from gui import EditorApp
from savefile import Pilot, SKILLS, CAPPED_SKILLS, write_int, build_text_property
from test_pilot_creation import serialized
from test_pilot_import import _pilot_element, _leaf, _struct
from ue_property import Property, Reader, Writer, read_property_list


class Value:
    def __init__(self, text):
        self.text = str(text)
    def get(self):
        return self.text
    def set(self, value):
        self.text = str(value)


def modded_pilot():
    element = _pilot_element('TEST', 'EMechWarriorPlayerSlot::None', b'p' * 16)
    element.get('PersonaData').decoded.properties.append(
        _leaf('FullName', 'TextProperty', build_text_property('Test Pilot')))
    element.properties.append(_leaf('SalaryCBills', 'IntProperty', write_int(10000)))
    skills = []
    for name in SKILLS:
        header = Writer()
        header.i64(1)
        header.fstring('None')
        header.write(b'\x00')
        skills.append(_struct(name, [
            _leaf('TotalExp', 'IntProperty', write_int(1000)),
            Property('SkillCap', 'ByteProperty', header.bytes(), b'\x1e'),
        ], 'PilotSkill'))
    element.properties.append(_struct('Skills', skills))
    return Pilot(element)


def app_for(pilot):
    values = {'callsign': pilot.callsign, 'full_name': pilot.full_name, 'salary': pilot.salary}
    values.update({f'skill_{name}': pilot.skill(name) for name in SKILLS})
    values.update({f'cap_{name}': pilot.skill_cap(name) for name in CAPPED_SKILLS})
    return SimpleNamespace(
        _guard=lambda: True, _selected_pilot_index=lambda: 0,
        save=SimpleNamespace(pilots=lambda: [pilot]),
        pilot_vars={key: Value(value) for key, value in values.items()},
        _load_pilot_stats=Mock(), _update_pilot_list_label=Mock(), status=Mock(),
    )


class ModdedCapsTests(unittest.TestCase):
    def test_unchanged_caps_above_ten_apply_without_changing_saved_bytes(self):
        pilot = modded_pilot()
        before = serialized(pilot.element)
        with patch('gui.messagebox.showerror') as error:
            EditorApp.on_apply_pilot(app_for(pilot))
        error.assert_not_called()
        self.assertEqual(serialized(pilot.element), before)

    def test_cap_255_and_xp_edits_survive_serialization(self):
        pilot = modded_pilot()
        app = app_for(pilot)
        app.pilot_vars['cap_Ballistics'].set(255)
        app.pilot_vars['skill_Energy'].set(54321)
        with patch('gui.messagebox.showerror') as error:
            EditorApp.on_apply_pilot(app)
        error.assert_not_called()
        reread = Pilot(read_property_list(Reader(serialized(pilot.element))))
        self.assertEqual(reread.skill_cap('Ballistics'), 255)
        self.assertEqual(reread.skill_cap('Missile'), 30)
        self.assertEqual(reread.skill('Energy'), 54321)

    def test_invalid_cap_and_unsupported_layout_do_not_apply_other_edits(self):
        for value in ('-1', '256', '1.5', 'invalid', 'unsupported'):
            with self.subTest(value=value):
                pilot = modded_pilot()
                if value == 'unsupported':
                    cap = pilot.element.get('Skills').decoded.get('HeatManagement').decoded.get('SkillCap')
                    cap.raw_payload = b'unsupported'
                before = serialized(pilot.element)
                app = app_for(pilot)
                app.pilot_vars['callsign'].set('CHANGED')
                if value != 'unsupported':
                    app.pilot_vars['cap_HeatManagement'].set(value)
                with patch('gui.messagebox.showerror') as error:
                    EditorApp.on_apply_pilot(app)
                error.assert_called_once()
                self.assertEqual(serialized(pilot.element), before)

    def test_fill_to_ten_keeps_higher_and_invalid_pending_caps(self):
        app = app_for(modded_pilot())
        app.pilot_vars['cap_Ballistics'].set('3')
        app.pilot_vars['cap_Energy'].set('invalid')
        EditorApp.on_max_caps(app)
        self.assertEqual(app.pilot_vars['cap_Ballistics'].get(), '10')
        self.assertEqual(app.pilot_vars['cap_Energy'].get(), 'invalid')
        self.assertEqual(app.pilot_vars['cap_Missile'].get(), '30')

    def test_integer_cap_representation_keeps_its_property_type_and_size(self):
        pilot = modded_pilot()
        skills = pilot.element.get('Skills').decoded
        node = skills.get('Ballistics').decoded
        original = node.get('SkillCap')
        node.properties[node.properties.index(original)] = _leaf('SkillCap', 'IntProperty', write_int(30))
        app = app_for(pilot)
        app.pilot_vars['cap_Ballistics'].set(40)
        with patch('gui.messagebox.showerror') as error:
            EditorApp.on_apply_pilot(app)
        error.assert_not_called()
        reread = Pilot(read_property_list(Reader(serialized(pilot.element))))
        cap = reread.element.get('Skills').decoded.get('Ballistics').decoded.get('SkillCap')
        self.assertEqual((cap.type, len(cap.raw_payload)), ('IntProperty', 4))
        self.assertEqual(reread.skill_cap('Ballistics'), 40)


if __name__ == '__main__':
    unittest.main()
