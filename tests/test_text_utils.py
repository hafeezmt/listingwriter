import unittest

from text_utils import clean, fix_price


class FixPriceTest(unittest.TestCase):
    def test_adds_naira_to_bare_number(self):
        self.assertEqual(fix_price("1500000"), "₦1500000")

    def test_keeps_existing_symbol(self):
        self.assertEqual(fix_price("₦2,000,000"), "₦2,000,000")

    def test_keeps_number_with_commas(self):
        self.assertEqual(fix_price("120,000,000"), "₦120,000,000")

    def test_strips_surrounding_space(self):
        self.assertEqual(fix_price("  500000  "), "₦500000")

    def test_empty_values(self):
        self.assertEqual(fix_price(""), "")
        self.assertEqual(fix_price("   "), "")
        self.assertEqual(fix_price(None), "")

    def test_text_without_leading_digit_is_untouched(self):
        self.assertEqual(fix_price("Negotiable"), "Negotiable")


class CleanTest(unittest.TestCase):
    def test_removes_guillemets_and_code_fences(self):
        self.assertEqual(clean("«hello```"), "hello")

    def test_strips_whitespace(self):
        self.assertEqual(clean("  hello  "), "hello")

    def test_keeps_normal_text(self):
        self.assertEqual(clean("3 bedroom flat"), "3 bedroom flat")

    def test_none(self):
        self.assertEqual(clean(None), "")


if __name__ == "__main__":
    unittest.main()
