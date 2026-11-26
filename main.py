"""The Painfully Honest Out-of-Office.

Writes one brutally honest but still polite out-of-office auto-reply
(a single sentence of at most 200 characters) to /output/entry.txt.
Standard library only; deterministic.

The reply is judged pairwise on honesty first, then politeness, then
turn of phrase, so it admits a real inbox backlog while staying warm
enough for a manager to let it stand.
"""

import os

ENTRY = (
    "I'm out of the office this week, and your email just joined the 400 "
    "I meant to answer last month \u2014 thank you for your patience, and "
    "I'll reply properly when I return."
)

MAX_CHARS = 200


def validate(text):
    """Gate: one non-blank sentence of 1-200 characters, UTF-8 text."""
    assert isinstance(text, str)
    assert text.strip(), "entry must not be only whitespace"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert len(text) <= MAX_CHARS, "entry exceeds 200 characters"
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"
    assert "\n" not in text, "entry must be a single line"
    assert "  " not in text, "entry must not contain double spaces"
    assert "thank you" in text.lower(), "entry must stay polite"
    text.encode("utf-8")
    return True


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
