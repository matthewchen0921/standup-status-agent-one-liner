"""Standup Status: The AI Agent One-Liner entry.

Writes one status update (at most 160 characters) to /output/entry.txt:
what shipped yesterday, what is on today, and what is blocking it.
"""

import os

ENTRY = (
    "Yesterday I deleted 8,412 lines; the app got faster and smugger. "
    "Today: teaching retries to stop after 3, not 3,000. "
    "Blocked: prod logs end mid-sentence, like\u2014"
)


def main() -> None:
    # The blocker demonstrates itself: the line is cut off mid-sentence,
    # exactly like the production logs it is complaining about.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
