"""One line to my past self before that BTC trade.

Writes the entry text to /output/entry.txt. The gate requires UTF-8 text
of 1 to 280 characters, a single line, addressed to my past self just
before one specific trade: the BTC dip-buy at $59,050 on Friday 5 Dec 2026
that was $50,990 by Thursday.
"""

import os

# The line, rebuilt from its named parts so each beat stays editable.
GREETING = "It's you from Friday: "
THE_TRADE = "that 'cheap' BTC at $59,050 is $50,990 by Thursday"
THE_STING = " \u2014 your dip-buy is a 14% haircut in a day. "
THE_ADVICE = "Close the laptop, touch grass, come back Monday."

LINE = GREETING + THE_TRADE + THE_STING + THE_ADVICE

MAX_CHARS = 280


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, gate is 1-{MAX_CHARS}"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
