# Contributing

Thanks for helping ListingWriter. This project is small on purpose: plain
Python, Gradio for the UI, and Ollama for the model.

## Setup

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt

You also need [Ollama](https://ollama.com/download) running with the model
pulled:

    ollama serve
    ollama pull gemma4:e2b-it-qat

## Before you open a pull request

1. Run the tests:

        make test

2. Byte-compile every module:

        make lint

3. If you changed the UI, start the app with `make run` and try one example.

The tests use only the standard library `unittest`, so no extra test
dependency is needed.

## Style

- Keep modules focused. UI code belongs in `app.py` and `theme.py`, logic in
  `listing.py`, model calls in `llm.py`, and prompts in `prompts.py`.
- Add or update a test in `tests/` for behaviour changes.
- Keep lines readable; the project targets a 100 character limit (see
  `pyproject.toml`).
- Never commit secrets, model weights or generated output files.

## Adding a language

1. Add the language to `LANGUAGES` in `config.py`.
2. Add a note in `LANGUAGE_NOTES` in `prompts.py` (optional but recommended).
3. Add a row to `examples.py` if it helps people try the language.
4. Run the tests.

## Reporting a bug

Open an issue with what you expected, what happened, and the steps to
reproduce it. If generation failed, include the error text shown in the app.
