# HANDOFF

## Current Goal
Complete Milestones 3, 4, and 5 so Gloss supports paragraph extraction, compiler annotation passes, and the reader interface.

---

## Current Status

### ✅ Finished (Milestones 1–5):
- Project foundation (Next.js, FastAPI, SQLite, Tailwind CSS)
- PDF upload and validation
- Metadata extraction (title, author, page count)
- Cover image extraction
- Book storage and management
- Paragraph extraction and storage
- Navigation endpoints for paragraphs
- Compiler passes for word analysis, background knowledge, walkthrough, and difficulty
- Reader screen with paragraph navigation and annotations
- Word highlights with tooltips
- Background knowledge and walkthrough sections
- Difficulty badge display

### 🔄 In Progress:
- End-to-end chat companion remains future work

### ❌ Blocked:
- None currently

---

## Files Being Worked On

**Backend:**
- `backend/app/api/books.py` - Book and paragraph routes
- `backend/app/services/compiler.py` - Compilation pipeline and annotation storage
- `backend/app/services/paragraph_extractor.py` - PDF paragraph extraction
- `backend/app/schemas/paragraph.py` - Paragraph summary/detail schemas

**Frontend:**
- `frontend/components/library/book-card.tsx` - Library navigation
- `frontend/components/reader/book-reader.tsx` - Reader interface
- `frontend/app/book/[bookId]/page.tsx` - Dynamic book reader route
- `frontend/lib/books.ts` - API client helpers

**Database:**
- `database/gloss.db` - Local SQLite database currently in use

---

## Next Steps

### For Future Work (Milestone 6):
1. Add the Reading Companion chat interface
2. Implement Gemini prompt builder for question answering
3. Support markdown-rich assistant responses
4. Enhance error handling for AI failures

---

## Important Context

### Architecture Decisions:
- Compiler and reader remain separate systems
- Compiler runs once per book as a background task
- Reader uses pre-compiled annotations only
- No vector database or semantic search in V1
- SQLite for local-first experience

### Dependencies:
- Gemini API for compiler and chat features
- PyMuPDF for PDF processing
- FastAPI for backend
- Next.js for frontend

### Database Schema:
- Books table: stores metadata
- Paragraphs table: stores extracted text
- Word Meanings, Background Knowledge, Walkthrough: store annotations
- Compilation Progress: tracks compiler state

### Important Assumptions:
- Books are read sequentially by paragraph
- Annotations are permanent once compiled
- No user accounts or sync in V1
- Chat remains future work for next milestone

---

## Known Issues

- None currently identified for Milestones 1–5

---

## Testing Notes

**Backend:**
- Health check working: `GET /health` → "ok"
- Books API working: `GET /books` → returns list
- Paragraph summary API working: `GET /books/{book_id}/paragraphs`
- Paragraph detail API working: `GET /books/{book_id}/paragraphs/{paragraph_number}`
- Compiler endpoint validates `GLOSS_GEMINI_API_KEY` before starting compilation
- Compiler pipeline verified via mocked Gemini unit tests

**Frontend:**
- Library screen displays correctly
- Book card open button navigates to reader
- Reader screen builds successfully
- Paragraph navigation is functional
- Highlight tooltips work when annotations exist

---

## Running Locally

### Backend:
```powershell
cd backend
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
python -m uvicorn app.main:app --reload
# Runs on http://localhost:8000
```

### Frontend:
```powershell
cd frontend
npm install
npm run dev
# Runs on http://localhost:3000
```

---

## Last Updated

2026-07-19 23:45 (Session 4 - Milestones 3, 4, and 5 verified and committed)

---

## Important Context

### Architecture Decisions:
- Compiler and reader are completely separate systems
- Compiler runs once per book (background task)
- Reader uses pre-compiled data (never regenerates)
- No vector database or semantic search in V1
- SQLite for local-first experience

### Dependencies:
- Gemini API for text analysis (configured, not yet tested)
- PyMuPDF for PDF processing (working)
- FastAPI for backend (working)
- Next.js for frontend (working)

### Database Schema:
- Books table: stores metadata
- Paragraphs table: stores extracted text
- Word Meanings, Background Knowledge, Walkthrough: store annotations
- Compilation Progress: tracks compiler state

### Important Assumptions:
- Books are read sequentially by paragraph
- Annotations are permanent once compiled
- No user accounts or sync in V1
- Chat stays anchored to current paragraph

---

## Known Issues

- None currently identified in Milestone 2

---

## Testing Notes

**Backend:**
- Health check working: `GET /health` → "ok"
- Books API working: `GET /books` → returns list
- PDF upload endpoint ready: `POST /upload`
- Compilation status endpoint ready: `GET /status/{book_id}`

**Frontend:**
- Library screen displays correctly
- Book cards render with metadata
- No PDFs uploaded yet (ready for testing)

---

## Running Locally

### Backend:
```powershell
cd backend
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
python -m uvicorn app.main:app --reload
# Runs on http://localhost:8000
```

### Frontend:
```powershell
cd frontend
npm install
npm run dev
# Runs on http://localhost:3000
```

---

## Last Updated

2026-07-19 18:30 (Session 2 - Handoff and Milestone 2 completion)