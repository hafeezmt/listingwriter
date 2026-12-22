import os
import unittest
from unittest import mock

import config
from prompts import TASKS


class SettingsTest(unittest.TestCase):
    def test_limits_cover_every_task(self):
        self.assertEqual(set(config.LIMITS), set(TASKS))

    def test_limits_are_positive(self):
        for task, limit in config.LIMITS.items():
            with self.subTest(task=task):
                self.assertGreater(limit, 0)

    def test_languages_are_unique(self):
        self.assertEqual(len(config.LANGUAGES), len(set(config.LANGUAGES)))

    def test_english_is_available(self):
        self.assertIn("English", config.LANGUAGES)


class EnvFloatTest(unittest.TestCase):
    def test_default_when_missing(self):
        with mock.patch.dict(os.environ, {}, clear=True):
            self.assertEqual(config._env_float("LISTINGWRITER_NOPE", 0.6), 0.6)

    def test_reads_value(self):
        with mock.patch.dict(os.environ, {"LISTINGWRITER_NOPE": "0.9"}):
            self.assertEqual(config._env_float("LISTINGWRITER_NOPE", 0.6), 0.9)

    def test_invalid_value_falls_back(self):
        with mock.patch.dict(os.environ, {"LISTINGWRITER_NOPE": "hot"}):
            self.assertEqual(config._env_float("LISTINGWRITER_NOPE", 0.6), 0.6)


if __name__ == "__main__":
    unittest.main()
