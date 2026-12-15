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

    def tearDown(self):
        if os.path.exists(self.temp_filename):
            os.remove(self.temp_filename)
