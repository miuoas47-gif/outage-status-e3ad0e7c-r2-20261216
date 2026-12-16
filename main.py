#!/usr/bin/env python3
"""Write one calm 3 a.m. outage status-page line to output.txt and print it."""

import os

LINE = (
    "03:07 — All core systems are stable: the fire is contained to one "
    "rack, the backups are in a taxi, and Dave's laptop is now the "
    "primary database."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "output.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
