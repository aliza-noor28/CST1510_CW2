"""
pages/5_Cybersecurity_Dashboard.py - Numbers and charts about the cybersecurity data

"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

# Page Configuration
require_login()
st.title("Cybersecurity Dashboard")
conn = connect_database()
try:
    df = get_all_records(conn, "cybersecurity")
finally:
    conn.close()

# Check Data
if df.empty:
    st.info("The cybersecurity dataset is empty. Run 'python load_data.py' in the terminal first")
    st.stop()

# Use meaningful cybersecurity categories
text_columns = [c for c in ["protocol", "label", "attack_type", "is_internal_traffic"] if c in df.columns]
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]
if not text_columns or not number_columns:
    st.warning("There are not enough suitable columns for analysis")
    st.stop()
category_index = (text_columns.index("protocol") if "protocol" in text_columns else 0)
value_index = (number_columns.index("bytes_sent") if "bytes_sent" in number_columns else 0)
category = st.sidebar.selectbox("Group by (text column)", text_columns, index = category_index)
value = st.sidebar.selectbox("Group by (number column)", number_columns, index = value_index)

# Filter
choices = sorted(df[category].dropna().unique(), key = str)
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default = choices)
df = df[df[category].isin(chosen)].dropna(subset = [value])
if df.empty:
    st.warning("No rows match these filters")
    st.stop()

# Headline Numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# Charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts(), color = "#8064A8")
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean(), color = "#8064A8")

# Every Row
st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop = True), color = "#8064A8")

# Category with the highest average network traffic
average_traffic = df.groupby(category)[value].mean()
highest_category = average_traffic.sort_values(ascending = False).index[0]
highest_average = average_traffic.max()
st.subheader(f"Category with the highest average {value}")
st.subheader(str(highest_category))
st.write(f"{highest_category} has the highest average "
         f"{value}: {highest_average:.2f}")

# Show the averages
st.bar_chart(average_traffic, color = "#8064A8")