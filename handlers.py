"""Gradio event handlers, kept apart from the page layout."""

import os
import tempfile

import gradio as gr

from config import STATUS_WAITING, STATUS_WRITING
from export import export_markdown
from history import load_history, save_entry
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
        yield STATUS_WRITING, STATUS_WAITING, STATUS_WAITING
        full = ask("full", details, language, tone)
        yield full, STATUS_WRITING, STATUS_WAITING
        wa = ask("whatsapp", details, language, tone)
        yield full, wa, STATUS_WRITING
        ig = ask("instagram", details, language, tone)
        save_entry({"full": full, "whatsapp": wa, "instagram": ig})
        yield full, wa, ig
    except OllamaUnavailable as e:
        raise gr.Error(
            f"Could not reach Ollama. Is 'ollama serve' running? Details: {e}"
        )


def clear_all():
    return "", "", ""


def recent_history(limit=5):
    """Return the newest saved listings as rows for the UI table."""
    rows = []
    for entry in load_history()[:limit]:
        posts = entry.get("posts", {})
        when = str(entry.get("created", ""))[:19].replace("T", " ")
        rows.append([when, posts.get("full", "")[:80]])
    return rows


def export_posts(full, wa, ig):
    """Write the current posts to a markdown file and return its path."""
    path = os.path.join(tempfile.mkdtemp(), "listingwriter-posts.md")
    return export_markdown(
        {"full": full, "whatsapp": wa, "instagram": ig}, path
    )
