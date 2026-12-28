"""
main.py - Week 11: Register and log in here.

Run it:  streamlit run main.py
"""

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user
from app_model.style import apply_styles


# Page Configuration
st.set_page_config(page_title="CST1510 Data App", page_icon = "📊", layout="wide")

# Custom Styling
apply_styles()

init_session()

# Define Pages
home = st.Page("pages/0_Home.py", title = "Home", icon = "🏠", default = True)
covid_data = st.Page("pages/1_COVID_Data.py", title = "Data", icon = "📄")
covid_dashboard = st.Page("pages/2_COVID_Dashboard.py", title = "Dashboard", icon = "📊")
covid_manage = st.Page("pages/3_COVID_Manage.py", title = "Manage", icon = "⚙️")
cyber_data = st.Page("pages/4_Cybersecurity_Data.py", title= "Data", icon = "📄")
cyber_dashboard = st.Page("pages/5_Cybersecurity_Dashboard.py", title = "Dashboard", icon = "📊")
cyber_manage = st.Page("pages/6_Cybersecurity_Manage.py", title = "Manage", icon = "⚙️")
support_data = st.Page("pages/7_Customer_Support_Data.py", title = "Data", icon = "📄")
support_dashboard = st.Page("pages/8_Customer_Support_Dashboard.py", title = "Dashboard", icon = "📊")
support_manage = st.Page("pages/9_Customer_Support_Manage.py", title = "Manage", icon = "⚙️")
ask_ai = st.Page("pages/10_Ask_AI.py", title = "Ask AI", icon = "🤖")

# Hide Streamlit Automatic Navigation
pg = st.navigation([home, 
                    covid_data, covid_dashboard, covid_manage, 
                    cyber_data, cyber_dashboard, cyber_manage, 
                    support_data, support_dashboard, support_manage, 
                    ask_ai], 
                   position = "hidden")

# Database and Authentication
conn = connect_database()
create_user_table(conn)

if not st.session_state["logged_in"]:
    st.title("Data Insights App")
    st.write("Welcome! Please log in or create an account.")

    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:

        with st.form("login_form"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")

        if submitted:

            ok, message = login_user(conn, username, password)

            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])          # the username and role stored in the database
                st.rerun()

            else:
                st.error(message)

    with register_tab:

        with st.form("register_form"):
            new_name = st.text_input("Choose a username")
            new_password = st.text_input("Choose a password (8+ characters)", type="password")
            confirm = st.text_input("Confirm password", type="password")
            registered = st.form_submit_button("Register")

        if registered:

            if new_password != confirm:
                st.error("The two passwords do not match.")

            else:

                ok, message = register_user(conn, new_name, new_password)

                if ok:
                    st.success(message)

                else:
                    st.error(message)

else:

    # Custom Sidebar Navigation
    with st.sidebar:

        st.title("📊 Data Insights")
        st.caption(f"Logged in as **{st.session_state['username']}**")

        st.divider()

        st.page_link(home, label = "Home", icon = "🏠")

        # COVID-19 section
        with st.expander("🦠 COVID-19", expanded = True):
            st.page_link(covid_data, label = "Data", icon = "📄")
            st.page_link(covid_dashboard, label = "Dashboard", icon = "📊")
            st.page_link(covid_manage, label = "Manage", icon = "⚙️")

        # Cybersecurity section
        with st.expander("🛡️ Cybersecurity"):
            st.page_link(cyber_data, label = "Data", icon = "📄")
            st.page_link(cyber_dashboard, label = "Dashboard", icon = "📊")
            st.page_link(cyber_manage, label = "Manage", icon = "⚙️")

        # Customer Support section
        with st.expander("🎧 Customer Support"):
            st.page_link(support_data, label = "Data", icon = "📄")
            st.page_link(support_dashboard, label = "Dashboard", icon = "📊")
            st.page_link(support_manage, label = "Manage", icon = "⚙️")

        st.page_link(ask_ai, label = "Ask AI", icon = "🤖")

        st.divider()

        if st.button("Log out", use_container_width = True):
            log_out()
            st.rerun()
    pg.run()

conn.close()