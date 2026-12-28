"""
pages/0_Home.py - The Home page
"""

import streamlit as st

from app_model.db import connect_database
from app_model.records import count_records
from app_model.session import require_login

require_login()

# Main Heading
st.title("Welcome to Data Insights")
st.write("Explore, analyze and manage your datasets using the sections below")
st.divider()

# Dataset Cards
st.subheader("Explore Your Datasets")
covid_col, cyber_col, support_col = st.columns(3)

with covid_col:
    with st.container(border = True):
        st.subheader("🦠 COVID-19")
        st.write("Explore COVID-19 data, statistics and trends")
        st.caption("Use the COVID-19 section in the sidebar")

with cyber_col:
    with st.container(border = True):
        st.subheader("🛡️ Cybersecurity")
        st.write("Explore network traffic, security labels and attack types")
        st.caption("Use the Cybersecurity section in the sidebar")

with support_col:
    with st.container(border = True):
        st.subheader("🎧 Customer Support")
        st.write("Explore customer tickets, priorities and satisfaction")
        st.caption("Use the Customer Support section in the sidebar")

# Dataset Overview
st.divider()
st.subheader("Dataset Overview")
st.write("A summary of the records currently stored in your database")
conn = connect_database()

try:
    covid_count = count_records(conn, "covid")
    cyber_count = count_records(conn, "cybersecurity")
    support_count = count_records(conn, "customer_support")
    total_records = covid_count + cyber_count + support_count

    # Total records
    st.metric("Total Records Across All Datasets", total_records)

    # Individual Dataset Counts
    c1, c2, c3 = st.columns(3)
    c1.metric("COVID-19 Records", covid_count)
    c2.metric("Cybersecurity Records", cyber_count)
    c3.metric("Customer Support Records", support_count)

except Exception:
    st.warning("The dataset overview could not be loaded."
               "Please check that all three datasets have been loaded using 'python load_data.py'")
        
finally:
    conn.close()  

st.divider()
st.caption("CST1510 Data App | Data Insights Dashboard")