# Week 9 - File Organizer

## Project Description

This project organizes files into folders based on their file types or modification dates.

## Project Files

- `main.py` - Runs the file organizer.
- `organizer.py` - Contains the file organization functions.
- `test_file_organizer.py` - Contains tests for the organizer functions.
- `debug_demo.py` - Demonstrates Python debugging using `breakpoint()`.
- `requirements.txt` - Lists the project dependencies.

## Setting Up the Virtual Environment

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Tests

Run the tests using:

```bash
python -m pytest -p no:cacheprovider
```

## Debugging

The `debug_demo.py` file demonstrates Python's built-in `breakpoint()` function.

Run it with:

```bash
python debug_demo.py
```

When Python reaches `breakpoint()`, execution pauses and opens the debugger.

Useful debugger commands:

- `n` - Execute the next line.
- `s` - Step into a function.
- `c` - Continue execution.
- `p name` - Print the value of `name`.
- `p age` - Print the value of `age`.
- `q` - Quit the debugger.