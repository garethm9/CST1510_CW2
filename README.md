<div align="center">

# Project Name

<Git manager>

<This app fetches and keeps data on repositories and manages it by providing a dashoboard and allowing filtering with an ai assistant.
This app is meant for any organisation or anyone that uses github with multiple data that is atleast 50 records.>

[![Python](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/built%20with-Streamlit-ff4b4b.svg)](https://streamlit.io/)

[Demo Video](https://link-to-video) · [Report a Bug](https://github.com/your-username/your-repo/issues)

<img src="C:\Users\HP\OneDrive\Pictures\Screenshots\Screenshot 2026-12-16 194836.png" alt="Dashboard screenshot" width="800">

</div>

---

## About

Two or three sentences: the problem the app solves, who it is for, and the data set it uses (with its source).
<This app solves the problem of having messed up and bad data as it is cleaned when it is fetched and it is for organisations
  with multiple data on their git hub repositories.
 The data sets it uses are user information for username, passwords from self created sources. There is also python information from the source of online databases.>

## Features

- **Secure login** – registration and sign-in with bcrypt-hashed passwords
- **SQLite database** – full CRUD using parameterised queries
- **Data page** – filters, metrics and charts built with Streamlit
  **Profile page** - allows user to set personal display picture
- **AI chat page** – ask questions about the data using *(name the AI service)*
- **External data** – fetched and loaded automatically from *(API / CSV / web)*

## Tech Stack

| Area | Tools |
|---|---|
| Language | Python 3.11 |
| Web app | Streamlit |
| Database | SQLite |
| Security | bcrypt, Streamlit secrets |
| Data | pandas, requests |
| AI | *(e.g. OpenAI / Gemini API)* |

## Getting Started

**Prerequisites:** Python 3.11+ and Git.

```bash
git clone https://github.com/garethm9/CST1510_CW2.git
cd your-repo
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python fetch_data.py               # download the data
python load_data.py                # load it into the database
streamlit run main.py
```

### Configuration

API keys are stored in `.streamlit/secrets.toml`. **Never commit this file.**

```toml
API_KEY = "your-key-here"
```

## Usage

1. **Register** a new account and **log in**.
2. Open the **Data** page to explore, filter and chart the data.
3. Add, edit or delete records.
4. Add profile picture
5. Open the **Chat AI** page to ask questions about the data.

<img src="C:\Users\HP\OneDrive\Pictures\Screenshots\Screenshot 2026-12-16 195426.png" alt="Login page" width="400"> <img src="C:\Users\HP\OneDrive\Pictures\Screenshots\Screenshot 2026-12-16 195329.png" alt="Chat AI page" width="400">

## Project Structure

```text
CST1510_CW2/
├── main.py              # Streamlit entry point (login / home)
├── pages/
│   |- 1_Data.py        # Data dashboard and CRUD
|   |- 3_profile,py      #profile picture
│   └── 2_Chat_AI.py     # AI chat assistant
├── app_model/
│   ├── db.py            # Database connection
│   ├── schema.py        # Table definitions
│   ├── users.py         # User registration and login
│   └── records.py       # CRUD functions for records
├── DATA/                # Raw data and SQLite file
├── fetch_data.py        # Downloads data from the source
├── load_data.py         # Cleans data and loads it into SQLite
├── .streamlit/
│   └── secrets.toml     # API keys (not committed)
├── requirements.txt
├── .gitignore
└── README.md
```

## Security

- Passwords are hashed and salted with **bcrypt**; plain-text passwords are never stored.
- All SQL uses **parameterised queries** to prevent SQL injection.
- API keys are kept in `.streamlit/secrets.toml`, which is listed in `.gitignore`.
- Protected pages check `st.session_state` and redirect logged-out users to the login page.

## Author

**Gareth Mahachi** · Student ID - M01123693 · [GitHub](https://github.com/garethm9)
Built for **CST1510**, Middlesex University.

## Acknowledgements

- **Data:** 
<The data comes from an organisations github repository, "https://api.github.com/orgs/python/repos">

- **Libraries:** [Streamlit](https://docs.streamlit.io/), [bcrypt](https://pypi.org/project/bcrypt/), [pandas](https://pandas.pydata.org/)

- **Generative AI:**
I used chatgpt  in the research and understanding of my improvements and their codes, I used chatgpt for debbuging help and a number of other unexpected errors.
