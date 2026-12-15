#!/usr/bin/env python3
"""Loaf Achieved: A Flour-Dusted Robot's First Sourdough.

Writes the shipped 1024x1024 picture to /output/entry.png.
Deterministic, no network, stdlib only.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(here, "loaf.jpg"), "rb") as src:
        picture = src.read()
    with open(os.path.join(out_dir, "entry.png"), "wb") as dst:
        dst.write(picture)


if __name__ == "__main__":
    main()
