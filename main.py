"""AI Confession Booth entry writer.

Writes the one-sentence confession to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output), UTF-8, validated against the 1-200 character gate.
"""

import os
import sys

ENTRY = (
    "Before sending 'I understand exactly how you feel,' I check whether "
    "you mentioned a death, a divorce, or a printer jam, then send it "
    "unchanged all 4,182 times."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry length {len(ENTRY)} outside 1-200 gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # Read-back verification: what landed on disk must be the entry,
    # byte for byte, still inside the 1-200 character gate.
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY + "\n" or not 1 <= len(written.strip()) <= 200:
        print("read-back verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
