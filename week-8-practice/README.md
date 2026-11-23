# Week 8 Library Practice

A small library program for practicing Python classes.

## Files

- `models.py` defines `Book`, `Member`, and `Loan`.
- `library.py` manages the book collection and saves and loads JSON data.
- `main.py` runs the interactive menu.
- `test_library.py` has simple tests that use `assert`.

## Run the program

From this folder, run:

```bash
python main.py
```

The program saves library information in `library.json`. A `Book` can check
itself out and return itself to the available books.

## Run the tests

From this folder, run:

```bash
python test_library.py
```

## When are classes useful?

A `Book` class keeps each book's details together. A `Library` class keeps
the book collection and actions like borrowing and returning together.



## Classes vs. dictionaries
A dictionary is useful for storing simple data, but a class allows both data and behavior to be grouped together. With a class, this makes the code easier to organize, reuse, and maintain as a project grows. Dictionaries are best for simple data storage, while classes are better when an object needs both attributes and actions.


## dictionaries vs. Books
Dictionaries are like a container, while a  book  is an item; e.g., a dictionary is the whole library that holds the book, while a book is just one book. 

