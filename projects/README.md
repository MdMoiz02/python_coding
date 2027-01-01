# Automation and API Projects

Install the external dependency and run these projects from the repository root:

```bash
python3 -m pip install -r requirements.txt
```

## API health checker

Checks one or more URLs and reports their HTTP status and response time:

```bash
python3 projects/api_health_checker.py
python3 projects/api_health_checker.py --urls https://api.github.com https://httpbin.org/status/200
```

## File organizer

Moves files from a directory into folders named by file extension. Use `--dry-run` before moving anything:

```bash
python3 projects/file_organizer.py ~/Downloads --dry-run
python3 projects/file_organizer.py ~/Downloads
```

## SQLite task tracker

Stores tasks in `tasks.db` and supports adding, listing, completing, and deleting tasks:

```bash
python3 projects/task_tracker.py add "Review pull request"
python3 projects/task_tracker.py list
python3 projects/task_tracker.py done 1
python3 projects/task_tracker.py delete 1
```

## Encapsulation examples

These examples keep object state private and expose safe operations:

```bash
python3 projects/bank_account.py
python3 projects/student_record.py
```

`BankAccount` validates deposits and withdrawals, while `StudentRecord` exposes
grades as an immutable tuple and checks each grade before storing it.

## Random number examples

Roll dice or pick a sorted set of unique numbers with Python's standard-library
`random` module:

```bash
python3 projects/dice_roller.py --count 3 --sides 8
python3 projects/lottery_picker.py --pool-size 49 --count 6
```
