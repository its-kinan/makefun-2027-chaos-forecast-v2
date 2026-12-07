#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast.

Writes a single line (<=140 chars) forecasting how chaotic the 2027
economic crisis will be, to /output/entry.txt. Deterministic: no network,
no clock, no randomness; the same bytes every run.
"""

import os

LINE = (
    "In 2027 the pension statement comes on thinner paper, and the fund's "
    "advice is to retire later, spend less \u2014 and hope the paper holds."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
