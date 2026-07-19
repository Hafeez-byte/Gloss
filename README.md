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

**Milestone 1** ✅ Complete - Project foundation
- Next.js + TypeScript frontend
- FastAPI + SQLAlchemy backend
- SQLite database with proper schema
- Tailwind CSS styling configured

**Milestone 2** ✅ Complete - PDF Import
- PDF upload with validation
- Metadata extraction (title, author, page count)
- Cover image extraction from first page
- Book storage in database
- Library UI with book cards
- Book management (delete, view status)

**Milestone 3** ✅ Complete - Paragraph Extraction
- Extract text from PDFs using PyMuPDF
- Split into paragraphs
- Store in database
- Create navigation endpoints

**Milestone 4** ✅ Complete - Book Compiler
- Compiler passes (word analysis, background knowledge, walkthrough, difficulty)
- Compilation progress tracking
- Resumable compilation

**Milestone 5** ✅ Complete - Reader
- Reader screen with paragraph navigation
- Highlighted word meanings
- Background knowledge section
- Walkthrough section
- Difficulty badge

**Milestone 6** ⏳ Future - Reading Companion
- Chat input
- Prompt builder
- Gemini integration
- Markdown rendering
- Error handling
