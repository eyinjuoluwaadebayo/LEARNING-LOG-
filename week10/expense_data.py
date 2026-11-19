import csv
import json
import math
from datetime import date


CSV_FIELDS = ["id", "amount", "category", "date", "note"]


def validate_expense(amount, category, expense_date, note=""):
    try:
        amount = float(amount)
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Amount must be a number.") from None

    if not math.isfinite(amount) or amount <= 0:
        raise ValueError("Amount must be greater than zero.")
    if round(amount, 2) != amount:
        raise ValueError("Amount can have at most two decimal places.")
    if not isinstance(category, str) or not category.strip():
        raise ValueError("Category cannot be empty.")
    if not isinstance(note, str):
        raise ValueError("Note must be text.")
    if not isinstance(expense_date, str):
        raise ValueError("Date must use YYYY-MM-DD.")

    try:
        parsed_date = date.fromisoformat(expense_date)
    except ValueError:
        raise ValueError("Date must use YYYY-MM-DD.") from None

    if parsed_date.isoformat() != expense_date:
        raise ValueError("Date must use YYYY-MM-DD.")

    return amount, category.strip(), expense_date, note.strip()


def add_expense(expenses, amount, category, expense_date, note=""):
    amount, category, expense_date, note = validate_expense(
        amount, category, expense_date, note
    )
    next_id = max((expense["id"] for expense in expenses), default=0) + 1
    expense = {
        "id": next_id,
        "amount": amount,
        "category": category,
        "date": expense_date,
        "note": note,
    }
    expenses.append(expense)
    return expense


def find_expense(expenses, expense_id):
    for expense in expenses:
        if expense["id"] == expense_id:
            return expense
    raise ValueError(f"No expense with ID {expense_id}.")


def edit_expense(
    expenses, expense_id, amount=None, category=None, expense_date=None, note=None
):
    if amount is None and category is None and expense_date is None and note is None:
        raise ValueError("Enter at least one field to edit.")

    expense = find_expense(expenses, expense_id)
    new_amount = expense["amount"] if amount is None else amount
    new_category = expense["category"] if category is None else category
    new_date = expense["date"] if expense_date is None else expense_date
    new_note = expense["note"] if note is None else note

    new_amount, new_category, new_date, new_note = validate_expense(
        new_amount, new_category, new_date, new_note
    )

    expense["amount"] = new_amount
    expense["category"] = new_category
    expense["date"] = new_date
    expense["note"] = new_note
    return expense


def delete_expense(expenses, expense_id):
    expense = find_expense(expenses, expense_id)
    expenses.remove(expense)
    return expense


def list_expenses(expenses):
    return sorted(expenses, key=lambda expense: (expense["date"], expense["id"]))


def validate_month(month):
    if not isinstance(month, str) or len(month) != 7 or month[4] != "-":
        raise ValueError("Month must use YYYY-MM.")

    try:
        parsed_date = date.fromisoformat(month + "-01")
    except ValueError:
        raise ValueError("Month must use YYYY-MM.") from None

    if parsed_date.isoformat() != month + "-01":
        raise ValueError("Month must use YYYY-MM.")
    return month


def monthly_summary(expenses, month):
    month = validate_month(month)
    category_totals = {}
    total = 0

    for expense in expenses:
        if expense["date"].startswith(month):
            total += expense["amount"]
            category = expense["category"]
            category_totals[category] = (
                category_totals.get(category, 0) + expense["amount"]
            )

    category_totals = {
        category: round(amount, 2)
        for category, amount in sorted(category_totals.items())
    }
    return {"total": round(total, 2), "by_category": category_totals}


def save_expenses(expenses, file_path):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def load_expenses(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            expenses = json.load(file)
    except FileNotFoundError:
        return []
    except (json.JSONDecodeError, UnicodeDecodeError) as error:
        raise ValueError("The expense file is not valid JSON text.") from error

    if not isinstance(expenses, list):
        raise ValueError("The expense file must contain a list.")

    used_ids = []
    for expense in expenses:
        if not isinstance(expense, dict) or set(expense) != set(CSV_FIELDS):
            raise ValueError("The expense file has an invalid expense.")
        if (
            not isinstance(expense["id"], int)
            or isinstance(expense["id"], bool)
            or expense["id"] < 1
            or expense["id"] in used_ids
        ):
            raise ValueError("The expense file has an invalid expense ID.")
        if not isinstance(expense["amount"], (int, float)):
            raise ValueError("The expense file has an invalid amount.")

        validate_expense(
            expense["amount"],
            expense["category"],
            expense["date"],
            expense["note"],
        )
        used_ids.append(expense["id"])

    return expenses


def export_csv(expenses, file_path):
    with open(file_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(list_expenses(expenses))
