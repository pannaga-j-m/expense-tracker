from fastapi import FastAPI
from .models import Expense
from .storage import load_expenses, save_expenses

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Welcome to Smart Expense Tracker"}

# Add Expense
@app.post("/expenses")
def add_expense(expense: Expense):
    expenses = load_expenses()

    expense_dict = expense.model_dump()
    expense_dict["id"] = len(expenses) + 1

    expenses.append(expense_dict)
    save_expenses(expenses)

    return expense_dict

# View All Expenses
@app.get("/expenses")
def get_expenses():
    return load_expenses()

# Filter by Category
@app.get("/expenses/category/{category}")
def get_category(category: str):
    expenses = load_expenses()
    return [e for e in expenses if e["category"].lower() == category.lower()]

# Total Expenses
@app.get("/expenses/total")
def total_expenses():
    expenses = load_expenses()
    total = sum(e["amount"] for e in expenses)
    return {"total": total}

# Total by Category
@app.get("/expenses/total/{category}")
def total_by_category(category: str):
    expenses = load_expenses()
    total = sum(e["amount"] for e in expenses if e["category"].lower() == category.lower())
    return {"category": category, "total": total}

# Delete Expense
@app.delete("/expenses/{id}")
def delete_expense(id: int):
    expenses = load_expenses()
    new_expenses = [e for e in expenses if e["id"] != id]
    save_expenses(new_expenses)
    return {"message": "Expense deleted"}