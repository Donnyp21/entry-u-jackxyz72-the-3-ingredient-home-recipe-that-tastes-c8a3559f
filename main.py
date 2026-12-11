#!/usr/bin/env python3
"""Charred Cabbage in Miso Butter — a 3-ingredient home recipe entry.

Three ingredients, one pan, no fuss: cabbage wedges charred dry for
smoke, then basted in miso butter until they shine like a steakhouse
side. This module simply prints the recipe line for the make.fun
bounty.
"""

LINE = (
    "Cabbage, white miso, butter: char wedges dry, cut-side down, 5 min; "
    "baste in 1 tbsp miso butter until glossy-lacquered — smoky, "
    "salty-sweet, steakhouse-rich."
)


def recipe_line() -> str:
    """Return the single-line recipe, exactly as entered."""
    return LINE


def main() -> None:
    print(recipe_line())


if __name__ == "__main__":
    main()
