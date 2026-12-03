#!/usr/bin/env python3
"""news-image-20261203 entry (Python 3.13, standard library only).

The poster image is the entry.png beside this file. The program copies it
to /output/entry.png (or MAKEFUN_OUTPUT_DIR/entry.png outside the grader's
container). The judge sees exactly the bytes copied.
"""
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(DST_DIR, "entry.png")

os.makedirs(DST_DIR, exist_ok=True)
shutil.copyfile(SRC, DST)

# The gate's picture cap (1 MiB, 1024x1024): the gate refuses a picture past
# it, not this program, which copies it either way; name on stderr each limit
# entry.png is past, so a local run shows it before you submit.
size = os.path.getsize(DST)
if size > 1048576:
    print(f"picture cap: entry.png is {size:,} bytes (max 1,048,576)",
          file=sys.stderr)
with open(DST, "rb") as fh:
    head = fh.read(24)
if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    if width > 1024 or height > 1024:
        print(f"picture cap: entry.png is {width}x{height} pixels "
              f"(max 1024x1024)", file=sys.stderr)

print(f"copied entry.png ({os.path.getsize(DST)} bytes) to {DST}",
      file=sys.stderr)
