"""Shared paths and small helpers for the Task_Authoring tools. Standard library only."""

import hashlib
import json
import os
import re
import tempfile
from datetime import datetime, timezone
from pathlib import Path

BUNDLE = Path(__file__).resolve().parent.parent          # Task_Authoring/
WORKSPACE = BUNDLE.parent
REFERENCES = BUNDLE / "references"
TEMPLATE = REFERENCES / "Task_Template"
TASKS = BUNDLE / "tasks"
LEARNINGS = BUNDLE / "learnings"
UNIVERSE = WORKSPACE / "universe_export"

# Files the user writes by hand. No tool in this folder may create, change or draft their content.
HUMAN_WRITTEN = ("04_Prompt.txt", "05_Human_Time.md", "08_Oracle_Events.md", "09_Rubrics.json")

_QUOTES = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', " ": " "})


def norm(text):
    """Collapse whitespace and fold curly quotes, so a quote can be found across line breaks."""
    return re.sub(r"\s+", " ", text.translate(_QUOTES)).strip()


def key(text):
    """Comparison key for names and values: letters and digits only, case folded."""
    return re.sub(r"[^a-z0-9]+", "", str(text).casefold())


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(data):
    return hashlib.sha256(data).hexdigest()


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def read_json(path):
    with open(path, encoding="utf-8") as handle:
        return json.load(handle)


def write_text_atomic(path, text):
    """Write through a temporary file in the same folder, so a crash never leaves half a file."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix="." + path.name + ".", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        # mkstemp makes the file private; keep the old file's mode, or the usual one for a new file
        os.chmod(tmp, (path.stat().st_mode & 0o777) if path.exists() else 0o644)
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def write_json_atomic(path, value, indent=1):
    write_text_atomic(path, json.dumps(value, indent=indent, ensure_ascii=False) + "\n")


def rel(path, base=WORKSPACE):
    """Path as text, relative to the workspace when it is inside it."""
    try:
        return str(Path(path).resolve().relative_to(Path(base).resolve()))
    except ValueError:
        return str(path)
