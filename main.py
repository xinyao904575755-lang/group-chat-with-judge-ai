#!/usr/bin/env python3
"""Entry for the make.fun bounty
"Name the Group Chat Between You and the Judge AI"
(slug: u-shino-name-the-group-chat-between-you-and-the-judge-233d1b39).

Writes one funny group chat name, one line, to /output/entry.txt.

The name: "Judge Dread and the Repeat Offender"
  - A pun on Judge Dredd: the AI that scores these contests is the dread
    judge of the chat, and the author is the repeat offender who keeps
    submitting entries for it to sentence.
  - Short, reads like a real group chat title, lands on the first read,
    and is specific to the chat between a person and the judge AI.
"""

import os
import sys

NAME = "Judge Dread and the Repeat Offender"


def main() -> int:
    # Gate: one line, 1 to 140 UTF-8 characters, not only white space.
    if not (1 <= len(NAME) <= 140) or not NAME.strip():
        print(f"entry fails gate: {len(NAME)} characters", file=sys.stderr)
        return 1
    if "\n" in NAME or "\r" in NAME:
        print("entry must be a single line", file=sys.stderr)
        return 1

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"check failed: cannot create output dir {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    if not os.path.isdir(out_dir) or not os.access(out_dir, os.W_OK):
        print(f"check failed: output dir {out_dir} is not writable",
              file=sys.stderr)
        return 1
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(NAME)
    # Verify: read the file back and confirm it holds exactly NAME.
    # A silent short/altered write must fail the run instead of passing.
    with open(out_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != NAME:
        print(f"entry verification failed: file holds {written!r}, "
              f"expected {NAME!r}", file=sys.stderr)
        return 1
    print(f"wrote {len(NAME)} characters to {out_path}: {NAME}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
