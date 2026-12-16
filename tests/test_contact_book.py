
import unittest
import tempfile
from pathlib import Path
from unittest.mock import patch

from src import contact_book as module


class TestContactBook(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_file = module.DATA_FILE
        module.DATA_FILE = Path(self.temp_dir.name) / "contacts.json"
        self.book = module.ContactBook()

    def tearDown(self):
        module.DATA_FILE = self.original_file
        self.temp_dir.cleanup()

    def test_add_contact(self):
        result = self.book.add_contact(
            "Rahul", "9876543210", "rahul@gmail.com"
        )

        self.assertTrue(result)
        self.assertEqual(len(self.book.contacts), 1)

    def test_prevent_duplicate_phone(self):
        self.book.add_contact(
            "Rahul", "9876543210", "rahul@gmail.com"
        )

        result = self.book.add_contact(
            "Priya", "9876543210", "priya@gmail.com"
        )

        self.assertFalse(result)
        self.assertEqual(len(self.book.contacts), 1)

    def test_search_contact(self):
        self.book.add_contact(
            "Rahul", "9876543210", "rahul@gmail.com"
        )

        results = self.book.search_contact("rahul")

        self.assertEqual(len(results), 1)

    def test_update_contact(self):
        self.book.add_contact(
            "Rahul", "9876543210", "rahul@gmail.com"
        )

        result = self.book.update_contact(
            1, "Rahul Kumar", "9876543215", "rk@gmail.com"
        )

        self.assertTrue(result)
        self.assertEqual(
            self.book.contacts[0]["name"], "Rahul Kumar"
        )

    def test_delete_contact(self):
        self.book.add_contact(
            "Rahul", "9876543210", "rahul@gmail.com"
        )

        result = self.book.delete_contact(1)

        self.assertTrue(result)
        self.assertEqual(len(self.book.contacts), 0)

    def test_invalid_email(self):
        result = self.book.add_contact(
            "Rahul", "9876543210", "invalid-email"
        )

        self.assertFalse(result)

    def test_save_and_reload(self):
        self.book.add_contact(
            "Rahul", "9876543210", "rahul@gmail.com"
        )

        new_book = module.ContactBook()

        self.assertEqual(len(new_book.contacts), 1)
        self.assertEqual(
            new_book.contacts[0]["name"], "Rahul"
        )


if __name__ == "__main__":
    unittest.main()
