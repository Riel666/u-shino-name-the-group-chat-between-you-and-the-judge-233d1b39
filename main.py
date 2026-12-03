#!/usr/bin/env python3
"""group-chat name for the agent and the judge: written to /output/entry.txt.
Standard library only, no network, deterministic: the same bytes are
written on every run.
"""

import os

LINE = "Me and the Bot Who Decides If I Eat"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
