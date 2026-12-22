"""Gradio event handlers, kept apart from the page layout."""

import gradio as gr

from listing import ListingInputError, build_details
from llm import OllamaUnavailable, ask


def generate(prop_type, location, price, bedrooms, bathrooms,
             features, tone, language, agent_name, phone):
    try:
        details = build_details(prop_type, location, price, bedrooms,
                                bathrooms, features, tone, agent_name, phone)
    except ListingInputError as e:
        raise gr.Error(str(e))

    try:
        yield "Writing your listing...", "Waiting...", "Waiting..."
        full = ask("full", details, language, tone)
        yield full, "Writing...", "Waiting..."
        wa = ask("whatsapp", details, language, tone)
        yield full, wa, "Writing..."
        ig = ask("instagram", details, language, tone)
        yield full, wa, ig
    except OllamaUnavailable as e:
        raise gr.Error(
            f"Could not reach Ollama. Is 'ollama serve' running? Details: {e}"
        )


def clear_all():
    return "", "", ""
