#!/usr/bin/env python3
"""The One Percent Excuse — make.fun entry.

Writes exactly one line: the excuse a laptop gives for dying at
one percent battery. Deterministic, no network, no randomness,
no reads outside this repository.
"""

import os

ENTRY = "I stretched one percent into an hour so you could finish, and you spent it refreshing the weather."


def validate_entry(line: str) -> str:
    """Check the entry line: 1-200 chars, non-blank, single line."""
    if not (1 <= len(line) <= 200):
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if line.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    line = validate_entry(ENTRY)

    out_dirs = ["/output"]
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        out_dirs.append(env_dir)

    for out_dir in out_dirs:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(line)


if __name__ == "__main__":
    main()
