import csv
import json
import tempfile
import unittest
from pathlib import Path

from expense_data import (
    add_expense,
    delete_expense,
    edit_expense,
    export_csv,
    list_expenses,
    load_expenses,
    monthly_summary,
    save_expenses,
)


class ExpenseDataTests(unittest.TestCase):
    def setUp(self):
        self.temp_directory = tempfile.TemporaryDirectory()
        self.data_file = Path(self.temp_directory.name) / "expenses.json"
        self.expenses = []

    def tearDown(self):
        self.temp_directory.cleanup()

    def add_sample_expense(
        self, amount=12.5, category="food", expense_date="2026-11-19"
    ):
        return add_expense(self.expenses, amount, category, expense_date, "lunch")

    def test_add_expense_saves_its_details(self):
        expense = self.add_sample_expense()

        self.assertEqual(expense["id"], 1)
        self.assertEqual(expense["amount"], 12.5)
        self.assertEqual(expense["category"], "food")
        self.assertEqual(expense["date"], "2026-11-19")
        self.assertEqual(expense["note"], "lunch")

    def test_new_expenses_get_the_next_id(self):
        self.add_sample_expense()
        expense = add_expense(self.expenses, 3, "bus", "2026-11-20")

        self.assertEqual(expense["id"], 2)

    def test_add_rejects_zero_or_negative_amount(self):
        for amount in (0, -5):
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    add_expense(self.expenses, amount, "food", "2026-11-19")

    def test_add_rejects_amount_with_too_many_decimal_places(self):
        with self.assertRaises(ValueError):
            add_expense(self.expenses, 1.234, "food", "2026-11-19")

    def test_add_rejects_empty_category(self):
        with self.assertRaises(ValueError):
            add_expense(self.expenses, 5, "  ", "2026-11-19")

    def test_add_rejects_invalid_date(self):
        with self.assertRaises(ValueError):
            add_expense(self.expenses, 5, "food", "19-11-2026")

    def test_edit_changes_expense_details(self):
        expense = self.add_sample_expense()

        edit_expense(
            self.expenses,
            expense["id"],
            amount=20,
            category="travel",
            expense_date="2026-11-20",
            note="bus fare",
        )

        self.assertEqual(expense["amount"], 20)
        self.assertEqual(expense["category"], "travel")
        self.assertEqual(expense["date"], "2026-11-20")
        self.assertEqual(expense["note"], "bus fare")

    def test_edit_can_change_only_one_field(self):
        expense = self.add_sample_expense()
        edit_expense(self.expenses, expense["id"], note="dinner")

        self.assertEqual(expense["note"], "dinner")
        self.assertEqual(expense["amount"], 12.5)

    def test_edit_rejects_invalid_amount_without_changing_expense(self):
        expense = self.add_sample_expense()

        with self.assertRaises(ValueError):
            edit_expense(self.expenses, expense["id"], amount=-1)

        self.assertEqual(expense["amount"], 12.5)

    def test_edit_requires_at_least_one_field(self):
        expense = self.add_sample_expense()

        with self.assertRaises(ValueError):
            edit_expense(self.expenses, expense["id"])

    def test_edit_rejects_missing_id(self):
        with self.assertRaises(ValueError):
            edit_expense(self.expenses, 99, note="missing")

    def test_delete_removes_an_expense(self):
        expense = self.add_sample_expense()
        deleted = delete_expense(self.expenses, expense["id"])

        self.assertEqual(deleted["id"], expense["id"])
        self.assertEqual(self.expenses, [])

    def test_delete_rejects_missing_id(self):
        with self.assertRaises(ValueError):
            delete_expense(self.expenses, 99)

    def test_list_orders_expenses_by_date(self):
        add_expense(self.expenses, 5, "food", "2026-11-20")
        add_expense(self.expenses, 3, "bus", "2026-11-18")

        ordered = list_expenses(self.expenses)

        self.assertEqual(ordered[0]["date"], "2026-11-18")
        self.assertEqual(self.expenses[0]["date"], "2026-11-20")

    def test_monthly_summary_totals_and_categories(self):
        add_expense(self.expenses, 10, "food", "2026-11-01")
        add_expense(self.expenses, 5, "food", "2026-11-02")
        add_expense(self.expenses, 7, "bus", "2026-11-03")
        add_expense(self.expenses, 100, "food", "2026-10-31")

        summary = monthly_summary(self.expenses, "2026-11")

        self.assertEqual(summary["total"], 22)
        self.assertEqual(summary["by_category"], {"bus": 7, "food": 15})

    def test_monthly_summary_rejects_invalid_month(self):
        with self.assertRaises(ValueError):
            monthly_summary(self.expenses, "November 2026")

    def test_load_returns_an_empty_list_when_file_is_missing(self):
        self.assertEqual(load_expenses(self.data_file), [])

    def test_save_and_load_keep_expenses(self):
        self.add_sample_expense()
        save_expenses(self.expenses, self.data_file)

        loaded_expenses = load_expenses(self.data_file)

        self.assertEqual(loaded_expenses, self.expenses)

    def test_invalid_json_does_not_change_the_file(self):
        broken_data = "{broken"
        self.data_file.write_text(broken_data, encoding="utf-8")

        with self.assertRaises(ValueError):
            load_expenses(self.data_file)

        self.assertEqual(self.data_file.read_text(encoding="utf-8"), broken_data)

    def test_invalid_expense_data_does_not_change_the_file(self):
        invalid_data = '[{"id": 1}]'
        self.data_file.write_text(invalid_data, encoding="utf-8")

        with self.assertRaises(ValueError):
            load_expenses(self.data_file)

        self.assertEqual(self.data_file.read_text(encoding="utf-8"), invalid_data)

    def test_csv_export_writes_header_and_expense(self):
        self.add_sample_expense()
        csv_file = Path(self.temp_directory.name) / "expenses.csv"

        export_csv(self.expenses, csv_file)

        with open(csv_file, "r", newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))

        self.assertEqual(
            list(rows[0]),
            ["id", "amount", "category", "date", "note"],
        )
        self.assertEqual(rows[0]["category"], "food")
        self.assertEqual(rows[0]["date"], "2026-11-19")


if __name__ == "__main__":
    unittest.main()
