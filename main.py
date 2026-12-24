#!/usr/bin/env python3
"""Write the one-line entry to /output/entry.txt (fallback: ./output/entry.txt)."""
import os, pathlib
LINE = "Sorry, I dropped your call — your neighbor's microwave was gossiping louder, and I panicked."
def main():
    out = pathlib.Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
        target = out / "entry.txt"
        target.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        out = pathlib.Path(__file__).resolve().parent / "output"
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
if __name__ == "__main__":
    main()
