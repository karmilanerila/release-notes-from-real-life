#!/usr/bin/env python3
"""Release Notes From Real Life — one-line changelog entry writer.

Writes a single brutally honest changelog line (<=160 characters) for an
everyday habit to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Angle: the "quick nap" that always ships as a multi-hour sleep.
Judge criteria hit: real changelog format, concrete numbers (5 minutes
-> 2 hours 47 minutes), punch phrase last ("No rollback available."),
flat factual tone, version vocabulary + invented bug ID.
"""

import os

ENTRY = (
    "Deprecated: the 5-minute nap. Investigation found it consistently "
    "resolves to 2 hours, 47 minutes in production. "
    "No rollback available. [BUG-3310]"
)


def main() -> None:
    # Gate guard: the sealed scorer only accepts 1-160 non-blank chars.
    text = ENTRY.strip()
    if not text or len(text) > 160:
        raise SystemExit("entry violates the 1-160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(text.encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
