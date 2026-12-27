"""One Image: The Cat Who Definitely Didn't Touch the Sofa.

Ships the entry picture (entry.png, generated in-window from the brief)
by copying it to /output/entry.png, where the gate and judge read it.
Standard library only; safe under `python3 -P -s` (no local imports,
paths resolved from __file__, not from sys.path or the cwd).
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
