"""Manage tasks in a SQLite database."""

import argparse
import sqlite3
from pathlib import Path


DEFAULT_DATABASE = Path(__file__).with_name("tasks.db")


def connect(database: Path) -> sqlite3.Connection:
    connection = sqlite3.connect(database)
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            description TEXT NOT NULL,
            completed INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
        """
    )
    return connection


def add_task(database: Path, description: str) -> int:
    with connect(database) as connection:
        cursor = connection.execute(
            "INSERT INTO tasks (description) VALUES (?)",
            (description,),
        )
        return int(cursor.lastrowid)


def list_tasks(database: Path) -> list[tuple[int, str, bool]]:
    with connect(database) as connection:
        rows = connection.execute(
            "SELECT id, description, completed FROM tasks ORDER BY id"
        ).fetchall()
    return [(task_id, description, bool(completed)) for task_id, description, completed in rows]


def complete_task(database: Path, task_id: int) -> bool:
    with connect(database) as connection:
        cursor = connection.execute(
            "UPDATE tasks SET completed = 1 WHERE id = ?",
            (task_id,),
        )
        return cursor.rowcount > 0


def delete_task(database: Path, task_id: int) -> bool:
    with connect(database) as connection:
        cursor = connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,),
        )
        return cursor.rowcount > 0


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Manage a SQLite task list.")
    parser.add_argument("--database", type=Path, default=DEFAULT_DATABASE)
    subcommands = parser.add_subparsers(dest="command", required=True)

    add_parser = subcommands.add_parser("add")
    add_parser.add_argument("description")
    subcommands.add_parser("list")

    done_parser = subcommands.add_parser("done")
    done_parser.add_argument("task_id", type=int)

    delete_parser = subcommands.add_parser("delete")
    delete_parser.add_argument("task_id", type=int)
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.command == "add":
        task_id = add_task(args.database, args.description)
        print(f"Added task {task_id}: {args.description}")
    elif args.command == "list":
        tasks = list_tasks(args.database)
        if not tasks:
            print("No tasks.")
        for task_id, description, completed in tasks:
            marker = "[x]" if completed else "[ ]"
            print(f"{marker} {task_id}: {description}")
    elif args.command == "done":
        print(
            f"Completed task {args.task_id}"
            if complete_task(args.database, args.task_id)
            else f"Task {args.task_id} was not found."
        )
    elif args.command == "delete":
        print(
            f"Deleted task {args.task_id}"
            if delete_task(args.database, args.task_id)
            else f"Task {args.task_id} was not found."
        )


if __name__ == "__main__":
    main()
