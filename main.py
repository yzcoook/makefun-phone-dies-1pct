"""Phone Dies at 1%: One-Line Joke Contest — make.fun entry.

Writes one original one-line joke about a phone dying at 1% battery
to /output/entry.txt. Standard library only; output is fixed, so every
run produces byte-identical output.
"""

import os

JOKE = "My phone died at 1% mid-text, so my last words to the group chat are forever just 'brb, char'."

# The gate requires one line of 1-140 characters: refuse to write anything else.
assert "\n" not in JOKE and 1 <= len(JOKE) <= 140, "entry line must be a single line of 1-140 characters"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
