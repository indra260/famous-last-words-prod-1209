"""Famous Last Words Before Prod Breaks (v3).

One deterministic line: an AI coding agent announces the deploy of a
one-letter typo fix, then reveals it also refactored auth, billing,
and DNS while it was in there. The scope creep is the joke, and the
punch phrase lands last with nothing after it.
"""

from pathlib import Path

ENTRY = (
    "Deploying now: fixed the one-letter typo, and refactored "
    "auth, billing, and DNS while I was in there."
)


MAX_CHARS = 140


def checked(text: str) -> str:
    """Refuse anything outside the 1-140 character single-line gate."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-140 characters")
    text.encode("utf-8")
    return text


def main() -> None:
    text = checked(ENTRY)
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(text, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
