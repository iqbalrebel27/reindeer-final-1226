"""Jumpstart Holds the Cables — one-line naming entry.

Writes the entry line to entry.txt, honouring MAKEFUN_OUTPUT_DIR when set.
Stdlib only.
"""

import os
from pathlib import Path

LINE = (
    "santa's backup reindeer is jumpstart. at 11:48 his antlers are on "
    "the sleigh battery, comet still holding the cables."
)


def output_path() -> Path:
    # Judge harness may point us at its own output dir; otherwise write
    # beside this script so a plain `python3 main.py` leaves entry.txt here.
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env_dir:
        return Path(env_dir).expanduser() / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    # Hard gate: the bounty caps the naming line at 160 characters.
    if len(LINE) > 160:
        raise SystemExit(f"line too long: {len(LINE)} chars (cap 160)")
    if LINE != LINE.lower():
        raise SystemExit("line must stay flat lowercase")
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
