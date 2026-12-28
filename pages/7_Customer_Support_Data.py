"""
pages/7_Customer_Support_Data.py - Look at the customer support data, search it and sort it.
Customer names and emails are masked for privacy.

"""

import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import get_all_records, get_columns, count_records, search_records
from app_model.session import require_login

st.set_page_config(page_title = "Customer Support Data", layout = "wide")
require_login()
st.title("Customer Support Data")
conn = connect_database()
try:
    df = get_all_records(conn, "customer_support")
    columns = get_columns(conn, "customer_support")
except Exception:
    st.info("The customer support table has no data yet. Run 'python load_data.py in the terminal first.")
    conn.close()
    st.stop()

# Create consistent anonymous customer names
customer_names = (df["Customer Name"].dropna().unique().tolist())
name_mapping = {name: f"Customer {i + 1}" 
                for i, name in enumerate(customer_names)}

# Function to mask email addresses
def mask_email(email):
    if pd.isna(email):
        return email
    email = str(email)
    if "@" in email:
        domain = email.split("@")[-1]
        first_letter = email[0]
        return f"{first_letter}***@{domain}"
    return "***"

# Search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", columns)
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text, "customer_support")

# Check search results
if df.empty:
    st.warning("No records found. Please try another search.")
    conn.close()
    st.stop()

# Filter by Ticket Status
statuses = ["All"] + sorted(df["Ticket Status"].dropna().unique().tolist())
chosen_status = st.selectbox("Filter by Ticket Status", statuses)
if chosen_status != "All":
    df = df[df["Ticket Status"] == chosen_status]

# Check filter results
if df.empty:
    st.warning("No records available for this filter")
    conn.close()
    st.stop()

# Create a separate display copy
# The original database remains unchanged
display_df = df.copy()

# Mask customer names
display_df["Customer Name"] = display_df["Customer Name"].map(name_mapping)

# Mask customer emails
display_df["Customer Email"] = display_df["Customer Email"].apply(mask_email)

# Sort
sort_column = st.selectbox("Sort by", display_df.columns)
largest_first = st.checkbox("Largest first", value = True)
display_df = display_df.sort_values(sort_column, ascending = not largest_first, na_position = "last")


# Display Records
st.caption(f"Showing {len(display_df)} of {count_records(conn, 'customer_support')} rows")
st.dataframe(display_df, hide_index = True)
conn.close()