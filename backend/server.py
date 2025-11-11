from fastapi import FastAPI, HTTPException
from datetime import date
import db_helper
from pydantic import BaseModel
from typing import List

app=FastAPI()

class Expense(BaseModel):
    amount: float
    category: str
    notes: str

class DataRange(BaseModel):
    start_date: date
    end_date: date

class MonthlyExpense(BaseModel):
    expense_month: str
    amount: float

@app.get("/expenses/{expense_date}", response_model=List[Expense])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expense_for_date(expense_date)
    if expenses is None:
        raise HTTPException(status_code=500, detail="Failed to get expenses")
    return expenses

@app.post("/expenses/{expense_date}")
def add_or_update_expenses(expense_date: date, expenses:List[Expense]):
    db_helper.delete_expense_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expense(expense_date,expense.amount,expense.category,expense.notes)
    return "Expenses updated successfully"

@app.post("/analytics_by_category/")
def get_analytics_by_category(daterange: DataRange):
    data = db_helper.fetch_expense_summary(daterange.start_date,daterange.end_date)
    if data is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve expense summary")

# data output from db_helper looks like this in postman
    # [
    #     {
    #         "category": "Entertainment",
    #         "Total": 150.0
    #     },
    #     {
    #         "category": "Shopping",
    #         "Total": 571.0
    #     }
    # ]

 # want to generate output like below :
    # [
    #     "Rent":{
    #     {
    #         "total": "11234",
    #         "percentage": 20%
    #     },
    #    "Shopping"
    #     {
    #         "total": "12345",
    #         "percentage": 57%
    #     }
    # ]
    total = sum([row['total'] for row in data])
    breakdown = {}
    for row in data:
        percentage = (row['total']/total)*100
        breakdown[row['category']] = {
            "total" : row['total'],
            "percentage" : percentage
        }

    return breakdown

@app.get("/analytics_by_month/", response_model=List[MonthlyExpense])
def get_analytics_by_month():
    expenses = db_helper.fetch_monthly_expense_summary()
    if expenses is None:
        raise HTTPException(status_code=500, detail="Failed to get expenses")
    # output sample
    # expenses: [{'expense_month': '2024-08', 'amount': 5340.0},
    # {'expense_month': '2024-09', 'amount': 4790.0},
    # {'expense_month': '2025-10', 'amount': 120.0}]
    return expenses