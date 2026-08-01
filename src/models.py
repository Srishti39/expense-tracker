"""
Pydantic models define the "shape" of our data.
FastAPI uses these to automatically validate incoming requests
and to generate the Swagger docs.
"""
from pydantic import BaseModel, Field
from datetime import date as date_type


class ExpenseCreate(BaseModel):
    """What the client sends us when adding a new expense (no id yet — we generate it)."""
    title: str = Field(..., min_length=1, description="Short name for the expense")
    amount: float = Field(..., gt=0, description="Amount spent, must be positive")
    category: str = Field(..., min_length=1, description="e.g. Food, Travel, Rent")
    date: date_type = Field(..., description="Date of the expense, format YYYY-MM-DD")


class Expense(ExpenseCreate):
    """A full expense record, including the id we generate on our side."""
    id: int


class CategoryTotal(BaseModel):
    """Used in the by-category totals response."""
    category: str
    total: float