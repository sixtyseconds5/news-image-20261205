#!/usr/bin/env python3
"""Entry point for "The World in One Day — Saturday, 5 December 2026".

Copies the generated poster (entry.png, produced by gen_poster.py) to
the output directory byte-for-byte and verifies the copy with SHA-256.

Standard library only — no third-party imports.

Usage:
    python3 main.py                       # writes /output/entry.png
    MAKEFUN_OUTPUT_DIR=/some/dir python3 main.py

If entry.png is missing next to this file, gen_poster.py is run first
to regenerate it (that step needs Pillow; the copy itself does not).
"""

import hashlib
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_NAME = "entry.png"
OUTPUT_NAME = "entry.png"


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    source = os.path.join(HERE, SOURCE_NAME)
    if not os.path.exists(source):
        generator = os.path.join(HERE, "gen_poster.py")
        print("entry.png not found; regenerating with gen_poster.py ...")
        subprocess.run([sys.executable, generator], check=True)
        if not os.path.exists(source):
            print("error: gen_poster.py did not produce entry.png",
                  file=sys.stderr)
            return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, OUTPUT_NAME)

    shutil.copyfile(source, dest)

    src_hash = sha256_of(source)
    dst_hash = sha256_of(dest)
    src_size = os.path.getsize(source)
    dst_size = os.path.getsize(dest)

    print("source: %s (%d bytes, sha256 %s)" % (source, src_size, src_hash))
    print("output: %s (%d bytes, sha256 %s)" % (dest, dst_size, dst_hash))
    if src_hash != dst_hash or src_size != dst_size:
        print("error: copy does not match source", file=sys.stderr)
        return 1
    print("ok: output is byte-identical to entry.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
