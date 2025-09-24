# TaskBoard — FastAPI + React demo

A small demo project showing a minimal TaskBoard (Trello-like) application built with:

- **Backend**: FastAPI, SQLAlchemy, SQLite, JWT auth
- **Frontend**: React + Vite, Axios

This repository is intended as a portfolio sample. It includes a basic authentication flow and simple endpoints for boards, lists and tasks. The frontend is a minimal demo to show integration.

## Run backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

API will run at `http://127.0.0.1:8000`.

## Run frontend
```bash
cd frontend
npm install
npm run dev
```

Frontend will run at `http://localhost:5173` by default (Vite).

## Notes
- The backend uses a simple SQLite database `taskboard.db` in the backend folder.
- **Important**: change `SECRET_KEY` in `backend/app/auth.py` before deploying.
- This scaffold is intentionally minimal so you can extend it: add drag-and-drop, realtime updates, PostgreSQL, Docker Compose, CI, tests, etc.

License: MIT
