"""Elevator excuse entry: one line, at most 160 characters.

The elevator speaks in first person, names a concrete grudge (the
floor-5 passenger who jabs Close Door early), and lands the punchline
in the back half: now he practices waiting like everyone else.
"""

from pathlib import Path

ENTRY = (
    "I parked between floors 4 and 5 on purpose: the guy from 5 jabs "
    "Close Door before anyone's even in, so now he can practice waiting "
    "like the rest of us."
)
OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160
REQUIRED_TERMS = ("floors 4 and 5", "Close Door")


def validate(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks a brief rule."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, cap is {MAX_CHARS}")
    lowered = text.lower()
    for term in REQUIRED_TERMS:
        if term.lower() not in lowered:
            raise ValueError(f"entry must mention {term!r}")
    if "http" in lowered or "#" in text:
        raise ValueError("no URLs or hashtags")
    if text != text.strip():
        raise ValueError("no padding whitespace")
    if not text.endswith("."):
        raise ValueError("entry should end as a complete sentence")
    if "  " in text:
        raise ValueError("single spaces only, it is one spoken line")
    return text


def main() -> None:
    final = validate(ENTRY)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(final + "\n", encoding="utf-8")
    print(f"elevator-excuse ready ({len(final)}/{MAX_CHARS} chars): {final}")


if __name__ == "__main__":
    main()
