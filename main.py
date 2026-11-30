"""make.fun bounty entry: Sum up 29 November's world news in one image.

Deterministic, offline entry point. Copies the pre-built infographic
``asset.png`` (in the same directory as this file) to
``/output/entry.png``, creating ``/output`` if needed.

The copy is byte-for-byte identical on every run: no network access,
no timestamps, no randomness, no re-encoding of the image.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "asset.png")
    out_dir = "/output"
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        print(f"asset.png not found next to main.py ({src})", file=sys.stderr)
        return 1

    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"cannot create output directory {out_dir}: {exc}", file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    # Verify the copy: the entry must be byte-for-byte identical.
    with open(src, "rb") as f:
        expected = f.read()
    with open(dst, "rb") as f:
        actual = f.read()
    if actual != expected:
        print("entry.png differs from asset.png after copy", file=sys.stderr)
        return 1
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
