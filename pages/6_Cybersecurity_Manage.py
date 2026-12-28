"""
pages/6_Cybersecurity_Manage.py - Add, edit and delete rows from the cybersecurity data

"""

import streamlit as st
import pandas as pd

from app_model.db import connect_database
from app_model.records import get_all_records, get_columns, add_record, update_record, delete_record
from app_model.session import require_login

# Page Configuration
require_login()
st.title("Manage Cybersecurity Data")
conn = connect_database()
try:
    df = get_all_records(conn, "cybersecurity")
    if df.empty:
        st.info("The cybersecurity database is empty. Run 'python load_data.py' in the terminal first.")
        st.stop()
    columns = get_columns(conn, "cybersecurity")
    is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

    # Tabs
    add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

    # Add Record
    with add_tab:
        with st.form("cyber_add_form"):
            values = {}
            for column in columns:
                if column == "is_internal_traffic":
                    values[column] = st.selectbox(column, 
                                                  options = [True, False], 
                                                  format_func = lambda x: str(x).upper())
                elif is_number[column]:
                    values[column] = st.number_input(column, value = 0.0)
                else:
                    values[column] = st.text_input(column)
            if st.form_submit_button("Add row"):
                add_record(conn, values, "cybersecurity")
                st.success("Cybersecurity record added")

    # Edit Record
    with edit_tab:
        row_id = st.number_input("row_id (Shown on the Data page)", min_value = 1, step = 1, key = "cyber_edit_id")
        column = st.selectbox("Column to change", columns, key = "cyber_edit_col")
        if column == "is_internal_traffic":
            new_value = st.selectbox(column, 
                                     options = [True, False], 
                                     format_func = lambda x: str(x).upper(), 
                                     key = "cyber_edit_boolean")
        elif is_number[column]:
            new_value = st.number_input("New value", value = 0.0, key = "cyber_edit_number")
        else:
            new_value = st.text_input("New value", key = "cyber_edit_text")
        if st.button("Save change"):
            if update_record(conn, int(row_id), column, new_value, "cybersecurity"):
                st.success("Cybersecurity record updated")
            else:
                st.error("No row has that ID")

    # Delete Record
    with delete_tab:
        delete_id = st.number_input("row_id of the row to delete", min_value = 1, step = 1, key = "cyber_delete_id")
        sure = st.checkbox("Yes, delete it for good", key = "cyber_delete_confirm")
        if st.button("Delete row", disabled = not sure):
            if delete_record(conn, int(delete_id), "cybersecurity"):
                st.success("Cybersecurity record deleted")
            else:
                st.error("No row has that ID")
finally:
    conn.close()