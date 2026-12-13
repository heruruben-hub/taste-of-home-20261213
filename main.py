#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes a single home-recipe line -- a named dish plus the one trick
that makes it taste like home -- to /output/entry.txt.

The trick is deliberate: rendang is allowed to catch and scorch for
60 seconds before the final stir, so the dark caramelised edge that
every home cook recognises (and every restaurant politely avoids)
ends up in the sauce.
"""

import os

LINE = (
    "Mom's beef rendang: let it catch and scorch for 60 seconds "
    "before the last stir \u2014 that dark, caramelised edge is home; "
    "everything else is just curry."
)


def main() -> None:
    # Guard the competition's 1-200 character gate before writing:
    # if a future tweak ever pushes the line out of range, fail loudly
    # here instead of silently submitting an invalid entry.
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, outside 1-200"
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        # Local fallback for testing outside the judging sandbox.
        output_path = os.path.join(os.getcwd(), "entry.txt")
        with open(output_path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {output_path})")


if __name__ == "__main__":
    main()
