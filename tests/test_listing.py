import unittest

from listing import POST_TYPES, ListingInputError, build_details, write_posts


def details(**overrides):
    values = dict(
        prop_type="Flat", location="Gombe", price="1500000",
        bedrooms=3, bathrooms=2, features="borehole",
        tone="Professional", agent_name="Ada", phone="080",
    )
    values.update(overrides)
    return build_details(**values)


class BuildDetailsTest(unittest.TestCase):
    def test_contains_form_values(self):
        text = details()
        self.assertIn("Property type: Flat", text)
        self.assertIn("Location: Gombe", text)
        self.assertIn("Bedrooms: 3", text)
        self.assertIn("Bathrooms: 2", text)
        self.assertIn("Features: borehole", text)

    def test_price_gets_naira_sign(self):
        self.assertIn("Price: ₦1500000", details())

    def test_existing_naira_sign_is_kept(self):
        self.assertIn("Price: ₦2,000", details(price="₦2,000"))

    def test_contact_joins_name_and_phone(self):
        self.assertIn("Contact: Ada - 080", details())

    def test_contact_falls_back(self):
        self.assertIn("Contact: Not provided", details(agent_name="", phone=""))

    def test_optional_fields_have_defaults(self):
        text = details(prop_type="", features="", tone="")
        self.assertIn("Property type: House", text)
        self.assertIn("Features: Not given", text)
        self.assertIn("Tone: Professional", text)

    def test_values_are_stripped(self):
        text = details(location="  Gombe  ", agent_name="  Ada  ")
        self.assertIn("Location: Gombe", text)
        self.assertIn("Contact: Ada - 080", text)

    def test_numeric_strings_are_accepted(self):
        text = details(bedrooms="3", bathrooms="2.0")
        self.assertIn("Bedrooms: 3", text)
        self.assertIn("Bathrooms: 2", text)

    def test_missing_location_or_price_is_rejected(self):
        for field in ("location", "price"):
            with self.subTest(field=field):
                with self.assertRaises(ListingInputError):
                    details(**{field: ""})

    def test_blank_location_is_rejected(self):
        with self.assertRaises(ListingInputError):
            details(location="   ")

    def test_non_numeric_rooms_are_rejected(self):
        with self.assertRaises(ListingInputError):
            details(bedrooms="many")

    def test_negative_rooms_are_rejected(self):
        with self.assertRaises(ListingInputError):
            details(bathrooms=-1)


class WritePostsTest(unittest.TestCase):
    def test_asks_for_every_post_type(self):
        calls = []

        def fake_ask(task, text, language):
            calls.append((task, text, language))
            return f"{task} post"

        result = write_posts("Details", "Hausa", fake_ask)

        self.assertEqual(set(result), set(POST_TYPES))
        self.assertEqual(result["whatsapp"], "whatsapp post")
        self.assertEqual([c[0] for c in calls], list(POST_TYPES))
        self.assertTrue(all(c[1] == "Details" and c[2] == "Hausa"
                            for c in calls))


if __name__ == "__main__":
    unittest.main()
