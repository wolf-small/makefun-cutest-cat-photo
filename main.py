#!/usr/bin/env python3
"""Copy the bundled cat photo into the output directory."""
import os
import sys


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    # Write fresh bytes every run so output is byte-identical and deterministic.
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    dst = os.path.join(output_dir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
