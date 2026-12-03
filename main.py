#!/usr/bin/env python3
"""Name the group chat between you and the judge.

The program emits a single group-chat name to the entry file the
competition harness reads. Nothing comes from the network and no
extra input files are needed: the name is built from short fragments
and written out exactly once.
"""

import os
import sys


def _fragments():
    """Return the name as short fragments, in display order."""
    return [
        "Judge",
        " ",
        "Dread",
        " and the ",
        "Repeat",
        " ",
        "Offender",
    ]


def _assemble(parts):
    """Join the fragments into the final group-chat name."""
    return "".join(parts)


def _destination():
    """Resolve where the entry file goes (env override, else /output)."""
    base = os.environ.get("OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def _check_writable(base):
    """Make sure the output directory exists and accepts writes.

    Exits 1 with a clear message (no traceback) when the directory
    cannot be created or a probe write into it fails.
    """
    try:
        os.makedirs(base, exist_ok=True)
    except OSError as exc:
        print(f"check failed: cannot create output dir {base}: {exc}", file=sys.stderr)
        sys.exit(1)
    probe = os.path.join(base, ".write-probe")
    try:
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("ok")
        os.remove(probe)
    except OSError as exc:
        print(f"check failed: output dir {base} is not writable: {exc}", file=sys.stderr)
        sys.exit(1)


def main():
    name = _assemble(_fragments())
    target = _destination()
    _check_writable(os.path.dirname(target))
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(name)
        handle.flush()
        os.fsync(handle.fileno())
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != name:
        print("check failed: entry file does not match the name", file=sys.stderr)
        return 1
    print(f"wrote {len(name)} characters to {target}: {name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
