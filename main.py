#!/usr/bin/env python3
"""Write the shipped picture to /output/entry.png.

The picture sits beside this file in the repository root, so the source
path is resolved from this file's own location rather than the current
working directory. That keeps the entrypoint correct whether it is run
from the repository root or from somewhere else entirely.
"""

import shutil
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "picture.png"
    if not source.is_file():
        print(f"missing shipped picture: {source}", file=sys.stderr)
        return 1

    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)

    # A short copy would leave a truncated entry behind, so confirm the
    # bytes landed whole before reporting success. Running twice simply
    # overwrites the same destination with the same picture.
    if destination.stat().st_size != source.stat().st_size:
        print("copied entry does not match the shipped picture", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
