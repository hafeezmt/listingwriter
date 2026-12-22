import unittest

from config import LANGUAGES
from prompts import BASE_RULES, LANGUAGE_NOTES, TASKS, system_prompt, user_prompt


class SystemPromptTest(unittest.TestCase):
    def test_english_uses_base_rules_only(self):
        self.assertEqual(system_prompt("English"), BASE_RULES)

    def test_pidgin_note_is_added(self):
        self.assertIn("Nigerian Pidgin English", system_prompt("Nigerian Pidgin"))

    def test_hausa_note_is_added(self):
        self.assertIn("Hausa", system_prompt("Hausa"))

    def test_friendly_tone_note(self):
        self.assertIn("friendly", system_prompt("English", "Friendly").lower())

    def test_luxury_tone_note(self):
        self.assertIn("premium", system_prompt("English", "Luxury").lower())

    def test_professional_tone_adds_nothing(self):
        self.assertEqual(system_prompt("English", "Professional"), BASE_RULES)

    def test_unknown_tone_falls_back(self):
        self.assertEqual(system_prompt("English", "Angry"), BASE_RULES)

    def test_unknown_language_falls_back(self):
        self.assertEqual(system_prompt("Klingon"), BASE_RULES)

    def test_language_notes_only_reference_known_languages(self):
        self.assertLessEqual(set(LANGUAGE_NOTES), set(LANGUAGES))


class UserPromptTest(unittest.TestCase):
    def test_includes_task_and_details(self):
        text = user_prompt("full", "Location: Gombe")
        self.assertIn(TASKS["full"], text)
        self.assertIn("Property details:", text)
        self.assertIn("Location: Gombe", text)

    def test_every_task_has_a_template(self):
        self.assertEqual(set(TASKS), {"full", "whatsapp", "instagram"})


if __name__ == "__main__":
    unittest.main()
