"""Write the one-line 3-ingredient recipe entry."""

import os

LINE = (
    "Cabbage, white miso, butter: char wedges dry, cut-side down, "
    "5 min; baste in 1 tbsp miso butter until glossy-lacquered "
    "\u2014 smoky, salty-sweet, steakhouse-rich."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
