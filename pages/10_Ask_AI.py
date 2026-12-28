"""
pages/10_Ask_AI.py - Week 12: chat with an AI about your data.

"""

import os

import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()


def find_api_key():
    """Look in an environment variable first, then in .streamlit/secrets.toml."""
    key = os.environ.get("AI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:          # no secrets file, or no such key
        return None


st.title("Ask AI about your data")
st.caption(f"Provider: {AI_PROVIDER}")

api_key = find_api_key()
if not api_key:
    st.info(
        "This page needs an API key.\n\n"
        "1. Get a free key at console.groq.com (or use an OpenAI key).\n"
        "2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.\n"
        "3. Paste your key in it, then restart the app."
    )
    st.stop()

# Choose which dataset the AI should use
dataset_options = {"COVID-19": "covid", "Cybersecurity": "cybersecurity", "Customer Support": "customer_support"}
selected_label = st.selectbox("Which dataset would you like to ask about?", list(dataset_options.keys()))
dataset = dataset_options[selected_label]

# Reset chat when the selected dataset changes
if "selected_dataset" not in st.session_state:
    st.session_state["selected_dataset"] = dataset

if "chat" not in st.session_state:
    st.session_state["chat"] = []

if st.session_state["selected_dataset"] != dataset:
    st.session_state["chat"] = []
    st.session_state["seleted_dataset"] = dataset

# Load the selected dataset
conn = connect_database()
df = get_all_records(conn, dataset)
conn.close()
if df.empty:
    st.info("The selected dataset is empty. Run `python load_data.py` first.")
    st.stop()

# Remove personal information before sending Customer Suport data to AI
ai_df = df.copy()
if dataset == "customer_support":
    ai_df = ai_df.drop(columns = ["Customer Name", "Customer Email"], errors = "ignore")

# Display previous chat messages
for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Ask a question
question = st.chat_input(f"Ask a question about the {selected_label} dataset")
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.spinner("Thinking..."):
        answer = ask_ai(question, ai_df, api_key, st.session_state["chat"], dataset_name = selected_label)
    with st.chat_message("assistant"):
        st.write(answer)
    st.session_state["chat"] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]

# Clear chat
if st.session_state["chat"] and st.button("Clear chat"):
    st.session_state["chat"] = []
    st.rerun()