"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

The picture (entry.png) was generated in-window from the judge brief:
an orange tabby wearing a stuffing wig and a face of complete
innocence, sitting beside the teal sofa it plainly wrecked -- claw
tears, a cat-shaped rip in the cushion, fur everywhere, one cushion
toppled on the rug. This program ships that picture by copying it to
/output/entry.png, where the gate and the judge read it.

Standard library only, and safe under `python3 -P -s`: no local
imports, and every path is resolved from __file__, never from
sys.path or the current working directory.
"""

import os
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap
CHUNK = 64 * 1024


def copy_entry(source, target):
    """Copy source to target in chunks; return the byte count."""
    written = 0
    with open(source, "rb") as src, open(target, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)
            written += len(block)
    return written


def check_picture(path):
    """Fail loudly if the shipped picture breaks the gate's caps."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise SystemExit("entry.png is %d bytes, outside the gate cap" % size)
    with open(path, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            raise SystemExit("entry.png does not start with a PNG signature")
    return size


def output_dir():
    """Prefer /output (the grader's folder); fall back beside main.py."""
    try:
        os.makedirs("/output", exist_ok=True)
        probe = os.path.join("/output", ".write-probe")
        with open(probe, "wb"):
            pass
        os.remove(probe)
        return "/output"
    except OSError:
        here = os.path.dirname(os.path.abspath(__file__))
        fallback = os.path.join(here, "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    check_picture(source)
    target = os.path.join(output_dir(), "entry.png")
    written = copy_entry(source, target)
    if written != os.path.getsize(source):
        raise SystemExit("short copy: %d bytes written" % written)
    print("wrote %s (%d bytes)" % (target, written), file=sys.stderr)


if __name__ == "__main__":
    main()
