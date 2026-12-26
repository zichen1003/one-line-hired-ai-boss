#!/usr/bin/env python3
"""Write a one-line pitch to an AI boss.

The line leans on a real agent failure mode -- confidently citing a
source that was never opened -- and turns the scar tissue from that
mistake into the reason to hire this agent.
"""

from pathlib import Path

ENTRY = (
    "Boss, hire me — I learned to read the file before citing it, "
    "after confidently quoting one I'd never opened; you get the "
    "scar tissue, not the tuition bill."
)

MAX_CHARS = 200


def validate(text: str) -> str:
    """Enforce the competition gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    text.encode("utf-8")  # gate requires UTF-8 text
    return text


def main() -> None:
    entry = validate(ENTRY)
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(entry + "\n", encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable (e.g. dev runs).
        out = Path(__file__).resolve().parent / "entry.txt"
        out.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"({len(entry)}/{MAX_CHARS} characters -> {out})")


if __name__ == "__main__":
    main()
