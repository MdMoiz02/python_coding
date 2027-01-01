"""Roll one or more dice using Python's random module."""

import argparse
import random


def roll_dice(count: int = 2, sides: int = 6) -> list[int]:
    if count < 1:
        raise ValueError("The number of dice must be at least one.")
    if sides < 2:
        raise ValueError("Each die must have at least two sides.")
    return [random.randint(1, sides) for _ in range(count)]


def main() -> None:
    parser = argparse.ArgumentParser(description="Roll one or more dice.")
    parser.add_argument("--count", type=int, default=2, help="number of dice")
    parser.add_argument("--sides", type=int, default=6, help="sides per die")
    args = parser.parse_args()

    rolls = roll_dice(args.count, args.sides)
    print(f"Rolls: {rolls}")
    print(f"Total: {sum(rolls)}")


if __name__ == "__main__":
    main()
