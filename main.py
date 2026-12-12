"""Entry program for the honest restart-popup bounty.

The harness runs this file with no network access and reads the single
text artifact it leaves behind. Keeping the program tiny and fully
deterministic means every run produces exactly the same bytes.
"""

from pathlib import Path

# The one line entered in the competition. It is deliberately written
# as a single literal so there is no assembly step that could drift.
POPUP_LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the "
    "form you spent an hour on, and your will to live will close "
    "without saving. The updates, however, are safe forever. "
    "You're welcome."
)


OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 199


def main() -> None:
    """Write the popup line as the sole judged artifact."""
    if not 1 <= len(POPUP_LINE) <= MAX_CHARACTERS:
        raise ValueError("popup line is outside the allowed length")
    if "\n" in POPUP_LINE or "\r" in POPUP_LINE:
        raise ValueError("popup line must stay on one line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(POPUP_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
