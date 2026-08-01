"""
Tests for the Expense Tracker API.

We reset the store before each test (via the `reset_store` fixture)
so tests don't leak state into each other.
"""
import pytest
from fastapi.testclient import TestClient

from src.main import app, store


@pytest.fixture(autouse=True)
def reset_store():
    """Runs before every test: clears in-memory + on-disk data."""
    store.clear()
    yield
    store.clear()


client = TestClient(app)


def test_add_expense():
    response = client.post("/expenses", json={
        "title": "Groceries",
        "amount": 45.50,
        "category": "Food",
        "date": "2026-08-01",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Groceries"
    assert data["amount"] == 45.50
    assert data["id"] == 1


def test_add_expense_rejects_negative_amount():
    response = client.post("/expenses", json={
        "title": "Bad expense",
        "amount": -10,
        "category": "Food",
        "date": "2026-08-01",
    })
    assert response.status_code == 422  # validation error


def test_list_all_expenses():
    client.post("/expenses", json={"title": "Lunch", "amount": 12, "category": "Food", "date": "2026-08-01"})
    client.post("/expenses", json={"title": "Bus ticket", "amount": 5, "category": "Travel", "date": "2026-08-01"})

    response = client.get("/expenses")
    assert response.status_code == 200
    assert len(response.json()) == 2


def test_filter_expenses_by_category():
    client.post("/expenses", json={"title": "Lunch", "amount": 12, "category": "Food", "date": "2026-08-01"})
    client.post("/expenses", json={"title": "Bus ticket", "amount": 5, "category": "Travel", "date": "2026-08-01"})
    client.post("/expenses", json={"title": "Dinner", "amount": 20, "category": "Food", "date": "2026-08-02"})

    response = client.get("/expenses?category=Food")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert all(e["category"] == "Food" for e in data)


def test_filter_by_category_is_case_insensitive():
    client.post("/expenses", json={"title": "Lunch", "amount": 12, "category": "Food", "date": "2026-08-01"})
    response = client.get("/expenses?category=food")
    assert len(response.json()) == 1


def test_total_expenses():
    client.post("/expenses", json={"title": "Lunch", "amount": 12.50, "category": "Food", "date": "2026-08-01"})
    client.post("/expenses", json={"title": "Bus ticket", "amount": 5.25, "category": "Travel", "date": "2026-08-01"})

    response = client.get("/expenses/total")
    assert response.status_code == 200
    data = response.json()
    assert data["overall_total"] == 17.75
    assert data["by_category"]["Food"] == 12.50
    assert data["by_category"]["Travel"] == 5.25


def test_total_with_no_expenses_is_zero():
    response = client.get("/expenses/total")
    assert response.json()["overall_total"] == 0


def test_delete_expense():
    add_response = client.post("/expenses", json={"title": "Lunch", "amount": 12, "category": "Food", "date": "2026-08-01"})
    expense_id = add_response.json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 204

    list_response = client.get("/expenses")
    assert len(list_response.json()) == 0


def test_delete_nonexistent_expense_returns_404():
    response = client.delete("/expenses/999")
    assert response.status_code == 404