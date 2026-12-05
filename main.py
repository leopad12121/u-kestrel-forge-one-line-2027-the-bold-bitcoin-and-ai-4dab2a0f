#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Prints one line: a bold, checkable prediction about Bitcoin and AI in
2027. Also writes the same line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), the output file the program/v1 harness
reads.

Stdlib only, deterministic, no network. The line is at most 180
characters. The claim is falsifiable twice over: a named 2027 event
(the first country paying its AI compute bill in Bitcoin) and a
numbered consequence (Bitcoin doubling within 30 days of it).

The line (v2, revised — see CANDIDATES.md): the picked line, revised
once: "in the 30 days after it does" was cut to "within 30 days",
dropping five words of padding and 14 characters for the byte
tie-break, while keeping both checkable hooks.
In 2027, the first country pays its AI compute bill in Bitcoin —
and Bitcoin doubles within 30 days.
"""

import os

ENTRY = (
    "In 2027, the first country pays its AI compute bill in Bitcoin "
    "\u2014 and Bitcoin doubles within 30 days."
)


def main() -> None:
    print(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
