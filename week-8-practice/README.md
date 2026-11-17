# Week 8 Library Practice

A small library program for practicing Python classes.

## Files

- `models.py` defines `Book`, `Member`, and `Loan`.
- `library.py` manages books, members, loans, and JSON data.
- `main.py` runs the interactive menu.
- `test_library.py` contains the pytest tests.

## Run the program

From this folder, run:

```bash
python main.py
```

The program saves library information in `library.json`.

## Run the tests

From this folder, run:

```bash
python -m pytest -q
```

## When are classes useful?

A `Book` class keeps each book's details together. A `Library` class keeps
the book collection and actions like borrowing and returning together.
