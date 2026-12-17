#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse.

Writes one short text message to the boss after waking up two hours
late: relatable panic, one fresh joke, under 25 words, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

MESSAGE = (
    "Sorry boss, just woke up two hours late and checked my phone "
    "three times hoping 9:04 was a typo. It wasn't. Sprinting in now."
)

# Gate guards: 1-180 characters, under 25 words, plain UTF-8 text.
assert 1 <= len(MESSAGE) <= 180
assert len(MESSAGE.split()) < 25
assert MESSAGE.strip()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
