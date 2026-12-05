"""A commander-only career must produce a regular, deployable pilot (#54)."""
import unittest

from savefile import Pilot, read_fstring_payload
from test_pilot_import import PilotHarness, _pilot_element
from ue_property import Reader, Writer, read_property_list, write_property_list


def serialized(element):
    writer = Writer()
    write_property_list(writer, element)
    return writer.bytes()


class PilotCreationTests(unittest.TestCase):
    def test_commander_only_donor_keeps_commander_and_unlocks_new_pilot(self):
        commander = _pilot_element('MASON', 'EMechWarriorPlayerSlot::Player1', b'c' * 16)
        before = serialized(commander)
        save = PilotHarness([commander])
        added = save.add_pilot('L1')
        reread = Pilot(read_property_list(Reader(serialized(added.element))))
        self.assertFalse(reread.is_commander)
        self.assertEqual(read_fstring_payload(reread.element.get('LockedPlayerSlot').raw_payload),
                         'EMechWarriorPlayerSlot::None')
        self.assertNotEqual(reread.persona_id, b'c' * 16)
        self.assertEqual(reread.callsign, 'L1')
        self.assertEqual(serialized(commander), before)
        self.assertEqual(save.roster.count, 2)

    def test_regular_donor_is_preferred_and_each_new_pilot_has_unique_identity(self):
        save = PilotHarness([
            _pilot_element('MASON', 'EMechWarriorPlayerSlot::Player1', b'c' * 16),
            _pilot_element('REGULAR', 'EMechWarriorPlayerSlot::None', b'r' * 16),
        ])
        before = [serialized(p.element) for p in save.pilots()]
        added = [save.add_pilot(name) for name in ('ONE', 'TWO')]
        self.assertTrue(all(not p.is_commander for p in added))
        self.assertEqual(len({p.persona_id for p in save.pilots()}), 4)
        self.assertEqual([serialized(p.element) for p in save.pilots()[:2]], before)

    def test_empty_roster_reports_missing_template_without_mutating_roster(self):
        save = PilotHarness()
        with self.assertRaisesRegex(ValueError, 'template'):
            save.add_pilot('NEW')
        self.assertEqual(save.roster.elements, [])
        self.assertEqual(save.roster.count, 0)


if __name__ == '__main__':
    unittest.main()
