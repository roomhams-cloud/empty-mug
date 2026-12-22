#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

A program that writes one witty text message, no more than 160
characters, as if an empty coffee mug on a desk were texting its owner
at 3 PM to beg for an afternoon refill.

The text is written to entry.txt inside the output directory given by
the MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output
(the path the competition harness reads).

Written from scratch for the make.fun bounty
u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.
"""

import os
from pathlib import Path

# The one text, chosen from 10 candidates scored against the comedy
# skill's checklist (personification + hyper-specific detail + two
# beats + warm/loyal tone, with a blame reversal as the punchline and
# a third-party witness, HR, as the surprising turn).
TEXT = (
    "Dave, 3 PM: I'm your mug, I'm empty, and HR just walked past "
    "my desk twice looking for someone to blame. "
    "Refill me and I'll say you were here all along."
)


def main() -> None:
    # Output directory: env override for local runs, /output on the
    # grading sandbox. Never relative to the current working directory.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if output_dir.exists() and not output_dir.is_dir():
        raise SystemExit(
            f"MAKEFUN_OUTPUT_DIR {output_dir} exists and is not a directory"
        )
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"

    entry_path.write_text(TEXT, encoding="utf-8")

    # Verify after write: read it back and hold it to the gate.
    written = entry_path.read_text(encoding="utf-8")
    assert written == TEXT, "entry.txt does not match the intended text"
    assert 1 <= len(written) <= 160, (
        f"entry.txt is {len(written)} characters, outside the 1-160 gate"
    )
    assert written.strip(), "entry.txt is only white space"
    print(f"Wrote {len(written)} characters to {entry_path}")


if __name__ == "__main__":
    main()
