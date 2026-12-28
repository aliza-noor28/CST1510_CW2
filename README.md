<div align="center">

# CST1510 Data Insights App

This is an interactive Streamlit web application for exploring, visualizing and managing three datasets: COVID-19 statistics, cybersecurity network traffic and customer support tickets. It is designed for students, researchers and data analysts who want to explore data, view interactive dashboards, manage records in a SQLite database and ask questions about datasets using an AI assistant.

**Data:** The application uses three datasets:

1. COVID-19 country statistics fetched via `fetch_data.py` from https://disease.sh/v3/covid-19/countries
2. Cybersecurity network traffic data downloaded from https://kaggle.com/datasets
3. Customer support ticket data downloaded from https://kaggle.com/datasets

These datasets are stored in the DATA folder as raw.csv, cybersecurity.csv and customer_support.csv respectively.

<img src="image.png" alt="Dashboard screenshot" width="800">

</div>

---

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
- **AI chat page** – ask questions about the data using Groq
- **External data** – fetched and loaded automatically from API and Kaggle

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | Groq API |

## Run it

```
git clone https://github.com/your-username/your-repo.git
cd your-repo
python -m venv .venv
source .venv/bin/activate 
python -m pip install -r requirements.txt
python fetch_data.py        # get the COVID-19 data from the API
python load_data.py         # put all three datasets in the database
streamlit run main.py       # start the app
```

To use the Ask AI page, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and put your key in it (never upload that file).

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and sort the data.
3. Open the **Dashboard** page to view the metrics and charts.
4. Open the **Manage** page to add, edit or delete records.
5. Open the **Ask AI** page to ask questions about the data.

<img src="image-2.png" alt="Login page" width="400"> <img src="image-1.png" alt="Ask AI page" width="400">

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## What is in it

| File | Job |
|---|---|
| `fetch_data.py` | fetches COVID-19 data from the API and stores it into DATA/raw.csv |
| `load_data.py` | loads all three CSV datasets into the SQLite database |
| `main.py`, `pages/` | the Streamlit application, including login, registration, navigation, data pages, dashboards, record management and Ask AI |
| `app_model/` | the code: database, users, data, login state, AI, styling |
| `app_model/style.py` | Contains the shared CSS styling and colour theme |

## Project Structure

CST1510_CW2/
├── .streamlit/
│   ├── config.toml
|   |__ secrets.toml
│   └── secrets.toml.example
├── app_model/
│   ├── ai.py                    
│   ├── db.py                  
│   ├── records.py              
│   ├── schema.py             
│   ├── session.py               
│   ├── style.py                
│   └── users.py                 
├── DATA/
│   ├── app.db                  
│   ├── raw.csv                  
│   ├── cybersecurity.csv       
│   └── customer_support.csv     
├── pages/
│   ├── 0_Home.py              
│   ├── 1_COVID_Data.py ... 3_COVID_Manage.py
│   ├── 4_Cybersecurity_Data.py ... 6_Cybersecurity_Manage.py
│   ├── 7_Customer_Support_Data.py ... 9_Customer_Support_Manage.py
│   └── 10_Ask_AI.py             
├── tests/
│   └── test_project.py       
├── fetch_data.py             
├── load_data.py                 
├── main.py 
|__ .gitignore                     
├── requirements.txt             
└── README.md

## Deployment

To deploy on **Streamlit Community Cloud**:

1. Push the repository to GitHub.
2. Create a new app at [share.streamlit.io](https://share.streamlit.io) and select `main.py`.
3. Paste the contents of `secrets.toml` under *Settings → Secrets*.

## Author

**Aliza Noor** · M01151557 · [GitHub](https://github.com/aliza-noor28/CST1510_CW2)
Built for **CST1510**, Middlesex University.