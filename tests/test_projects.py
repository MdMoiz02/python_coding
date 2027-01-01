import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import requests

from projects.api_health_checker import check_url
from projects.bank_account import BankAccount
from projects.dice_roller import roll_dice
from projects.file_organizer import organize
from projects.lottery_picker import pick_numbers
from projects.student_record import StudentRecord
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


class EncapsulationTests(unittest.TestCase):
    def test_bank_account_controls_balance_changes(self):
        account = BankAccount("  Alex  ", 100.0)
        account.deposit(25.0)
        account.withdraw(40.0)

        self.assertEqual(account.owner, "Alex")
        self.assertEqual(account.balance, 85.0)
        with self.assertRaises(AttributeError):
            account.balance = 0

    def test_bank_account_rejects_invalid_transactions(self):
        account = BankAccount("Alex", 20.0)

        with self.assertRaises(ValueError):
            account.deposit(0)
        with self.assertRaises(ValueError):
            account.withdraw(21.0)
        self.assertEqual(account.balance, 20.0)

    def test_student_record_validates_and_protects_grades(self):
        student = StudentRecord("Jordan")
        student.add_grade(80)
        student.add_grade(100)

        self.assertEqual(student.grades, (80, 100))
        self.assertEqual(student.average, 90)
        with self.assertRaises(AttributeError):
            student.grades = ()
        with self.assertRaises(ValueError):
            student.add_grade(101)
        self.assertEqual(student.grades, (80, 100))


class RandomProgramTests(unittest.TestCase):
    def test_roll_dice_returns_requested_values_in_range(self):
        with patch("projects.dice_roller.random.randint", side_effect=[2, 6, 1]) as randint:
            rolls = roll_dice(count=3, sides=6)

        self.assertEqual(rolls, [2, 6, 1])
        self.assertEqual(randint.call_count, 3)

    def test_roll_dice_rejects_invalid_arguments(self):
        with self.assertRaises(ValueError):
            roll_dice(count=0)
        with self.assertRaises(ValueError):
            roll_dice(sides=1)

    def test_lottery_picker_returns_sorted_unique_numbers(self):
        with patch(
            "projects.lottery_picker.random.sample",
            return_value=[8, 2, 5],
        ) as sample:
            numbers = pick_numbers(total_numbers=10, selection_count=3)

        self.assertEqual(numbers, [2, 5, 8])
        sample.assert_called_once_with(range(1, 11), 3)

    def test_lottery_picker_rejects_invalid_selection(self):
        with self.assertRaises(ValueError):
            pick_numbers(total_numbers=0, selection_count=1)
        with self.assertRaises(ValueError):
            pick_numbers(total_numbers=5, selection_count=6)


if __name__ == "__main__":
    unittest.main()
