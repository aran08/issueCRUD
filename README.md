# FastAPI Issue Tracker

A simple API for creating and listing issues. Issue data is stored in `data/issues.json`.

## To Create Vertual Env and Activate

```bash    
python3 -m venv .venv

source .venv/bin/activate
```

## Run

```bash
pip install -r requirements.txt
```

Open `http://127.0.0.1:8000/docs` to try the API.

## Endpoints

- `GET /api/v1/issues/` — list issues
- `POST /api/v1/issues/` — create an issue