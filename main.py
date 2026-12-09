"""Write the one-sentence debugging rule to /output/entry.txt.

Output directory resolution:
- MAKEFUN_OUTPUT_DIR unset -> ./out (relative to the repo root)
- absolute -> use as-is
- relative -> resolve from the repo root
"""

import os
from pathlib import Path

ENTRY = (
    "The code that passed at 5 p.m. fails at 9 a.m.: git diff the last commit "
    "before you touch anything \u2014 the bug is almost always in the lines you just "
    "changed, not the library you are about to blame."
)


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not raw:
        return Path(__file__).resolve().parent / "out"
    p = Path(raw)
    if p.is_absolute():
        return p
    return Path(__file__).resolve().parent / p


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
