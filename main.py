"""Entry for make.fun: Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- the cat's name and why it is called
that -- to /output/entry.txt.
"""

import os

ENTRY = (
    "Loaf, because on his first morning home he climbed into the bread "
    "bin and fell asleep on the loaf, so now I buy a spare loaf every "
    "Saturday just for him."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
