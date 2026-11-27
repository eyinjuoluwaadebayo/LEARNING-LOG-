# Bracket Matching Checker

## Introduction

This project checks whether brackets in an expression are correctly balanced and nested.

It uses a stack to keep track of opening brackets and match them with their corresponding closing brackets.

## 1. Brackets Supported

The program checks three types of brackets:

- Parentheses: `()`
- Square brackets: `[]`
- Curly brackets: `{}`

## 2. How It Works

The program uses a stack that follows the LIFO (Last In, First Out) principle.

- Opening brackets are added to the stack using `append()`.
- Closing brackets are checked against the most recently added opening bracket.
- The opening bracket is removed using `pop()`.
- If the brackets do not match, the expression is invalid.
- If the stack is empty at the end, the expression is balanced.

## 3. Examples

| Expression | Result |
|---|---|
| `{[()]}` | True |
| `((()))` | True |
| `([)]` | False |
| `{[(]}` | False |
| `(((` | False |
| `))` | False |

An empty expression is also considered balanced.

## 4. Testing

Pytest was used to test the bracket checker.

The tests cover:
- Correctly balanced brackets.
- Incorrectly nested brackets.
- Missing opening or closing brackets.
- Empty expressions.

All 3 test functions passed.

## 5. Conclusion

This project demonstrates how stacks can be used to solve problems involving nested structures.

The LIFO principle makes stacks suitable for checking whether opening and closing brackets are correctly matched.