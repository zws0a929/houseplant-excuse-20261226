#!/usr/bin/env python3
"""My Houseplant Died, One Sentence: Its Funniest Excuse entry.

Writes the plant's single-sentence excuse to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (default /output). The gate
accepts UTF-8 text of 1 to 200 characters; standard library only.
"""

import os
import stat

# The excuse, in the plant's own wounded voice: the housesitter lavished
# care on the plastic plant next door and dismissed the real, dying one
# as theatrical. One sentence, ending on the insult for the punch.
SENTENCE = (
    "I didn't die of thirst; I died watching your housesitter tenderly "
    "water the plastic plant beside me every morning while telling me "
    "I was being 'a bit dramatic'."
)


def check(text: str) -> str:
    """Enforce the gate: one sentence of 1-200 UTF-8 characters."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= 200:
        raise ValueError(f"entry is {len(cleaned)} characters")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "http" in cleaned or "@" in cleaned:
        raise ValueError("entry must carry no links or account names")
    return cleaned


def write_entry(text: str, output_dir: str) -> str:
    """Write the validated sentence to entry.txt (mode 0644); return path."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> None:
    text = check(SENTENCE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry(text, output_dir)
    print(f"wrote {path} ({len(text)} characters)")


if __name__ == "__main__":
    main()
