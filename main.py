"""Write the cold brew concentrate recipe to /output/entry.txt."""

import os

RECIPE = (
    "100g coarse breadcrumb coffee + 800g cold water (1:8) in jar. "
    "Stir, cover, steep 16h room temp. Filter, don't squeeze. "
    "Dilute 1:2 over ice. Secret: sift fines out\u2014no bitterness."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
