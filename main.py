#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (max 199 characters) to /output/entry.txt:
a cat's review of its human's life choices, in the cat's own voice.
"""
import os

ENTRY = (
    "You call 3 a.m. 'grinding'. I call it my bowl staying empty "
    "while my laptop stays warm. Two stars."
)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # no input files needed for this entry
    if not (1 <= len(ENTRY) <= 199):
        raise ValueError(f"entry must be 1-199 characters, got {len(ENTRY)}")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
