import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import requests

from projects.api_health_checker import check_url
from projects.file_organizer import organize
from projects.task_tracker import (
    add_task,
    complete_task,
    delete_task,
    list_tasks,
)


class ApiHealthCheckerTests(unittest.TestCase):
    def test_successful_response(self):
        response = Mock(status_code=200, ok=True)
        with patch("projects.api_health_checker.requests.get", return_value=response):
            result = check_url("https://example.com")

        self.assertTrue(result["ok"])
        self.assertEqual(result["status"], 200)

    def test_request_error(self):
        with patch(
            "projects.api_health_checker.requests.get",
            side_effect=requests.Timeout("timed out"),
        ):
            result = check_url("https://example.com")

        self.assertFalse(result["ok"])
        self.assertEqual(result["status"], 0)


class FileOrganizerTests(unittest.TestCase):
    def test_dry_run_does_not_move_file(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            source = directory / "notes.txt"
            source.write_text("hello", encoding="utf-8")

            moves = organize(directory, dry_run=True)

            self.assertEqual(len(moves), 1)
            self.assertTrue(source.exists())

    def test_moves_file_into_extension_folder(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            directory = Path(temporary_directory)
            source = directory / "notes.txt"
            source.write_text("hello", encoding="utf-8")

            organize(directory)

            self.assertFalse(source.exists())
            self.assertTrue((directory / "txt" / "notes.txt").exists())


class TaskTrackerTests(unittest.TestCase):
    def test_task_lifecycle(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            database = Path(temporary_directory) / "tasks.db"

            task_id = add_task(database, "Review code")
            tasks = list_tasks(database)
            self.assertEqual(tasks, [(task_id, "Review code", False)])

            self.assertTrue(complete_task(database, task_id))
            self.assertEqual(list_tasks(database), [(task_id, "Review code", True)])

            self.assertTrue(delete_task(database, task_id))
            self.assertEqual(list_tasks(database), [])


if __name__ == "__main__":
    unittest.main()
