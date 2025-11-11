from contextlib import contextmanager
import mysql.connector
from logging_setup import setup_logger


logger = setup_logger("db_helper")

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="expense_manager",
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor

    if commit:
        connection.commit()

    cursor.close()
    connection.close()
    logger.info("Database connection closed")

def fetch_all_records():
    logger.info("fetch_all_record called")
    with get_db_cursor(commit=False) as cursor:
        query = "SELECT * FROM expenses ORDER BY id"
        cursor.execute(query)
        expenses = cursor.fetchall()
        return expenses

def insert_expense(expense_date, amount, category, notes):
    logger.info(f"insert_expenses_for_date called with {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "INSERT INTO expenses (expense_date, amount, category, notes) VALUES (%s, %s, %s, %s)",
            (expense_date, amount, category, notes)
        )

def fetch_expense_for_date(expense_date):
    logger.info(f"fetch_expenses_for_date called with {expense_date}")
    with get_db_cursor(commit=False) as cursor:
        cursor.execute("SELECT * FROM expenses where expense_date = %s ORDER BY id",(expense_date,))
        expenses = cursor.fetchall()
        return expenses

def delete_expense_for_date(expense_date):
    logger.info(f"delete_expenses_for_date called with {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute("Delete FROM expenses where expense_date = %s ORDER BY id",(expense_date,))
        print("Deleted expense for date", expense_date)

def fetch_expense_summary(start_date, end_date):
    logger.info(f"fetch_expenses_summary called between {start_date} and {end_date}")
    with get_db_cursor(commit=False) as cursor:
        cursor.execute(
            '''select category, sum(amount) as total from expenses
                    where expense_date between %s  and %s 
                          group by category''',(start_date,end_date),
        )
        expenses = cursor.fetchall()
        return expenses

def fetch_monthly_expense_summary():
    logger.info(f"fetch_expenses_summary monthwise")
    with get_db_cursor(commit=False) as cursor:
        cursor.execute(
            '''
            select date_format(expense_date, '%Y-%m') AS "expense_month", sum(amount) as amount 
            from expenses group by date_format(expense_date, '%Y-%m') 
            '''
        )
        expenses = cursor.fetchall()
        logger.info("expenses: %s", expenses)
        return expenses

if __name__ == "__main__":
    fetch_monthly_expense_summary()
    # insert_expense("2025-10-29", 300, "Food", "Panipuri")
    #fetch_all_records()
    # fetch_expense_for_date("2024-08-01")

    #delete_expense_for_date("2025-10-29")
    # summary = fetch_expense_summary("2024-08-01", "2024-08-04")
    # for expense in summary:
    #     print(expense)