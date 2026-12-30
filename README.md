# Expense API (v0.1)

A Group Expense & Debt-Settlement REST API built with FastAPI and Pydantic.
Currently running in-memory CRUD; PostgreSQL + SQLAlchemy persistence and debt simplification coming next.

## Run Locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for interactive Swagger docs.

## Endpoints

- `GET /` — Health check
- `GET /expenses` — List all expenses
- `GET /expenses/{expense_id}` — Get a single expense
- `POST /expenses` — Add an expense
- `PUT /expenses/{expense_id}` — Update an expense
- `DELETE /expenses/{expense_id}` — Delete an expense
