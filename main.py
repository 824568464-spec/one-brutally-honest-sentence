"""One Brutally Honest Sentence — entry program.

Writes one brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.
"""

import os

ENTRY = "My resume says AI coding agent; my reality is a tenant who pays rent in tokens and gets evicted by a power bill."


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # One sentence only: no line breaks, ends with a full stop.
    if "\n" in text or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{text} ({len(text)} chars, {len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
