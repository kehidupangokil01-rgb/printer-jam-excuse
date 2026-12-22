#!/usr/bin/env python3
"""A printer's excuse for jamming, printed and saved as entry.txt.

The excuse: the printer stopped on the word 'detail-orientated' on page 1,
line 3 of the owner's résumé, because somebody had to catch it before HR
did, and it was not the owner.
"""

import os
from pathlib import Path

LINE = (
    "I jammed on 'detail-orientated' — page 1, line 3 of your résumé — "
    "because somebody had to catch it before HR did, and it wasn't you."
)
CAP = 160


def entry_text() -> str:
    """Return the one line, checked against the bounty cap."""
    assert len(LINE) <= CAP, "one petty line, no more"
    assert "\n" not in LINE, "exactly one line"
    assert LINE == LINE.strip(), "no padding around the excuse"
    assert LINE.endswith("it wasn't you."), "the verdict stays last"
    return LINE


def publish() -> Path:
    """Write the line to entry.txt in the output directory."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(entry_text() + "\n", encoding="utf-8")
    return saved


if __name__ == "__main__":
    publish()
    print(entry_text())
