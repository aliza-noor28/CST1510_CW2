"""
pages/8_Customer_Support_Dashboard.py - Numbers and charts about the customer support data

"""

import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title = "Customer Support Dashboard", layout = "wide")
require_login()
st.title("Customer Support Dashboard")
conn = connect_database()
df = get_all_records(conn, "customer_support")
conn.close()
if df.empty:
    st.info("The customer support table is empty. Run 'python load_data.py' in the terminal first.")
    st.stop()

# Prepare numeric columns
df["Customer Age"] = pd.to_numeric(df["Customer Age"], errors = "coerce")
df["Customer Satisfaction Rating"] = pd.to_numeric(df["Customer Satisfaction Rating"], errors = "coerce")


# Convert resposne and resolution times into hours
def convert_to_hours(series):
    numeric_values = pd.to_numeric(series, errors = "coerce")
    time_values = pd.to_timedelta(series, errors = "coerce").dt.total_seconds() / 3600
    return numeric_values.fillna(time_values)

df["First Response Time (Hours)"] = convert_to_hours(df["First Response Time"])
df["Time to Resolution (Hours)"] = convert_to_hours(df["Time to Resolution"])

# Choose what to look at
text_columns = ["Ticket Type", "Ticket Status", "Ticket Priority", "Ticket Channel", "Product Purchased", "Customer Gender"]
text_columns = [c for c in text_columns if c in df.columns]
number_columns = ["Customer Age", "Customer Satisfaction Rating", "First Response Time (Hours)", "Time to Resolution (Hours)"]
number_columns = [c for c in number_columns if c in df.columns and df[c].notna().any()]
if not text_columns or not number_columns:
    st.warning("There are not enough columns available for analysis")
    st.stop()

# Sidebar filters
category = st.sidebar.selectbox("Group by (category)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# Filter
choices = sorted(df[category].dropna().unique().tolist(), key = str)
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default = choices)
df = df[df[category].isin(chosen)].dropna(subset = [value])
if df.empty:
    st.warning("No rows match these filters")
    st.stop()

# Headline Numbers
c1, c2, c3 = st.columns(3)
c1.metric("Total Tickets", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", round(df[value].max(), 2))

# Charts
left, right = st.columns(2)
left.subheader(f"Tickets per {category}")
left.bar_chart(df[category].value_counts(), color = "#8064A8")
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean(), color = "#8064A8")

# Line chart
st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop = True), color = "#8064A8")

# Category with the highest average
average_value = df.groupby(category)[value].mean()
highest_category = average_value.sort_values(ascending = False).index[0]
highest_average = average_value.max()
st.subheader(f"Category with the highest average {value}")
st.subheader(str(highest_category))
st.write(f"{highest_category} has the highest average {value}: {highest_average:.2f}")

# Show the averages
st.bar_chart(average_value, color = "#8064A8")