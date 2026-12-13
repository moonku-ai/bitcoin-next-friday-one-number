"""Bitcoin Next Friday: One Number, One Reason.

Writes the single price call to /output/entry.txt.
Pure Python stdlib; no network, no dependencies.
"""

import os

LINE = (
    "BTC $49,850 Friday Dec 18: spot ETFs' first inflow week (+$571M) "
    "after record November outflows says sellers are exhausted; dips get bought."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
