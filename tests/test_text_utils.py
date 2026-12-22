import unittest

from text_utils import clean, expand_price, fix_price, format_contact, slugify, truncate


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

    def test_expands_shorthand(self):
        self.assertEqual(fix_price("1.5m"), "₦1,500,000")

    def test_expands_shorthand_with_suffix(self):
        self.assertEqual(fix_price("₦1.5m per year"), "₦1,500,000 per year")

    def test_text_without_leading_digit_is_untouched(self):
        self.assertEqual(fix_price("Negotiable"), "Negotiable")


class ExpandPriceTest(unittest.TestCase):
    def test_millions(self):
        self.assertEqual(expand_price("1.5m"), "1,500,000")

    def test_thousands(self):
        self.assertEqual(expand_price("850k"), "850,000")

    def test_billions(self):
        self.assertEqual(expand_price("2bn"), "2,000,000,000")

    def test_word_units(self):
        self.assertEqual(expand_price("1.5 million"), "1,500,000")

    def test_keeps_prefix_and_suffix(self):
        self.assertEqual(expand_price("₦1.5m per year"), "₦1,500,000 per year")

    def test_plain_amount_unchanged(self):
        self.assertEqual(expand_price("1,500,000"), "1,500,000")

    def test_none(self):
        self.assertEqual(expand_price(None), "")


class CleanTest(unittest.TestCase):
    def test_removes_guillemets_and_code_fences(self):
        self.assertEqual(clean("«hello```"), "hello")

    def test_strips_whitespace(self):
        self.assertEqual(clean("  hello  "), "hello")

    def test_keeps_normal_text(self):
        self.assertEqual(clean("3 bedroom flat"), "3 bedroom flat")

    def test_none(self):
        self.assertEqual(clean(None), "")


class SlugifyTest(unittest.TestCase):
    def test_lowercases_and_hyphenates(self):
        self.assertEqual(slugify("3 Bedroom Flat, Gombe!"), "3-bedroom-flat-gombe")

    def test_collapses_separators(self):
        self.assertEqual(slugify("A  --  B"), "a-b")

    def test_empty_falls_back(self):
        self.assertEqual(slugify(""), "listing")
        self.assertEqual(slugify(None), "listing")


class TruncateTest(unittest.TestCase):
    def test_short_text_is_unchanged(self):
        self.assertEqual(truncate("hello", 10), "hello")

    def test_long_text_gets_ellipsis(self):
        self.assertEqual(truncate("hello world", 8), "hello w…")

    def test_limit_is_respected(self):
        self.assertEqual(len(truncate("abcdefghij", 5)), 5)

    def test_non_positive_limit(self):
        self.assertEqual(truncate("hello", 0), "")

    def test_strips_whitespace(self):
        self.assertEqual(truncate("  hi  ", 5), "hi")

    def test_none(self):
        self.assertEqual(truncate(None, 5), "")


class FormatContactTest(unittest.TestCase):
    def test_joins_name_and_phone(self):
        self.assertEqual(format_contact("Ada", "080"), "Ada - 080")

    def test_keeps_one_part(self):
        self.assertEqual(format_contact("", "080"), "080")

    def test_falls_back(self):
        self.assertEqual(format_contact("", ""), "Not provided")
        self.assertEqual(format_contact(None, None), "Not provided")

    def test_strips_parts(self):
        self.assertEqual(format_contact("  Ada  ", " 080 "), "Ada - 080")


if __name__ == "__main__":
    unittest.main()
