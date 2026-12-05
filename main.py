"""One line to my past self before that BTC trade.

Writes the entry text to /output/entry.txt.
"""

import os

LINE = "It's you from Friday: that 'cheap' BTC at $59,050 is $50,990 by Thursday \u2014 your dip-buy is a 14% haircut in a day. Close the laptop, touch grass, come back Monday."

if __name__ == "__main__":
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
