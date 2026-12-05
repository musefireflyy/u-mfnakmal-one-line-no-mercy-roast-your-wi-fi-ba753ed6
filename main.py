#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single merciless roast of the author's Wi-Fi connection
to /output/entry.txt. No input, no network, no dependencies.
"""

import os

LINE = "My Wi-Fi has full bars and the spine of a jellyfish \u2014 it only works when nothing matters and ghosts me the second something does."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
