import unittest
import os
from bdpackage.registry import Person, VIPContact, BirthdayRegistry


class TestRegistryModule(unittest.TestCase):
    def setUp(self):
        self.temp_filename = "test_birthdays_temp.csv"
        # Write test cases (some with notes, some without, some invalid)
        with open(self.temp_filename, mode="w", encoding="utf-8") as f:
            f.write("Name,Birthday,Notes\n")
            f.write("Ada Lovelace,12/10/1815,\n")                   # Valid Person
            f.write("Donald Trump,06/14/1946,US President\n")       # Valid VIPContact
            f.write("Albert,03/14/1879,\n")                         # Invalid name
            f.write("Tim Berners-Lee,invalid-date,Inventor\n")      # Invalid date

    def test_smoke_person_and_vip(self):
        p = Person("Edsger Dijkstra", "11/05/1930")
        self.assertEqual(p.get_name(), "Edsger Dijkstra")
        self.assertEqual(p.get_birthday(), "11/05/1930")
        self.assertEqual(str(p), "Edsger Dijkstra's birthday is 11/05/1930")

        v = VIPContact("Donald Trump", "06/14/1946", "US President")
        self.assertEqual(v.get_name(), "Donald Trump")
        self.assertEqual(v.get_birthday(), "06/14/1946")
        self.assertEqual(v.get_notes(), "US President")
        self.assertEqual(
            str(v),
            "Donald Trump's birthday is 06/14/1946. | Notes: US President",
        )

    def test_static_validation_methods(self):
        # validate_name: more than 3 characters and containing a space
        self.assertTrue(BirthdayRegistry.validate_name("Albert Einstein"))
        self.assertTrue(BirthdayRegistry.validate_name("Ada Lovelace"))
        self.assertFalse(BirthdayRegistry.validate_name("Albert"))
        self.assertFalse(BirthdayRegistry.validate_name("Al"))
        self.assertFalse(BirthdayRegistry.validate_name(""))

        # validate_date: MM/DD/YYYY
        self.assertTrue(BirthdayRegistry.validate_date("12/10/1815"))
        self.assertTrue(BirthdayRegistry.validate_date("02/29/2000"))
        self.assertFalse(BirthdayRegistry.validate_date("invalid-date"))
        self.assertFalse(BirthdayRegistry.validate_date("13/10/1815"))
        self.assertFalse(BirthdayRegistry.validate_date("02/30/2000"))
        self.assertFalse(BirthdayRegistry.validate_date(""))

    def tearDown(self):
        if os.path.exists(self.temp_filename):
            os.remove(self.temp_filename)
