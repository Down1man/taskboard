# TaskBoard Backend

## Quick start

1. Create virtualenv and install:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Run the server:
```bash
uvicorn app.main:app --reload
```

Server will run at `http://127.0.0.1:8000`.
