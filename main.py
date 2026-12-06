#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes the rice cooker's one line to /output/entry.txt.
The line is the machine's own voice after nine years on the counter:
patient, dry, and finally pointing out the one thing it has watched
its person do wrong every single night.
"""

import os

ENTRY = (
    # The turn is saved for the last clause: nine years of perfect rice,
    # and the blame still lands on the machine, not the finger.
    "I have cooked your rice perfectly for nine years. "
    "You still measure the water with your finger \u2014 "
    "then blame me when it sticks."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry is {len(text)} chars, must be 1-140"
    assert text == text.strip() and text, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read it back to prove the file holds exactly the line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the line exactly"
    assert written == written.strip(), "entry.txt must have no extra whitespace"
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
