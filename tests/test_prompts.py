import unittest

from prompts import BASE_RULES, TASKS, system_prompt, user_prompt


class SystemPromptTest(unittest.TestCase):
    def test_english_uses_base_rules_only(self):
        self.assertEqual(system_prompt("English"), BASE_RULES)

    def test_pidgin_note_is_added(self):
        self.assertIn("Nigerian Pidgin English", system_prompt("Nigerian Pidgin"))

    def test_hausa_note_is_added(self):
        self.assertIn("Hausa", system_prompt("Hausa"))

    def test_unknown_language_falls_back(self):
        self.assertEqual(system_prompt("Klingon"), BASE_RULES)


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
