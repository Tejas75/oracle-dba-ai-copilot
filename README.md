# Oracle DBA Copilot — Streamlit Starter

A beginner-friendly Oracle troubleshooting learning app.

## Features
- Explain four sample Oracle error codes
- Search a small sample error library
- Basic educational SQL keyword checker
- Streamlit browser interface

## Important limitations
This starter does **not** connect to Oracle, use an AI model, retrieve live documentation, or execute SQL. The knowledge base contains only four illustrative records. The SQL checker is not a security boundary.

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Create a GitHub repository and upload `app.py`, `requirements.txt`, and `README.md`.
2. Sign in to Streamlit Community Cloud using GitHub.
3. Choose **Create app** / **New app**.
4. Select your repository, branch (usually `main`), and main file path `app.py`.
5. Deploy. Streamlit installs packages from `requirements.txt`.
6. Open the generated app URL.

The Streamlit Cloud interface may change; follow the current labels shown in your account.

## Safety
Do not commit passwords, database connection strings, wallet files, private keys, production logs, or confidential data to GitHub. This version does not require secrets.
