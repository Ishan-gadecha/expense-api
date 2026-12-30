from pydantic import BaseModel
from fastapi import FastAPI, HTTPException

app = FastAPI()

class Expense(BaseModel):
    payer: str
    amount: float
    description: str

expenses = [{"expense_id":1,"payer": "Ishan","amount" : 250,"description":"Dinner" },{"expense_id": 2,"payer": "Ranjit","amount" : 350,"description":"Shopping"}]
next_id = 3

@app.get("/")
def root():
    return {"message": "Server is alive"}

@app.get("/expenses")
def get_expenses():
    return expenses

@app.get("/expenses/{expense_id}")
def get_expense(expense_id :int):
    for item in expenses:
        if expense_id == item["expense_id"]:
            return item
    raise HTTPException(status_code=404, detail="Expense not found")
    
@app.post("/expenses")
def add_expense(expense: Expense):
    global next_id
    new_expense = {"expense_id": next_id, **expense.model_dump()}
    next_id += 1
    expenses.append(new_expense)
    return {"message": "Expense added", "expense": new_expense}

@app.delete("/expenses/{expense_id}")
def delete(expense_id :int):
    for item in expenses:
        if expense_id == item["expense_id"]:
            expenses.remove(item)
            return {"message": "Expense deleted", "deleted": item}
    raise HTTPException(status_code=404, detail="Expense not found")

@app.put("/expenses/{expense_id}")
def update_expense(expense_id: int, updated_expense: Expense):
    for item in expenses:
        if expense_id == item["expense_id"]:
            item.update(updated_expense.model_dump())
            return {"message": "Expense updated", "expense": item}
    raise HTTPException(status_code=404, detail="Expense not found")