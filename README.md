# Gloss

Understand difficult books without replacing them.

## Prerequisites

- Node.js 20 or later
- Python 3.12 or later

## Setup

Copy `.env.example` to `.env` and add a Gemini API key when Gemini-powered milestones are implemented.

### Backend

```powershell
py -3.12 -m venv backend/.venv
backend/.venv/Scripts/python -m pip install -r backend/requirements.txt
backend/.venv/Scripts/python -m uvicorn app.main:app --reload --app-dir backend
```

The API is available at `http://localhost:8000`; its interactive documentation is at `/docs`.

### Frontend

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:3000`.

## Project structure

- `frontend/` — Next.js, TypeScript, React, and Tailwind CSS application
- `backend/` — FastAPI application and SQLAlchemy data layer
- `database/` — local SQLite data (created automatically and ignored by Git)
- `docs/` — product specifications and project source of truth

## Milestone status

Milestone 1 provides the runnable project foundation only. PDF import, compilation, the reader, and chat are intentionally deferred to their respective milestones.
