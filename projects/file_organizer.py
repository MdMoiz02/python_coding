"""Organize files by moving each file into an extension-based folder."""

import argparse
import shutil
from pathlib import Path


def organize(directory: Path, dry_run: bool = False) -> list[tuple[Path, Path]]:
    if not directory.exists():
        raise FileNotFoundError(f"Directory does not exist: {directory}")
    if not directory.is_dir():
        raise NotADirectoryError(f"Not a directory: {directory}")

    moves: list[tuple[Path, Path]] = []
    for source in sorted(directory.iterdir()):
        if not source.is_file():
            continue

        extension = source.suffix.lower().lstrip(".") or "others"
        destination_dir = directory / extension
        destination = destination_dir / source.name

        if source == destination:
            continue
        if destination.exists():
            continue

        moves.append((source, destination))
        if not dry_run:
            destination_dir.mkdir(exist_ok=True)
            shutil.move(str(source), str(destination))

    return moves


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Organize files by extension.")
    parser.add_argument("directory", type=Path)
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show moves without changing files.",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    try:
        moves = organize(args.directory, args.dry_run)
    except (FileNotFoundError, NotADirectoryError) as error:
        raise SystemExit(str(error))

    action = "Would move" if args.dry_run else "Moved"
    for source, destination in moves:
        print(f"{action}: {source.name} -> {destination.relative_to(args.directory)}")

    if not moves:
        print("No files need to be moved.")


if __name__ == "__main__":
    main()
