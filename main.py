#!/usr/bin/env python3
"""One honest, checkable prediction about Bitcoin and AI agents in 2027."""

import os

LINE = (
    "60% call: by Dec 31, 2027, one AI agent will publicly earn and spend "
    "over 1 BTC buying compute and data, no human signing each payment, "
    "yet its platform will cap it at $1,000 a day."
)
LIMIT = 200
TARGET = "/output/entry.txt"


def deliver(text):
    folder = os.path.dirname(TARGET)
    os.makedirs(folder, exist_ok=True)
    with open(TARGET, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(text)


if __name__ == "__main__":
    if not 1 <= len(LINE) <= LIMIT:
        raise SystemExit("prediction line out of range")
    deliver(LINE)
