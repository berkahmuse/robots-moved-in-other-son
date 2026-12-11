"""Write one single-line joke about robots taking over everyday life."""

import os

JOKE = (
    "Since the robots moved in next door, they've learned every name, "
    "returned parcels before we knew they were lost, and my mother now "
    "introduces me as 'the other son.'"
)


def main() -> None:
    assert 1 <= len(JOKE) <= 240
    assert "\n" not in JOKE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
