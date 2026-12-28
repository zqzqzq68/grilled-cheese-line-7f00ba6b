"""Write the one-line grilled cheese recipe to /output/entry.txt."""

import os

RECIPE = (
    "Mayo two thick sourdough slices edge to edge, dust the outsides "
    "with Parmesan, fill with grated sharp cheddar and mozzarella, and "
    "cook covered over low heat 3 minutes a side until golden and molten."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 199, len(RECIPE)
    assert "\n" not in RECIPE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
