import datetime
import requests
import streamlit as st
import pandas as pd

API_URL = "http://127.0.0.1:8000"

def analytics_by_category_tab():
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start date", datetime.date(2024, 8, 1))

    with col2:
        end_date = st.date_input("End date", datetime.date(2024, 8, 4))
    #st.write(selected_date)

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }
        response = requests.post(f"{API_URL}/analytics_by_category", json=payload)
        if response.status_code == 200:
            #st.success("Successfully fetched analytics")
            response = response.json()
            #st.write(response)
            # Sample response to convert to dataframe
            # {
            #     "Entertainment": {
            #         "total": 4408
            #         "percentage": "3.4029038112522683 %"
            #     }
            # }
            df = pd.DataFrame(
                {
                    "Category": list(response.keys()),
                    "Total": [response[category]['total'] for category in response],
                    "Percentage": [response[category]['percentage'] for category in response]
                }
            )

            df_sorted = df.sort_values(by="Percentage", ascending=False)

            st.title("Expense breakdown by category")
            st.bar_chart(data=df_sorted.set_index('Category')['Percentage'], use_container_width=True)

            df_sorted["Total"] = df_sorted["Total"].map("{:.2f}".format)
            df_sorted["Percentage"] = df_sorted["Percentage"].map("{:.2f}".format)

            st.table(df_sorted)

        else:
            st.error("Failed to fetch analytics")

