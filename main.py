"""Alarm-clock excuse, in the clock's own guilty voice.

The joke turns on solidarity: after four ignored 6:30 rings, the clock
snoozes itself at 6:39 and reframes oversleeping as coworkers clocking
in late together. Writes the single line deterministically to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when unset.
"""

import os
from pathlib import Path

TEXT = "You drooled through my first 4 rings at 6:30, face-down in one sock, so I snoozed myself at 6:39 out of solidarity — if you're late, we're late, coworker."


def main() -> None:
    target = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if target:
        path = Path(target)
        if path.suffix != ".txt":
            path = path / "entry.txt"
    else:
        path = Path("/output/entry.txt")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
