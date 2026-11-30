"""Defend Your Weirdest Food Combo in One Line — make.fun bounty entry.

Writes a single-line defense of a strange food pairing to /output/entry.txt.

The pairing: salt-and-vinegar crisps crushed over vanilla ice cream.
The defense rests on the judge's brief, in its own order: it names the
foods and why they belong together; it gives a concrete reason the
pairing works (cold cream taming the vinegar bite, salt sharpening the
sweet, crunch against melt) so a reader wants to try it; it lands the
joke in the last clause; the combination and the angle are not the
usual suspects; and the whole case is one tight sentence.
"""

import os

ENTRY = (
    "Crush salt-and-vinegar crisps over vanilla ice cream: the cold cream "
    "tames the vinegar bite, the salt makes the sweet taste sweeter, and "
    "the crunch keeps every spoonful from going soft."
)


def check(text: str) -> None:
    """The gate takes UTF-8 text of 1 to 199 characters, not only whitespace,
    and the task takes one line: a newline inside the text would split the
    defense across lines, so refuse it here instead of at the gate."""
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise SystemExit(f"entry is {len(text)} characters, gate needs 1-199")


def main() -> None:
    check(ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
