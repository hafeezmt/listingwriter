import importlib
import sys
import unittest

PURE_MODULES = (
    "config",
    "examples",
    "export",
    "history",
    "listing",
    "prompts",
    "text_utils",
)


class ImportSmokeTest(unittest.TestCase):
    def test_pure_modules_import(self):
        for name in PURE_MODULES:
            with self.subTest(module=name):
                self.assertIsNotNone(importlib.import_module(name))

    def test_pure_modules_do_not_need_gradio(self):
        for name in PURE_MODULES:
            importlib.import_module(name)
        self.assertNotIn("gradio", sys.modules)


if __name__ == "__main__":
    unittest.main()
