"""Taste of Home: One Line, One Trick — judged-artifact entry.

Writes a single home-recipe line to /output/entry.txt (UTF-8).
Standard library only.
"""

import os

LINE = (
    "Grandma's buttermilk biscuits: grate frozen butter, fold thrice, "
    "bake crowded in a hot cast-iron skillet till sizzle-crisp in "
    "buttery steam — Sunday at Grandma's; jam optional, self-control isn't."
)


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
