import unittest

from config import LANGUAGES, PROPERTY_TYPES, TONES
from examples import EXAMPLES, EXAMPLE_LABELS


class ExamplesTest(unittest.TestCase):
    def test_labels_match_rows(self):
        self.assertEqual(len(EXAMPLE_LABELS), len(EXAMPLES))

    def test_every_row_has_all_form_fields(self):
        for row in EXAMPLES:
            with self.subTest(row=row[:2]):
                self.assertEqual(len(row), 10)

    def test_rows_use_known_options(self):
        for row in EXAMPLES:
            prop_type, _, _, bedrooms, bathrooms, _, tone, language, _, _ = row
            with self.subTest(row=row[1]):
                self.assertIn(prop_type, PROPERTY_TYPES)
                self.assertIn(tone, TONES)
                self.assertIn(language, LANGUAGES)
                self.assertIsInstance(bedrooms, int)
                self.assertIsInstance(bathrooms, int)
                self.assertGreaterEqual(bedrooms, 0)
                self.assertGreaterEqual(bathrooms, 0)


if __name__ == "__main__":
    unittest.main()
