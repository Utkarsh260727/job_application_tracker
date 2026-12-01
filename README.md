# Job Application Tracker

A beginner-friendly portfolio project built with Python, FastAPI, SQLite, SQLAlchemy, Jinja2, HTML and CSS.

## Features
- Add, view, update and delete job applications
- Track Applied, Interview, Offer and Rejected statuses
- Dashboard summary counts
- Persistent SQLite database
- JSON API endpoint and interactive FastAPI docs

## Run locally (Mac)

1. Install Python 3.10 or newer.
2. Unzip the project and open Terminal in the project folder.
3. Create and activate a virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Start the app:
   ```bash
   uvicorn app.main:app --reload
   ```
6. Open http://127.0.0.1:8000 in your browser.
7. Open API documentation at http://127.0.0.1:8000/docs.

The `job_tracker.db` SQLite database is created automatically.

## Project structure
```text
job_application_tracker/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── templates/index.html
│   └── static/styles.css
├── requirements.txt
└── README.md
```

## Resume entry
**Job Application Tracker | Python, FastAPI, SQLite, SQLAlchemy, HTML, CSS**
- Developed a web-based application tracker using FastAPI and Python to create, view, update and delete job application records.
- Designed a relational data model and integrated SQLite with SQLAlchemy for persistent data storage.
- Built a responsive dashboard using HTML, CSS and Jinja2 templates to display application records and status summaries.
- Implemented REST endpoints and validated application inputs using FastAPI.

Only list features and technologies you have personally run, tested and can explain in an interview.
