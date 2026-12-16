"""One calm status line for a 3 A.M. production outage.

It names who holds the pager and when the next update lands, so a
tired engineer and a nervous customer can both breathe.
"""

from pathlib import Path

TEXT = (
    "03:00 - Production is down, the fix is identified, and Priya has "
    "the pager; next update in 15 minutes, and the coffee is on us."
)
LIMIT = 140
SPOT = Path("/output/entry.txt")


def check_text(text):
    """One status line, at most 140 characters, calm and specific."""
    if len(text) > LIMIT:
        raise ValueError(f"text runs {len(text)} chars, limit {LIMIT}")
    for needed in ("03:00", "Priya", "15 minutes"):
        if needed not in text:
            raise ValueError(f"text is missing {needed!r}")
    if "\n" in text or text.strip() != text:
        raise ValueError("text must fit on one clean line")


def send():
    check_text(TEXT)
    SPOT.parent.mkdir(parents=True, exist_ok=True)
    SPOT.write_text(TEXT, encoding="utf-8")
    if SPOT.read_text(encoding="utf-8") != TEXT:
        raise OSError("text on disk differs from the source")
    print(f"outage line written: {len(TEXT)} chars, {len(TEXT.split())} words")


if __name__ == "__main__":
    send()
