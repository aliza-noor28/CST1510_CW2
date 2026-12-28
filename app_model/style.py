"""
app_model/style.py - Uses CSS to create a color theme

"""

import streamlit as st

def apply_styles():

    st.markdown("""
    <style>

    /* Entire application background */
    [data-testid="stAppViewContainer"],
    [data-testid="stMain"],
    .stApp {
        background-color: #211B2E !important;
        color: #FFFFFF !important;
    }
    
    /* Main headings */
    h1, h2, h3 {
        color:  #FFFFFF !important;
    }

    /* Main text */
        .stApp p,
        .stApp label,
        .stApp span {
            color: #FFFFFF;
        }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #302442 !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF;
    }

    [data-testid="stSidebar"] a {
        color: #FFFFFF !important;
    }

    /* Buttons */
    .stButton > button,
    .stFormSubmitButton > button {
        background-color: #8064A8;
        color: #FFFFFF;
        border: none;
        border-radius: 8px;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {
        background-color: #6B508F;
        color: #FFFFFF;
        border: none;
    }

    /* Containers */
    [data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #382C4B !important;
        border-radius: 10px;
        border: 1px solid #514263;
    }

    /* Metrics */
    [data-testid="stMetric"] {
        background-color: #382C4B !important;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #514263;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"] {
        color: #FFFFFF !important;
    }

    /* Input fields */
    .stTextInput input,
    .stNumberInput input,
    .stTextArea textarea {
        background-color: #382C4B;
        color: #FFFFFF;
        border-radius: 7px;
        border: 1px solid #514263;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab"] {
        color: #FFFFFF;
    }

    .stTabs [aria-selected="true"] {
        color: #C4A8E8;
    }

    /* Dividers */
    hr {
        border-color: #514263;
    }

    /* Dataframes */
    [data-testid="stDataFrame"] {
        border: 1px solid #514263;
        border-radius: 8px;
        background-color: #382C4B;
    }

    [data-testid="stDataFrame"] iframe {
        background-color: #382C4B;
    }

    </style>
    """, unsafe_allow_html = True)