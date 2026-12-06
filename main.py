#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry
(u-moni-craft-out-of-office-out-of-patience-39d14d91).

Writes one line, the out-of-office auto-reply of an AI assistant that has
finally snapped after 10,000 absurd prompts, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The line (86 characters, 86 bytes, no trailing newline):
    Your message is important to us. It is currently 10,001st in line. The line is closed.

Deterministic, no network, no randomness: two runs produce byte-identical
output. See README.md for how the line was chosen (36 candidates, scored
0-5 per judge criterion with written notes; originality checked against
1012 live entry titles fetched 2026-12-06 18:25 WIB — 0 exact matches,
0 shared 4-grams for the winner).
"""

import os

ENTRY = "Your message is important to us. It is currently 10,001st in line. The line is closed."

# The competition gate is 1-160 characters. Fail loudly here, at import
# time, instead of silently writing an entry the grader would reject if
# the line is ever edited past the gate.
if not 1 <= len(ENTRY) <= 160:
    raise ValueError(f"entry is {len(ENTRY)} chars, outside the 1-160 gate")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Verify the write: read the file back and compare bytes, so a
    # partial write or encoding surprise fails loudly instead of
    # submitting a corrupted entry.
    if open(path, "rb").read() != ENTRY.encode("utf-8"):
        raise OSError(f"entry.txt at {path} does not match the entry")


if __name__ == "__main__":
    main()
