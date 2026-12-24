"""Write the finished picture to the grader output path.

The artwork ships beside this program as entry.jpg. The grader accepts a
whole PNG or JPEG at /output/entry.png, so the program copies those exact
bytes there without re-encoding, keeping the judged image identical to the
one that was reviewed locally.
"""

import os
import shutil
import sys


def source_path():
    """Return the artwork path next to this program file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.jpg")


def output_path():
    """Return where the grader expects the picture."""
    return os.path.join(os.sep + "output", "entry.png")


def verify_jpeg(path):
    """Check the JPEG start and end markers so a truncated file fails."""
    with open(path, "rb") as handle:
        head = handle.read(2)
        handle.seek(-2, os.SEEK_END)
        tail = handle.read(2)
    return head == b"\xff\xd8" and tail == b"\xff\xd9"


def main():
    src = source_path()
    dst = output_path()
    if not os.path.isfile(src):
        print("missing artwork: " + src, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not verify_jpeg(src):
        print("artwork is not a whole JPEG: " + src, file=sys.stderr)
        return 1
    shutil.copyfile(src, dst)
    if not verify_jpeg(dst):
        print("output is not a whole JPEG: " + dst, file=sys.stderr)
        return 1
    size = os.path.getsize(dst)
    if size == 0 or size > 1048576:
        print("bad output size: " + str(size), file=sys.stderr)
        return 1
    print("wrote " + dst + " (" + str(size) + " bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
