import requests
import streamlit as st
import pandas as pd
import altair as alt

API_URL = "http://127.0.0.1:8000"

def analytics_by_month_tab():
    if st.button("Get Monthly Analytics"):
        response = requests.get(f"{API_URL}/analytics_by_month")

        if response.status_code == 200:
            #st.success("Successfully fetched analytics")
            response = response.json()
            #st.write(response)
            # [
            #     {
            #         "expense_month": "2024-08",
            #         "amount": 5340.0
            #     },
            #     {
            #         "expense_month": "2024-09",
            #         "amount": 4790.0
            #     },
            #     {
            #         "expense_month": "2025-10",
            #         "amount": 120.0
            #     }
            # ]
            df = pd.DataFrame(
                {
                    "Expense Month": [res["expense_month"] for res in response],
                    "Amount": [res["amount"] for res in response],
                }
            )

            # Convert to datetime so sorting is correct
            df['Expense Month'] = pd.to_datetime(df['Expense Month'], format='%Y-%m')

            df_sorted = df.sort_values("Expense Month", ascending=False)

            # Create a month label like  "Aug 25"
            df_sorted["Month Label"] = df_sorted["Expense Month"].dt.strftime("%b %y")

            st.title("Expense breakdown by month")
            # st.bar_chart(data=df_sorted.set_index('Expense Month')['Amount'], use_container_width=True)

            chart = (
                alt.Chart(df_sorted)
                .mark_bar()
                .encode(
                    x=alt.X("Month Label", sort=df_sorted["Expense Month"].tolist(), title="Month"),
                    y=alt.Y("Amount", title="Total Expenses"),
                    tooltip=["Month Label", "Amount"]
                )
                .properties(width="container", height=400)
            )

            st.altair_chart(chart, use_container_width=True)

            df_sorted["Amount"] = df_sorted["Amount"].map("{:.2f}".format)

            st.table(df_sorted[["Month Label", "Amount"]])

        else:
            st.error("Failed to fetch analytics")

