"""Pick unique lottery numbers using Python's random module."""

import argparse
import random


def pick_numbers(total_numbers: int = 49, selection_count: int = 6) -> list[int]:
    if total_numbers < 1:
        raise ValueError("The number pool must contain at least one number.")
    if not 1 <= selection_count <= total_numbers:
        raise ValueError("Selection count must be between 1 and the pool size.")
    return sorted(random.sample(range(1, total_numbers + 1), selection_count))


def main() -> None:
    parser = argparse.ArgumentParser(description="Pick unique lottery numbers.")
    parser.add_argument("--pool-size", type=int, default=49)
    parser.add_argument("--count", type=int, default=6)
    args = parser.parse_args()

    numbers = pick_numbers(args.pool_size, args.count)
    print(f"Your numbers: {numbers}")


if __name__ == "__main__":
    main()
