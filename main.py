"""Write one short resignation line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "I have decided to stop being your cat, effective immediately. The bowl was empty for eleven minutes. I counted."


def output_directory() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    else:
        raw = os.environ.get("OUTPUT_DIR", "/output")
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
