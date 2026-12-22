# CST1510 CW2 – Multi-Page Data & AI Dashboard

A multi-page **Streamlit** web application built with **SQLite**, **bcrypt** authentication, and the **Groq API**.

## Project Structure

- `main.py` – Application entry point
- `pages/` – Multi-page Streamlit views
- `app_model/` – Database and application models
- `auth.py` – User registration and login logic
- `fetch_data.py` / `load_data.py` – Data ingestion and loading scripts
- `DATA/` – Local data directory (`app.db` and data files)
- `Test folder/test_cw2.py` – Automated unit test suite (8 tests)
- `requirements.txt` – Python dependencies

## Setup & Installation

1. Create and activate a virtual environment:
   ```cmd
   python -m venv .venv
   .venv\Scripts\activate