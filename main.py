#!/usr/bin/env python3
"""One-line excuse for being late to work, for the make.fun bounty.

The joke: the badge photo predates the hair loss, so building security
treats the bald employee as an impostor until HR vouches for him.
"""

import os

EXCUSE = (
    "Security stopped me at the door\u2014my badge photo still had hair, "
    "so HR had to vouch for the bald stranger."
)

MAX_CHARS = 160


def render() -> str:
    """Return the excuse, refusing anything outside the brief's limit."""
    text = EXCUSE.strip()
    if text != EXCUSE:
        raise ValueError("excuse must not carry surrounding whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(text)} chars, limit {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be a single line")
    return text


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(render() + "\n")
    os.replace(tmp_path, path)


if __name__ == "__main__":
    main()
