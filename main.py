from pydantic import BaseModel, Field
from fastapi import FastAPI, HTTPException

app = FastAPI()

class ExpenseCreate(BaseModel):
    payer: str = Field(min_length=1, max_length=50)
    amount: float = Field(gt=0)
    description: str = Field(min_length=1, max_length=100)

class ExpenseResponse(ExpenseCreate):
    expense_id:int

expenses = [{"expense_id":1,"payer": "Ishan","amount" : 250,"description":"Dinner" },{"expense_id": 2,"payer": "Ranjit","amount" : 350,"description":"Shopping"}]
next_id = 3

@app.get("/")
def root():
    return {"message": "Server is alive"}

@app.get("/expenses", response_model=list[ExpenseResponse])
def get_expenses():
    return expenses

@app.get("/expenses/{expense_id}",response_model=ExpenseResponse)
def get_expense(expense_id :int):
    for item in expenses:
        if expense_id == item["expense_id"]:
            return item
    raise HTTPException(status_code=404, detail="Expense not found")
    
@app.post("/expenses", status_code=201, response_model=ExpenseResponse)
def add_expense(expense: ExpenseCreate):
    global next_id
    new_expense = {"expense_id": next_id, **expense.model_dump()}
    next_id += 1
    expenses.append(new_expense)
    return new_expense

@app.delete("/expenses/{expense_id}")
def delete(expense_id :int):
    for item in expenses:
        if expense_id == item["expense_id"]:
            expenses.remove(item)
            return {"message": "Expense deleted", "deleted": item}
    raise HTTPException(status_code=404, detail="Expense not found")

@app.put("/expenses/{expense_id}",response_model=ExpenseResponse)
def update_expense(expense_id: int, updated_expense: ExpenseCreate):
    for item in expenses:
        if expense_id == item["expense_id"]:
            item.update(updated_expense.model_dump())
            return item
    raise HTTPException(status_code=404, detail="Expense not found")