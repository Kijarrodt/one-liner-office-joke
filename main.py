"""A small script that stores a one-sentence office joke about the printer.

The printer in question has witnessed things no machine should witness,
so it cooperates only when nobody is watching and jams the second
someone important needs a printout. The program writes that sentence
to a text file for submission. IT support has given up asking it
questions; it only answers in paper jams now.
"""

import os

LINE = "Our office printer has seen things no machine should see, which is why it only works when nobody is watching and jams the moment someone important needs it."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    """Write the printer joke to the output file."""
    if not 1 <= len(LINE) <= 280:
        raise ValueError("LINE must be between 1 and 280 characters long")

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(OUTPUT_FILE, 0o644)


if __name__ == "__main__":
    main()
