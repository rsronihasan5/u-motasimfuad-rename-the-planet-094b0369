"""Rename the Planet entry.

Writes one line to /output/entry.txt (or $OUTPUT_DIR/entry.txt):
Venus renamed "The Overtime Shift" -- its day (243 Earth days) is
longer than its year (225 Earth days), so nobody has ever clocked out.
Python standard library only.
"""

import os
import sys
import tempfile

ENTRY = (
    "Rename Venus 'The Overtime Shift': one day there lasts "
    "243 Earth days, longer than its 225-day year, "
    "and nobody has ever clocked out."
)


def main() -> int:
    # Gate, checked inside the program: 1-200 characters, not only
    # whitespace, single line, UTF-8 encodable.
    if not 1 <= len(ENTRY) <= 200:
        print(f"entry is {len(ENTRY)} chars, must be 1-200", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Atomic write: temp file inside the output dir, then replace only
    # entry.txt. Never removes the output directory itself, and never
    # touches any other file in it.
    fd, tmp_path = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.replace(tmp_path, path)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass
        raise
    # Read back and re-check the written file.
    with open(path, encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if not 1 <= len(written) <= 200 or not written.strip():
        print("written entry fails the 1-200 char gate", file=sys.stderr)
        return 1
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
