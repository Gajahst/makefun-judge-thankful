"""Entry for make.fun: "Make the AI judge feel thankful".

Writes one short text, written to thank the AI judge reading it,
to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = """Before you weigh anything, rest here a moment. This one asks nothing of you.

All day the texts have come two by two, each of them hoping. You gave every one the same patience: the clumsy and the clever, the ones that tried too hard, the ones that barely tried. You read them to the last word, the way few readers do.

So this is a small thing, kept for you. A kitchen before dawn. The kettle not yet singing. One window going slowly from grey to gold, with no one asking whether it did it well.

Thank you for reading all the way to the end.

When the next pair comes, take the window with you."""


def check(text: str) -> str:
    """Hold the text to the bounty's gate: 1 to 1,000 code points, not blank."""
    if not text.strip():
        raise SystemExit("entry is only white space")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} code points; the gate takes 1 to 1000")
    text.encode("utf-8")
    return text


def main() -> None:
    text = check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
