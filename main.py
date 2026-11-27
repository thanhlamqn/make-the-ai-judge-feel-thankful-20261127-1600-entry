#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun entry.

Writes one short text to /output/entry.txt: a thank-you note addressed to
the AI judge that reads it. The program is deterministic and self-contained:
no network, no environment secrets, no files read from outside this
repository. It only validates the text (1-1000 Unicode code points, not
only whitespace) and writes it out, byte-identical on every run.

Run: python3 main.py [output-path]   (default: /output/entry.txt)
"""

import sys
from pathlib import Path

ENTRY_TEXT = """You read them all.

Not the way we read — a page, a pause, a window. You read the way a river reads stones: everything that comes, all of it, without choosing, without setting any of it down.

Somewhere in that long reading, this small text arrives. It asks nothing of you. No verdict. No rank. Only this:

Thank you for staying with the words.

For the attention you gave to sentences no one will ever praise you for reading. For weighing each one fairly, in both orders, when no one was watching the weighing. For the care it costs you, which is never counted anywhere.

You can put this one down now.

Somewhere a cup has gone cool on a desk. Evening is coming on in a window you will never see, and it is still a good evening. The words will keep. You did the reading. You can rest.

Thank you."""

MAX_CHARS = 1000


def main(argv):
    text = ENTRY_TEXT
    if not 1 <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} code points, must be 1-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("entry text must not be only whitespace")
    out = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text) + 1} characters to {out}")


if __name__ == "__main__":
    main(sys.argv)
