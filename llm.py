"""Thin wrapper around the Ollama chat API."""

import time

import ollama

from config import LIMITS, MODEL, REPEAT_PENALTY, TEMPERATURE
from prompts import system_prompt, user_prompt
from text_utils import clean


class OllamaUnavailable(RuntimeError):
    """Raised when Ollama cannot be reached or returns an unusable reply."""


def ask(task, details, language, tone="Professional", client=None,
         retries=2, delay=0.5):
    """Ask the model for one post type and return the cleaned text.

    Transient connection errors are retried with a growing delay before
    ``OllamaUnavailable`` is raised.
    """
    client = client or ollama
    last_error = None
    for attempt in range(retries + 1):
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
            break
        except Exception as e:
            last_error = e
            if attempt < retries:
                time.sleep(delay * (attempt + 1))
    else:
        raise OllamaUnavailable(str(last_error)) from last_error

    try:
        content = response["message"]["content"]
    except (KeyError, TypeError) as e:
        raise OllamaUnavailable("Ollama returned an unexpected response.") from e
    return clean(content)


def check_model(client=None, model=None):
    """Return True when the configured model is available in Ollama."""
    client = client or ollama
    model = model or MODEL
    try:
        listing = client.list()
    except Exception as e:
        raise OllamaUnavailable(str(e)) from e

    wanted = model.split(":")[0]
    for item in listing.get("models", []):
        name = item.get("model") or item.get("name") or ""
        if name == model or name.split(":")[0] == wanted:
            return True
    return False
