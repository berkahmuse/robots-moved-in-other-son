"""Write one single-line joke about robots taking over everyday life."""

import os

JOKE = (
    "Since the robots moved in next door, they've learned every name, "
    "returned parcels before we knew they were lost, and my mother now "
    "introduces me as 'the other son.'"
)


def validate(joke: str) -> str:
    """Return the joke unchanged once it satisfies the one-line gate."""
    if not 1 <= len(joke) <= 240:
        raise ValueError("entry must be 1-240 characters")
    if "\n" in joke or joke != joke.strip():
        raise ValueError("entry must be one trimmed line")
    return joke


def main() -> None:
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
