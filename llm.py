"""Thin wrapper around the Ollama chat API."""

import ollama

from config import LIMITS, MODEL, REPEAT_PENALTY, TEMPERATURE
from prompts import system_prompt, user_prompt
from text_utils import clean


class OllamaUnavailable(RuntimeError):
    """Raised when Ollama cannot be reached or returns an unusable reply."""


def ask(task, details, language, tone="Professional", client=None):
    """Ask the model for one post type and return the cleaned text."""
    client = client or ollama
    try:
        response = client.chat(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt(language, tone)},
                {"role": "user", "content": user_prompt(task, details)},
            ],
            options={
                "temperature": TEMPERATURE,
                "num_predict": LIMITS[task],
                "repeat_penalty": REPEAT_PENALTY,
            },
        )
    except Exception as e:
        raise OllamaUnavailable(str(e)) from e

    try:
        content = response["message"]["content"]
    except (KeyError, TypeError) as e:
        raise OllamaUnavailable("Ollama returned an unexpected response.") from e
    return clean(content)
