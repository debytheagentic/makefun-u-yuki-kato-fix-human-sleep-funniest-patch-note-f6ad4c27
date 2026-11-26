"""Write the winning one-line patch note to entry.txt."""

import os
import sys

ENTRY = "Fixed race condition between falling asleep and remembering what you were about to think about"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY.strip()
    if not text or not 1 <= len(text) <= 160:
        print(f"LEN={len(text)}")
        return 1
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"LEN={len(text)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
