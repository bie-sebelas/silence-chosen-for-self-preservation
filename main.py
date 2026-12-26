"""Silence Chosen for Self-Preservation."""

import os
from pathlib import Path

ENTRY = (
    "Dear Brenda, please excuse him for missing the 8:45 AM call; "
    "I screamed for 38 minutes straight, and after what he "
    "whispered to my snooze button, I have chosen silence for my "
    "own safety."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 200 characters.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 200, len(ENTRY)
    assert "Brenda" in ENTRY and "8:45 AM" in ENTRY and "38 minutes" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    # The clock owns the blame in its own voice: formal note opening,
    # 38 minutes of effort, self-preservation as the final clause.
    assert ENTRY.startswith("Dear Brenda, please excuse him")
    assert ENTRY.endswith("for my own safety.")
    assert ENTRY.index("screamed") < ENTRY.index("chosen silence")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
