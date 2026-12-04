"""Bitcoin Price Call entry: write one short forecast to /output/entry.txt.

Deterministic, stdlib only, no network, no randomness, no reads outside
this repository. The forecast is a fixed string constant, so both grader
runs produce byte-identical output.
"""

import os

FORECAST = (
    "Bitcoin: $52,800 at 21:00 WIB Dec 5 (14:00 UTC). "
    "$1.45B longs flushed; $50,000 held twice, low $50,508. "
    "Fear at 6, capitulation, and nothing lands before then "
    "\u2014 Fed hike Dec 9 \u2014 so the 12% selloff retraces to the "
    "Dec 3 close ~$52,736. Wrong if BTC closes under $50,000."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
