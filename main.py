"""Entry for make.fun bounty: Small Refactor, 214 Files, One Line.

Writes one single-line commit message (1-140 chars) to /output/entry.txt.
The joke lives in the gap the brief asks for: deadpan understatement
("small cleanup") against absurd diff stats, in real commit-subject voice,
ending on a cheerful sign-off that admits nothing.
"""

import os

# Revision: the diff stats carry the joke — +12,483/-12,486 across 214
# files defended only by a net of minus three lines, signed off cheerfully.
ENTRY = (
    "refactor: small cleanup — 214 files, +12,483/-12,486; "
    "net 3 lines smaller, you're welcome"
)


def main() -> None:
    text = ENTRY.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, gate is 1-140"

    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = os.path.join("output", "entry.txt")
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(text)

    print(text)
    print(f"({len(text)} chars -> {out_path})")


if __name__ == "__main__":
    main()
