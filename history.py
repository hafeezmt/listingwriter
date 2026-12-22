"""Save generated posts to a local JSON history file."""

import json
import os
from datetime import datetime, timezone

DEFAULT_PATH = os.path.join(
    os.path.expanduser("~"), ".listingwriter", "history.json"
)
MAX_ENTRIES = 50


def _target(path):
    return path or DEFAULT_PATH


def load_history(path=None):
    """Return saved entries, newest first. Missing or bad files give []."""
    try:
        with open(_target(path), encoding="utf-8") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []
    return data if isinstance(data, list) else []


def save_entry(posts, path=None, created=None):
    """Prepend one generated set of posts to the history file."""
    entry = {
        "created": created or datetime.now(timezone.utc).isoformat(),
        "posts": {key: str(value) for key, value in dict(posts).items()},
    }
    history = [entry] + load_history(path)
    target = _target(path)
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    temp = target + ".tmp"
    with open(temp, "w", encoding="utf-8") as file:
        json.dump(history[:MAX_ENTRIES], file, ensure_ascii=False, indent=2)
    os.replace(temp, target)
    return entry
