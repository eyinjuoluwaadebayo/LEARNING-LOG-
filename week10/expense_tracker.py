import argparse
import sys
from datetime import date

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


def build_parser():
    parser = argparse.ArgumentParser(description="Track expenses from the terminal.")
    parser.add_argument(
        "--data-file",
        default="expenses.json",
        help="JSON file used to save expenses (default: expenses.json)",
    )
    commands = parser.add_subparsers(dest="command", required=True)

    add_command = commands.add_parser("add", help="add an expense")
    add_command.add_argument("amount", type=float)
    add_command.add_argument("category")
    add_command.add_argument("--date", default=date.today().isoformat())
    add_command.add_argument("--note", default="")

    edit_command = commands.add_parser("edit", help="edit an expense")
    edit_command.add_argument("expense_id", type=int)
    edit_command.add_argument("--amount", type=float)
    edit_command.add_argument("--category")
    edit_command.add_argument("--date")
    edit_command.add_argument("--note")

    delete_command = commands.add_parser("delete", help="delete an expense")
    delete_command.add_argument("expense_id", type=int)

    commands.add_parser("list", help="list all expenses")

    summary_command = commands.add_parser("summary", help="show a monthly summary")
    summary_command.add_argument("month", help="month to show, in YYYY-MM format")

    export_command = commands.add_parser("export", help="export expenses to CSV")
    export_command.add_argument("csv_file", help="path for the CSV file")

    return parser


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        expenses = load_expenses(args.data_file)

        if args.command == "add":
            expense = add_expense(
                expenses, args.amount, args.category, args.date, args.note
            )
            save_expenses(expenses, args.data_file)
            print(f"Added expense {expense['id']}.")
        elif args.command == "edit":
            edit_expense(
                expenses,
                args.expense_id,
                amount=args.amount,
                category=args.category,
                expense_date=args.date,
                note=args.note,
            )
            save_expenses(expenses, args.data_file)
            print(f"Updated expense {args.expense_id}.")
        elif args.command == "delete":
            delete_expense(expenses, args.expense_id)
            save_expenses(expenses, args.data_file)
            print(f"Deleted expense {args.expense_id}.")
        elif args.command == "list":
            if not expenses:
                print("No expenses yet.")
            for expense in list_expenses(expenses):
                print(
                    f"{expense['id']}: {expense['date']} | "
                    f"{expense['category']} | {expense['amount']:.2f} | "
                    f"{expense['note']}"
                )
        elif args.command == "summary":
            summary = monthly_summary(expenses, args.month)
            print(f"Total for {args.month}: {summary['total']:.2f}")
            for category, total in summary["by_category"].items():
                print(f"{category}: {total:.2f}")
        elif args.command == "export":
            export_csv(expenses, args.csv_file)
            print(f"Exported expenses to {args.csv_file}.")
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
