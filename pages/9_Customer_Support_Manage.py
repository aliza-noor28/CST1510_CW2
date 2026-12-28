"""
pages/9_Customer_Support_Manage.py - Add, edit and delete rows from customer support data

"""

import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import get_all_records, get_columns, add_record, update_record, delete_record
from app_model.session import require_login

st.set_page_config(page_title = "Customer Support Manage", layout = "wide")
require_login()
st.title("Manage Customer Support Records")
conn = connect_database()
df = get_all_records(conn, "customer_support")
if df.empty:
    st.info("The customer support table is empty. Run 'python load_data.py' in the terminal first.")
    conn.close()
    st.stop()
columns = get_columns(conn, "customer_support")
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

# Function to convert numerical input
def convert_value(column, value):
    if value.strip() == "":
        return None
    number = float(value)
    if pd.api.types.is_integer_dtype(df[column].dtype):
        if not number.is_integer():
            raise ValueError(f"{column} must be a whole number")
        return int(number)
    return number

# Create tabs
add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

# Add a row
with add_tab:
    with st.form("customer_support_add_form"):
        values = {}
        for column in columns:
            if is_number[column]:
                entered_value = st.text_input(column, placeholder = "Leave blank if not available")
                values[column] = entered_value
            else:
                values[column] = st.text_input(column)
        if st.form_submit_button("Add row"):
            try:
                for column in columns:
                    if is_number[column]:
                        values[column] = convert_value(column, values[column])

                add_record(conn, values, "customer_support")
                st.success("Customer support record added successfully")
            except Exception as e:
                st.error(f"Unable to add record: {e}")

# Edit a value
with edit_tab:
    row_id = st.number_input("row_id (shown on the Data page)", min_value = 1, step = 1, key = "edit_id")
    column = st.selectbox("Column to change", columns, key = "edit_col")
    if is_number[column]:
        new_value = st.text_input("New value (leave blank to set it as missing)", key = "edit_number")
    else:
        new_value = st.text_input("New value", key = "edit_text")
    if st.button("Save change"):
        try:
            if is_number[column]:
                new_value = convert_value = (column, new_value)
            if update_record(conn, int(row_id), column, new_value, "customer_support"):
                st.success("Customer support record updated successfully")
            else:
                st.error("No row has that id")
        except Exception as e:
            st.error(f"Unable to update record: {e}")

# Delete a row
with delete_tab:
    delete_id = st.number_input("row_id of the row to delete", min_value = 1, step = 1, key = "delete_id")
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled = not sure):
        if delete_record(conn, int(delete_id), "customer_support"):
            st.success("Customer support row deleted successfully")
        else:
            st.error("No row has that id")

# Close the connection
conn.close()