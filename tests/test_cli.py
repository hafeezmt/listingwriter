import unittest

from cli import build_parser, run


def parse(*argv):
    return build_parser().parse_args(
        ["--location", "Gombe", "--price", "1500000", *argv]
    )


class ParserTest(unittest.TestCase):
    def test_location_and_price_are_required(self):
        with self.assertRaises(SystemExit):
            build_parser().parse_args([])

    def test_defaults(self):
        args = parse()
        self.assertEqual(args.language, "English")
        self.assertEqual(args.tone, "Professional")
        self.assertEqual(args.task, "all")

    def test_options_are_read(self):
        args = parse("--language", "Hausa", "--tone", "Luxury", "--task", "whatsapp")
        self.assertEqual(args.language, "Hausa")
        self.assertEqual(args.tone, "Luxury")
        self.assertEqual(args.task, "whatsapp")

    def test_bad_option_is_rejected(self):
        with self.assertRaises(SystemExit):
            parse("--language", "Klingon")


class RunTest(unittest.TestCase):
    def test_all_tasks(self):
        calls = []

        def fake_ask(task, details, language, tone):
            calls.append((task, language, tone))
            return f"{task} text"

        posts = run(parse("--language", "Yoruba", "--tone", "Friendly"), fake_ask)
        self.assertEqual(set(posts), {"full", "whatsapp", "instagram"})
        self.assertTrue(all(c[1:] == ("Yoruba", "Friendly") for c in calls))

    def test_single_task(self):
        posts = run(parse("--task", "instagram"),
                    lambda task, details, language, tone: task)
        self.assertEqual(posts, {"instagram": "instagram"})


if __name__ == "__main__":
    unittest.main()
