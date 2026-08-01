"""
Simple storage layer: keeps expenses in memory (a list) and
mirrors them to a local JSON file so data survives a server restart.

Kept deliberately simple (no database) per the assignment instructions.
Not thread-safe / not meant for concurrent production use — fine for
this assignment's scope.
"""
import json
from pathlib import Path
from typing import List, Optional
from src.models import Expense

DATA_FILE = Path(__file__).parent.parent / "expenses.json"


class ExpenseStore:
    def __init__(self, data_file: Path = DATA_FILE):
        self.data_file = data_file
        self._expenses: List[Expense] = []
        self._next_id = 1
        self._load()

    def _load(self):
        """Load expenses from the JSON file, if it exists."""
        if self.data_file.exists():
            raw = json.loads(self.data_file.read_text())
            self._expenses = [Expense(**item) for item in raw]
            if self._expenses:
                self._next_id = max(e.id for e in self._expenses) + 1

    def _save(self):
        """Persist current state to the JSON file."""
        data = [e.model_dump(mode="json") for e in self._expenses]
        self.data_file.write_text(json.dumps(data, indent=2, default=str))

    def add(self, expense_data) -> Expense:
        expense = Expense(id=self._next_id, **expense_data.model_dump())
        self._expenses.append(expense)
        self._next_id += 1
        self._save()
        return expense

    def get_all(self) -> List[Expense]:
        return self._expenses

    def get_by_category(self, category: str) -> List[Expense]:
        return [e for e in self._expenses if e.category.lower() == category.lower()]

    def delete(self, expense_id: int) -> bool:
        original_len = len(self._expenses)
        self._expenses = [e for e in self._expenses if e.id != expense_id]
        deleted = len(self._expenses) < original_len
        if deleted:
            self._save()
        return deleted

    def total(self) -> float:
        return round(sum(e.amount for e in self._expenses), 2)

    def total_by_category(self) -> dict:
        totals: dict[str, float] = {}
        for e in self._expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return {cat: round(amt, 2) for cat, amt in totals.items()}

    def clear(self):
        """Used by tests to reset state between test runs."""
        self._expenses = []
        self._next_id = 1
        if self.data_file.exists():
            self.data_file.unlink()