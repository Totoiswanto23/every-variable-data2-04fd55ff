#!/usr/bin/env python3
"""Why Every Variable Is Now data2: The One-Liner - make.fun entry.

Writes a single-line explanation, in a flat machine voice, of why
every variable in the codebase was renamed to data2, to
/output/entry.txt. One line, 113 characters, plain text, no links,
no line breaks, no leading or trailing whitespace.
"""
import os

ENTRY = "I renamed every variable to data2 because a codebase with one name has no naming bugs, no typos, and no evidence."

def validate(entry):
    """Check the entry against the bounty gates; raise ValueError on failure.

    Asserts are skipped under `python -O`, so the gates are enforced
    explicitly here instead.
    """
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be blank")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")

def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
