import unittest

try:
    from llm import OllamaUnavailable, ask
except ImportError:  # the ollama package is an app dependency
    ask = None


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
