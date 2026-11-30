#!/usr/bin/env python3
"""Cutest Dog Picture Showdown entry.

Writes the pre-rendered picture (dog.png, drawn locally with PIL at build
time and shipped in this repository) to $MAKEFUN_OUTPUT_DIR/entry.png.

Standard library only: no third-party imports, no network access. The
picture is copied byte-identical, so every run produces the same file.
"""
import hashlib
import os
import shutil
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "dog.png")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    with open(dst, "rb") as f:
        data = f.read()
    if not data.startswith(PNG_MAGIC):
        print("error: %s is not a valid PNG" % dst, file=sys.stderr)
        return 1
    if len(data) > 1048576:
        print("error: %s is %d bytes, over the 1 MiB gate" % (dst, len(data)),
              file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dst, len(data)))
    print("sha256 %s" % hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
