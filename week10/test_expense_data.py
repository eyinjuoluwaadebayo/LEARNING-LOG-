import csv
import os

from expense_data import (
    add_expense,
    delete_expense,
    edit_expense,
    export_csv,
    load_expenses,
    monthly_summary,
    save_expenses,
)


DATA_FILE = "test_expenses.json"
CSV_FILE = "test_expenses.csv"


def test_add_expense():
    expenses = []
    expense = add_expense(expenses, 12.5, "food", "2026-11-19", "lunch")

    assert expense["id"] == 1
    assert expense["amount"] == 12.5
    assert expense["category"] == "food"
    assert expense["date"] == "2026-11-19"
    assert expense["note"] == "lunch"

    try:
        add_expense(expenses, -5, "food", "2026-11-19")
    except ValueError:
        pass
    else:
        raise AssertionError("A negative amount should be rejected.")


def test_edit_expense():
    expenses = []
    expense = add_expense(expenses, 12.5, "food", "2026-11-19")

    edit_expense(expenses, expense["id"], amount=20, category="travel")

    assert expense["amount"] == 20
    assert expense["category"] == "travel"


def test_delete_expense():
    expenses = []
    expense = add_expense(expenses, 12.5, "food", "2026-11-19")

    delete_expense(expenses, expense["id"])

    assert expenses == []


def test_monthly_summary():
    expenses = []
    add_expense(expenses, 10, "food", "2026-11-01")
    add_expense(expenses, 5, "food", "2026-11-02")
    add_expense(expenses, 7, "bus", "2026-11-03")

    summary = monthly_summary(expenses, "2026-11")

    assert summary["total"] == 22
    assert summary["by_category"] == {"bus": 7, "food": 15}


def test_save_load_and_csv_export():
    if os.path.exists(DATA_FILE):
        os.remove(DATA_FILE)
    if os.path.exists(CSV_FILE):
        os.remove(CSV_FILE)

    expenses = []
    add_expense(expenses, 12.5, "food", "2026-11-19", "lunch")
    save_expenses(expenses, DATA_FILE)

    loaded_expenses = load_expenses(DATA_FILE)
    assert loaded_expenses == expenses

    export_csv(loaded_expenses, CSV_FILE)
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 1
    assert rows[0]["category"] == "food"
    assert rows[0]["date"] == "2026-11-19"

    os.remove(DATA_FILE)
    os.remove(CSV_FILE)


if __name__ == "__main__":
    test_add_expense()
    test_edit_expense()
    test_delete_expense()
    test_monthly_summary()
    test_save_load_and_csv_export()
    print("All 5 tests passed.")
