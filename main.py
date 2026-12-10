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
    # Verify what actually landed on disk: non-blank, single line,
    # 1-140 chars, and byte-identical to the joke above.
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == JOKE, "entry.txt does not match the joke"
    assert written.strip(), "entry.txt must not be blank"
    assert "\n" not in written and 1 <= len(written) <= 140


if __name__ == "__main__":
    main()
