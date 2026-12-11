"""Write the one-line 3-ingredient recipe entry."""

import os

LINE = (
    "Cabbage wedges, white miso, butter: char the cut sides hard "
    "in a dry pan, then baste with miso butter until glossy "
    "\u2014 tastes like a steakhouse side."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
