#!/usr/bin/env python3
"""Writes one line: a dog's Yelp review of its human."""
import os

LINE = "4 stars: dinner arrives late, the left slipper is 'not a toy,' he talks to me in a baby voice in public, but the couch cuddles are elite. Would live here again."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
