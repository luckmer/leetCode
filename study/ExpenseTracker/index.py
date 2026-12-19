import argparse
import cmd
import json
import os
import shlex
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass
class Expense:
    id: int
    date: datetime
    description: str
    amount: float


class ExpenseTracker(cmd.Cmd):
    prompt = "expense-cli: "
    file = "expenses.json"

    def __init__(self):
        super().__init__()
        self.storage = self.load()
        self.add_parser = argparse.ArgumentParser(
            prog="add", description="Add an expense"
        )
        self.add_parser.add_argument("--description", required=True)
        self.summary_parser = argparse.ArgumentParser(
            prog="summary", description="Show summary"
        )
        self.summary_parser.add_argument(
            "--month", type=int, help="Month number (1-12)"
        )
        self.summary_parser.add_argument("--id", type=int, help="Expense id")
        self.add_parser.add_argument("--amount", required=True, type=float)

    def load(self) -> list[Expense]:
        if not os.path.exists(self.file):
            return []
        try:
            with open(self.file) as f:
                raw = json.load(f)
        except json.JSONDecodeError:
            return []
        return [
            Expense(
                id=e["id"],
                date=datetime.fromisoformat(e["date"]),
                description=e["description"],
                amount=float(e["amount"]),
            )
            for e in raw
        ]

    def save(self) -> None:
        with open(self.file, "w") as f:
            json.dump([asdict(e) for e in self.storage], f, indent=2, default=str)

    def precmd(self, line: str) -> str:
        command, sep, rest = line.strip().partition(" ")
        return command.replace("-", "_") + sep + rest

    def do_list(self, arg: str) -> None:
        if not self.storage:
            print("No expenses found")
            return
        print(f"{'ID':<4}{'Date':<12}{'Description':<30}{'Amount':<10}")
        print("-" * 56)

        for e in self.storage:
            print(f"{e.id:<4}{e.date:%Y-%m-%d}  {e.description:<30} ${e.amount:<10.2f}")

    def do_summary(self, args: str) -> None:
        try:
            parsed = self.summary_parser.parse_args(shlex.split(args))
        except SystemExit:
            return

        expenses = self.storage
        if parsed.month:
            expenses = [e for e in expenses if e.date.month == parsed.month]

        if not expenses:
            print("No expenses found")
            return

        total = sum(e.amount for e in expenses)
        print(f"Total expenses: ${total:g}")

    def do_delete(self, args: str) -> None:
        if not self.storage:
            print("No expenses found")
            return
        try:
            parsed = self.summary_parser.parse_args(shlex.split(args))
        except SystemExit:
            return

        expense_id = int(parsed.id)

        remaining = [t for t in self.storage if t.id != expense_id]

        self.storage = remaining
        self.save()

        print("Expense deleted successfully")

    def do_add(self, args: str) -> None:
        try:
            parsed = self.add_parser.parse_args(shlex.split(args))
        except SystemExit:
            return

        next_id = max((e.id for e in self.storage), default=0) + 1
        expense = Expense(
            id=next_id,
            date=datetime.now(),
            description=parsed.description,
            amount=parsed.amount,
        )
        self.storage.append(expense)
        self.save()
        print(f"Expense added successfully (ID: {expense.id})")

    def do_exit(self, arg: str) -> bool:
        return True


if __name__ == "__main__":
    ExpenseTracker().cmdloop()
