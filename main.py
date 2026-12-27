# SPDX-License-Identifier: MIT
"""One-sentence excuse from an umbrella that snapped in a storm.

The umbrella is not blaming the weather; it is presenting a
record. Eight months dripping in the bathtub, lent to a cousin
twice, then sprinted sideways for the 8:10 bus -- so what
looked like snapping in a puddle was a deliberate elopement
with the gust.
"""

import os
import sys

LIMIT = 200

# The beats of the excuse, in the order the umbrella pleads them.
NEGLECT = "You left me dripping in the bathtub eight months,"
BETRAYAL = "lent me to your cousin twice,"
STORM = "then sprinted me sideways through a storm for the 8:10 bus,"
VERDICT = "so I didn't snap in that puddle, I eloped with the gust."


def build_line() -> str:
    """Assemble neglect, betrayal, storm, and verdict in one line."""
    return f"{NEGLECT} {BETRAYAL} {STORM} {VERDICT}"


def validate(line: str) -> str:
    """Enforce the gate: one sentence, within the character limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("one line only")
    if not 0 < len(line) <= LIMIT:
        raise ValueError(f"length {len(line)} outside 1..{LIMIT}")
    if "http" in line or "@" in line:
        raise ValueError("no links or handles")
    if line.count(".") != 1 or "!" in line or "?" in line:
        raise ValueError("exactly one declarative sentence")
    for anchor in ("bathtub", "cousin twice", "8:10 bus", "puddle"):
        if anchor not in line:
            raise ValueError(f"specific detail missing: {anchor}")
    for beat in (NEGLECT, BETRAYAL, STORM, VERDICT):
        if beat not in line:
            raise ValueError(f"beat missing from line: {beat}")
    if not line.endswith("eloped with the gust."):
        raise ValueError("the verdict must land in the last words")
    if not line.isascii():
        raise ValueError("line must be ASCII English text")
    return line


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
