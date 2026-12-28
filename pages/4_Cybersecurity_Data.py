"""
4_Cybersecurity_Data.py

Cybersecurity dataset - View, search and filter records
"""

import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

# Page Title and Configuration
st.set_page_config(page_title = " Cybersecurity Data", layout = "wide")
require_login()

st.title("Cybersecurity Data")

# Load Data
conn = connect_database()
try:
    df = get_all_records(conn, "cybersecurity")
    columns = get_columns(conn, "cybersecurity")
except Exception:
    st.info("The cybersecurity table has no data yet. Run 'python load_data.py' in the terminal first.")
    st.stop()

# Search Records
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", columns)
search_text = right.text_input("Contains")
if search_text:
    df = df[df[search_column].astype(str).str.contains(search_text, case = False, na = False)]

# Filter Records
valid_bytes = df["bytes_sent"].dropna()
min_bytes = int(valid_bytes.min())
max_bytes = int(valid_bytes.max())
bytes_range = st.slider("Bytes Sent", min_bytes, max_bytes, (min_bytes, max_bytes))
df = df[df["bytes_sent"].between(*bytes_range)]

# Sort Records
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value = True)
df = df.sort_values(sort_column, ascending = not largest_first)

# Display Data
st.caption(f"Showing **{len(df)}** of {count_records(conn, "cybersecurity")} records")
st.dataframe(df, use_container_width = True, hide_index = True)

# Close the Connection
conn.close()