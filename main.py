"""Two Hours Late, One Perfect Excuse.

Writes one short text message to the boss after oversleeping by two hours.
The gate allows 1 to 180 characters; the brief asks for 25 words max.
"""

import os
from pathlib import Path

# Revised draft: the union joke stays, but the ending now offers coffee
# as reparations, which reads like a real text sent in a panic.
MESSAGE = (
    "Sorry boss, my alarm clock unionized overnight and negotiated "
    "a two-hour snooze; I'm awake now and sprinting in with coffee "
    "as reparations."
)

MAX_CHARS = 180
MAX_WORDS = 25


def check_message(text: str) -> None:
    """Fail loudly if the excuse ever breaks the gate or the brief."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"message must be 1-{MAX_CHARS} characters")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"message must be at most {MAX_WORDS} words")
    if "\n" in text:
        raise ValueError("message must be a single text, not paragraphs")


def output_dir() -> Path:
    """Return where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    check_message(MESSAGE)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(MESSAGE + "\n", encoding="utf-8")
    # Round-trip guard: what the judge reads must be exactly the excuse.
    written = entry_path.read_text(encoding="utf-8").strip()
    if written != MESSAGE:
        raise RuntimeError("entry.txt does not match the intended message")


if __name__ == "__main__":
    main()
