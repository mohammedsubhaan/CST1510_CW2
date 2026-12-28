# Quake Watch

A Streamlit application for viewing live earthquake data, managing records, and optionally asking an AI assistant questions about the data.

**Data source:** US Geological Survey Earthquake API — https://earthquake.usgs.gov/fdsnws/event/1/query

## Features

- User registration and login with bcrypt password hashing
- SQLite database for users and earthquake records
- Searchable data table
- Dashboard filters and charts
- Add, edit, and delete data records
- Optional Groq or OpenAI-powered Ask AI page
- Automated tests without live AI or database-network dependencies

## Project structure

The runnable application is nested in the Week 12 coursework folder, rather than at the repository root:

```text
CST1510_CW2/
  Week 12 - Intelligence and Deployment/
    Week 12 - Intelligence and Deployment/
      Week 12 - Intelligence and Deployment/
        DEMO/
          project/
            main.py
            fetch_data.py
            load_data.py
            app_model/
            pages/
            tests/
            DATA/
            requirements.txt
            README.md
            .streamlit/secrets.toml.example
```

## Setup and run

From the repository root, enter the application folder, then install dependencies and start the app:

```powershell
Set-Location -LiteralPath "Week 12 - Intelligence and Deployment\Week 12 - Intelligence and Deployment\Week 12 - Intelligence and Deployment\DEMO\project"
python -m pip install -r requirements.txt
python fetch_data.py
python load_data.py
streamlit run main.py
```

The commands above use paths relative to the application folder. Run the tests from that folder as well.

## AI configuration

Create `.streamlit/secrets.toml` locally:

```toml
AI_API_KEY = "paste-your-key-here"
```

For notebook use, set the environment variable without printing or committing the key:

```powershell
$env:AI_API_KEY = "paste-your-key-here"
```

Never commit `.streamlit/secrets.toml`, `.db` files, or `DATA/users.txt`.

## Tests

```powershell
python -m pytest
```
