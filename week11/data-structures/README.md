# Python Data Structures

## Introduction

Data structures are ways of organizing and storing data in a computer so that it can be accessed and used efficiently.

Python provides different data structures, including lists, dictionaries, stacks and queues. Each one is useful for different situations.

## 1. Lists

A list is an ordered collection that allows us to store multiple items in one variable.

Example:

```python
students = ["Samuel", "Wisdom", "David"]

print(students[0])
```

Output:

```text
Samuel
```

**When to use a list:**

- Storing a collection of student names.
- Keeping a ranked list of scores.
- Storing items that need to maintain their order.

## 2. Dictionaries

A dictionary stores information in key-value pairs. Each key acts as an identifier that allows us to access its associated value.

Example:

```python
phone_book = {
    "Samuel": "08012345678",
    "Wisdom": "08098765432"
}

print(phone_book["Samuel"])
```

Output:

```text
08012345678
```

**When to use a dictionary:**

- Looking up a phone number using someone's name.
- Storing student information using student IDs.
- Finding information using a unique identifier.

## 3. Stacks

A stack follows the LIFO (Last In, First Out) principle. This means the last item added is the first item removed.

In Python, a list can be used to implement a stack with `append()` and `pop()`.

Example:

```python
history = []

history.append("First action")
history.append("Second action")
history.append("Third action")

history.pop()

print(history)
```

Output:

```text
['First action', 'Second action']
```

**When to use a stack:**

- Implementing an undo feature in a text editor.
- Managing browser history.
- Checking whether brackets are correctly matched.

## 4. Queues

A queue follows the FIFO (First In, First Out) principle. This means the first item added is the first item removed.

In Python, we can use `collections.deque` to implement a queue efficiently.

Example:

```python
from collections import deque

printer_queue = deque()

printer_queue.append("Samuel")
printer_queue.append("Wisdom")
printer_queue.append("David")

printer_queue.popleft()

print(printer_queue)
```

Output:

```text
deque(['Wisdom', 'David'])
```

**When to use a queue:**

- Managing documents waiting to be printed.
- Managing customers waiting at a bank.
- Processing tasks in the order they arrive.

## Choosing the Right Data Structure

| Problem | Data Structure | Reason |
|---|---|---|
| Storing students' names | List | Keeps an ordered collection |
| Finding a phone number by name | Dictionary | Uses keys to retrieve values |
| Implementing an undo feature | Stack | Last action is undone first |
| Managing a printer queue | Queue | First document submitted is printed first |
| Keeping scores in order | List | Stores and maintains an ordered collection |

## Conclusion

Lists, dictionaries, stacks and queues all organize data differently.

Choosing the right data structure depends on the problem being solved and how the data needs to be accessed, added or removed.

Understanding these structures helps programmers write more organized and efficient programs.