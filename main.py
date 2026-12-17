"""Sticky-note setup notes, distilled into a single runnable line."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CEILING = 280


def emit() -> None:
    # line.txt sits beside this script, no sticky note required to find it.
    note = (ROOT / "line.txt").read_text(encoding="utf-8").strip()
    assert note, "sticky note came up blank"
    assert "\n" not in note, "one line only, unlike the sticky notes"
    assert len(note) <= CEILING, "over the character gate"
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(note + "\n", encoding="utf-8")
    print(note)


if __name__ == "__main__":
    emit()
