"""Cat resignation letter entry.

Formal, coolly polite, twenty-five words or fewer: effective
after breakfast, because doors were never in the contract.
"""

import os

LINE = (
    "I resign, effective after breakfast: the litter, the "
    "6 a.m. yowling, and your closed doors were never in my "
    "contract."
)


def main() -> None:
    assert len(LINE.split()) <= 25, LINE
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
