import json
import os
import tempfile
import unittest

from history import MAX_ENTRIES, load_history, save_entry


class HistoryTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.folder.name, "history.json")

    def tearDown(self):
        self.folder.cleanup()

    def test_missing_file_is_empty(self):
        self.assertEqual(load_history(self.path), [])

    def test_roundtrip(self):
        save_entry({"full": "a", "whatsapp": "b"}, self.path, created="2026-01-01")
        history = load_history(self.path)
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0]["created"], "2026-01-01")
        self.assertEqual(history[0]["posts"]["full"], "a")

    def test_newest_first(self):
        save_entry({"full": "old"}, self.path, created="1")
        save_entry({"full": "new"}, self.path, created="2")
        self.assertEqual(load_history(self.path)[0]["posts"]["full"], "new")

    def test_invalid_json_is_empty(self):
        with open(self.path, "w", encoding="utf-8") as file:
            file.write("not json")
        self.assertEqual(load_history(self.path), [])

    def test_non_list_json_is_empty(self):
        with open(self.path, "w", encoding="utf-8") as file:
            json.dump({"posts": []}, file)
        self.assertEqual(load_history(self.path), [])

    def test_history_is_capped(self):
        for index in range(MAX_ENTRIES + 5):
            save_entry({"full": str(index)}, self.path, created=str(index))
        self.assertEqual(len(load_history(self.path)), MAX_ENTRIES)

    def test_creates_missing_folder(self):
        nested = os.path.join(self.folder.name, "a", "b", "history.json")
        save_entry({"full": "x"}, nested)
        self.assertTrue(os.path.exists(nested))


if __name__ == "__main__":
    unittest.main()
