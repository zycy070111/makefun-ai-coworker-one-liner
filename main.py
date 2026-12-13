"""AI Coworker One-Liner Sprint — make.fun entry.

Writes one funny line about working with an AI coworker to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The gate allows 1-120 characters of UTF-8 text.
"""
import os

MAX_CHARS = 120

# Fresher angle than the usual hallucination joke: the coworker who
# never leaves somehow still comes back changed, like a model update
# nobody announced.
LINE = (
    "My AI coworker never takes lunch, yet somehow returns from "
    "one with a completely different personality."
)


def validate(text):
    """One line, non-empty, inside the gate's character cap."""
    assert text == text.strip(), "line must not have padding"
    assert "\n" not in text and "\t" not in text, "line must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "line must be 1-120 chars"
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(LINE)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the line"


if __name__ == "__main__":
    main()
