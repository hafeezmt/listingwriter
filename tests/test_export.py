import os
import tempfile
import unittest

from export import export_markdown

POSTS = {"full": "Full text", "whatsapp": "WA text", "instagram": "IG text"}


class ExportTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.folder.cleanup()

    def export(self, posts=POSTS):
        path = os.path.join(self.folder.name, "posts.md")
        return export_markdown(posts, path), path

    def test_returns_path(self):
        returned, path = self.export()
        self.assertEqual(returned, path)
        self.assertTrue(os.path.exists(path))

    def test_contains_every_section(self):
        _, path = self.export()
        with open(path, encoding="utf-8") as file:
            text = file.read()
        for heading in ("# ListingWriter posts", "## Full listing",
                        "## WhatsApp message", "## Instagram caption"):
            self.assertIn(heading, text)
        for value in POSTS.values():
            self.assertIn(value, text)

    def test_sections_are_in_order(self):
        _, path = self.export()
        with open(path, encoding="utf-8") as file:
            text = file.read()
        self.assertLess(text.index("## Full listing"),
                        text.index("## WhatsApp message"))
        self.assertLess(text.index("## WhatsApp message"),
                        text.index("## Instagram caption"))

    def test_missing_post_is_allowed(self):
        _, path = self.export({"full": "only this"})
        with open(path, encoding="utf-8") as file:
            self.assertIn("only this", file.read())


if __name__ == "__main__":
    unittest.main()
