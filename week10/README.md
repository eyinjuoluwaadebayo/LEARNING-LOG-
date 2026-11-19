# Week 10: Expense Tracker

This folder contains a small command-line expense tracker.

## Files

- `argparse_greeting.py` takes a name and an optional `--shout` flag.
- `expense_tracker.py` handles terminal commands.
- `expense_data.py` contains functions for adding, editing, listing, saving,
  loading, summarizing, and exporting expenses.
- `traceback_practice.py` runs example errors for traceback practice.
- `test_expense_data.py` contains tests using Python's built-in `unittest`.

## Greeting example

Run these commands from this folder:

```bash
python argparse_greeting.py Ada
python argparse_greeting.py Ada --shout
python argparse_greeting.py --help
```

## Expense tracker

The tracker uses `expenses.json` in the current folder by default. Use
`--data-file` before the command to choose another JSON file.

```bash
python expense_tracker.py add 12.50 food --date 2026-11-19 --note lunch
python expense_tracker.py list
python expense_tracker.py edit 1 --amount 15 --note dinner
python expense_tracker.py delete 1
python expense_tracker.py summary 2026-11
python expense_tracker.py export expenses.csv
```

Amounts must be positive and have no more than two decimal places. Dates use
`YYYY-MM-DD`; if an add command has no `--date`, it uses today's date.
Categories cannot be blank. A monthly summary shows the total and the total for
each category. CSV exports include the expense ID, amount, category, date, and
note.

If the JSON file is missing, the tracker starts with an empty list. If the file
is damaged or has an invalid structure, it reports an error and does not save
over that file.

## Run the tests

```bash
python -m unittest -v
```

The tests use temporary folders and check adding, editing, deleting, input
validation, monthly summaries, JSON saving and loading, and CSV export.

## Traceback practice

Run one example at a time:

```bash
python traceback_practice.py zero
python traceback_practice.py type
python traceback_practice.py missing-file
```

Read each traceback from top to bottom. The `File ... line ... in ...` entries
show the call path. Find the last entry for `traceback_practice.py`; it points
to the line and function that triggered the error. The final line names the
error type and explains what went wrong.

| Example | Error | Cause in `traceback_practice.py` |
| --- | --- | --- |
| `zero` | `ZeroDivisionError` | Line 5 in `divide_by_zero` divides by zero. |
| `type` | `TypeError` | Line 9 in `wrong_type` combines text and a number. |
| `missing-file` | `FileNotFoundError` | Line 13 in `open_missing_file` opens a missing file. |
