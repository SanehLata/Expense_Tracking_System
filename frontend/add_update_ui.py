import datetime
import requests

import streamlit as st

API_URL = "http://127.0.0.1:8000"

def add_update_tab():
    selected_date = st.date_input("Enter expense date", datetime.date(2024, 8, 1), label_visibility="collapsed")
    # st.write(selected_date)
    response = requests.get(f"{API_URL}/expenses/{selected_date.isoformat()}")
    if response.status_code == 200:
        existing_expenses = response.json()
        # st.write(existing_expenses)
    else:
        st.error("Failed to fetch expenses for date")
        existing_expenses = []

    categories = ["Food", "Shopping", "Rent", "Entertainment", "Other"]

    with st.form(key=f"expense_form_{selected_date.isoformat()}"):
        col1, col2, col3 = st.columns(3)
        with col1:
            # st.subheader("Amount")
            st.text("Amount")
        with col2:
            # st.subheader("Categories")
            st.text("Categories")
        with col3:
            st.text("Notes")
            # st.subheader("Notes")

        expenses = []
        for i in range(5):
            if i < len(existing_expenses):
                amount = existing_expenses[i]['amount']
                category = existing_expenses[i]['category']
                notes = existing_expenses[i]['notes']
            else:
                amount = 0.0
                category = "Shopping"
                notes = ""

            col1, col2, col3 = st.columns(3)
            with col1:
                amount_input = st.number_input(label="Amount", min_value=0.0, step=1.0, value=amount,
                                               key=f"amount_{selected_date}_{i}", label_visibility="collapsed")
            with col2:
                category_input = st.selectbox(label='Category', options=categories, index=categories.index(category),
                                              key=f"category_{selected_date}_{i}", label_visibility="collapsed")
            with col3:
                notes_input = st.text_input(label='Notes', value=notes, key=f"notes_{selected_date}_{i}",
                                            label_visibility="collapsed")

            expenses.append({
                "amount": amount_input,
                "category": category_input,
                "notes": notes_input
            })

        submit_button = st.form_submit_button("Submit")
        if submit_button:
            filtered_expenses = [expense for expense in expenses if expense['amount'] > 0.0]
            response = requests.post(f"{API_URL}/expenses/{selected_date.isoformat()}", json=filtered_expenses)
            if response.status_code == 200:
                st.success("Expense updated successfully")
            else:
                st.error("Failed to update expenses")


