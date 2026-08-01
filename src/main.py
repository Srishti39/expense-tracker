"""
Smart Expense Tracker API

Endpoints:
  POST   /expenses                 -> add a new expense
  GET    /expenses                 -> list all expenses (optional ?category= filter)
  GET    /expenses/total           -> overall total, and total broken down by category
  DELETE /expenses/{expense_id}    -> delete an expense by id

Run with: uvicorn src.main:app --reload
Docs auto-generated at: http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI, HTTPException, Query
from typing import List, Optional

from src.models import Expense, ExpenseCreate
from src.storage import ExpenseStore

app = FastAPI(
    title="Smart Expense Tracker API",
    description="A simple REST API to track personal expenses.",
    version="1.0.0",
)

store = ExpenseStore()


@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(expense: ExpenseCreate):
    """Add a new expense. The server assigns the id."""
    return store.add(expense)


@app.get("/expenses", response_model=List[Expense])
def list_expenses(category: Optional[str] = Query(None, description="Filter by category")):
    """
    List all expenses. If `category` query param is given,
    only expenses in that category are returned.
    e.g. GET /expenses?category=Food
    """
    if category:
        return store.get_by_category(category)
    return store.get_all()


@app.get("/expenses/total")
def get_total():
    """Overall total spend, plus a breakdown by category."""
    return {
        "overall_total": store.total(),
        "by_category": store.total_by_category(),
    }


@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    """Delete an expense by its id. Returns 404 if it doesn't exist."""
    deleted = store.delete(expense_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Expense with id {expense_id} not found")
    return None