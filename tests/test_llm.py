import unittest

try:
    from llm import OllamaUnavailable, ask, check_model
except ImportError:  # the ollama package is an app dependency
    ask = None
    check_model = None


class FakeClient:
    def __init__(self, failures):
        self.failures = failures
        self.calls = 0

    def chat(self, **kwargs):
        self.calls += 1
        if self.calls <= self.failures:
            raise ConnectionError("refused")
        return {"message": {"content": "«hello```"}}


@unittest.skipIf(ask is None, "ollama package not installed")
class AskTest(unittest.TestCase):
    def call(self, client, **kwargs):
        return ask("full", "details", "English", client=client, delay=0, **kwargs)

    def test_cleans_output(self):
        self.assertEqual(self.call(FakeClient(0)), "hello")

    def test_retries_then_succeeds(self):
        client = FakeClient(2)
        self.assertEqual(self.call(client, retries=2), "hello")
        self.assertEqual(client.calls, 3)

    def test_gives_up_after_retries(self):
        client = FakeClient(5)
        with self.assertRaises(OllamaUnavailable):
            self.call(client, retries=2)
        self.assertEqual(client.calls, 3)

    def test_unexpected_response_is_wrapped(self):
        class Bad:
            def chat(self, **kwargs):
                return {"oops": True}

        with self.assertRaises(OllamaUnavailable):
            self.call(Bad())


if __name__ == "__main__":
    unittest.main()


@unittest.skipIf(check_model is None, "ollama package not installed")
class CheckModelTest(unittest.TestCase):
    def client(self, models):
        class Client:
            def list(self):
                return {"models": [{"name": name} for name in models]}
        return Client()

    def test_exact_match(self):
        self.assertTrue(check_model(self.client(["gemma4:e2b-it-qat"]),
                                    "gemma4:e2b-it-qat"))

    def test_matches_without_tag(self):
        self.assertTrue(check_model(self.client(["gemma4:latest"]), "gemma4"))

    def test_missing_model(self):
        self.assertFalse(check_model(self.client(["other:1b"]), "gemma4"))

    def test_connection_error_is_wrapped(self):
        class Broken:
            def list(self):
                raise ConnectionError("refused")

        with self.assertRaises(OllamaUnavailable):
            check_model(Broken())

    def test_new_style_model_field(self):
        class Client:
            def list(self):
                return {"models": [{"model": "gemma4:e2b-it-qat"}]}

        self.assertTrue(check_model(Client(), "gemma4:e2b-it-qat"))
