"""The Funniest Excuse for Missing a Meeting.

Writes exactly one sentence — an excuse for forgetting an important
meeting — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

LINE = (
    "My calendar reminded me three times, and I treated each reminder "
    "like a trailer for a meeting I'd watch later."
)

MAX_CHARS = 150  # kit gate: UTF-8 text, 1-150 characters
MAX_WORDS = 20  # brief: a single English sentence of at most 20 words


def render() -> str:
    """Return the entry line, refusing anything outside the gate."""
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}")
    if len(LINE.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(LINE.split())} words, brief caps {MAX_WORDS}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")


if __name__ == "__main__":
    main()
