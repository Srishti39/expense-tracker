# Smart Expense Tracker API

A simple REST API to manage personal expenses — add, view, filter by category,
calculate totals, and delete expenses. Built with FastAPI. Data is stored
in memory and mirrored to a local `expenses.json` file (no database).

## Features

- `POST /expenses` — add an expense (title, amount, category, date)
- `GET /expenses` — list all expenses
- `GET /expenses?category=Food` — filter expenses by category
- `GET /expenses/total` — overall total + total broken down by category
- `DELETE /expenses/{id}` — delete an expense by id
- Interactive API docs auto-generated at `/docs` (Swagger UI)

## Requirements

- Python 3.10+

## Install

```bash
python -m venv venv
venv\Scripts\activate        # on Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

## Run the server

```bash
uvicorn src.main:app --reload
```

The API will be running at `http://127.0.0.1:8000`.
Interactive docs (Swagger UI): `http://127.0.0.1:8000/docs`

## Run the tests

```bash
pytest tests/ -v
```

## Project structure

- expense-tracker/
  - README.md
  - AI_NOTES.md
  - requirements.txt
  - src/
    - init.py
    - main.py
    - models.py
    - storage.py
  - tests/
    - init.py
    - test_api.py

## Design notes

- Data is kept in memory and written to `expenses.json` after every
  change, so a server restart doesn't lose data.
- Category filtering is case-insensitive.