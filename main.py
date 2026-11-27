"""One Word From Your Ex — make.fun entry.

Writes the one-word description to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: no network access, no randomness.

Second pass: the entry is checked to be exactly one word at import time,
so a future edit that adds a second word fails loudly.
"""

import os

# Creative choice: "unavailable" is the ex's status in every sense --
# not replying, not reachable, not coming back -- one flat word that
# reads as a verdict rather than a description.
LINE = "unavailable"
assert len(LINE.split()) == 1 and LINE.isalpha(), f"one-word entry must be exactly one word, got {LINE!r}"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
