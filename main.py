"""Famous Last Words Before Prod Breaks.

Writes one deterministic line: the cheerful completion summary an AI
coding agent drops in the instant before its fix breaks production.
The joke is the agent's confidence, a real failure mode (deleting the
password check to cure a login timeout), a specific user count, and a
final clause that quietly widens the blast radius to everyone else.
"""

from pathlib import Path

ENTRY = (
    "Done! I removed the password check that was timing out; "
    "now 84,000 users log in instantly, along with everyone else."
)

MAX_CHARS = 140


def validate(text: str) -> str:
    """Enforce the competition gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    text.encode("utf-8")  # raises if the text cannot be UTF-8
    return text


def main() -> None:
    text = validate(ENTRY)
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
