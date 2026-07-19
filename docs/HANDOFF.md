# HANDOFF

## Current Goal
Implement Milestone 3: Paragraph Extraction and preparation for compiler passes.

---

## Current Status

### ✅ Finished (Milestone 1 & 2):
- Project foundation (Next.js, FastAPI, SQLite, Tailwind CSS)
- PDF upload and validation
- Metadata extraction (title, author, page count)
- Cover image extraction
- Book storage and management
- Library UI with book cards
- Backend REST API for books management

### 🔄 In Progress:
- Testing PDF upload flow end-to-end
- Verifying compiler infrastructure readiness

### ❌ Blocked:
- None currently

---

## Files Being Worked On

**Backend:**
- `backend/app/services/paragraph_extractor.py` - Ready for implementation
- `backend/app/services/compiler.py` - Skeleton complete, needs testing

**Frontend:**
- `frontend/components/library/` - Fully implemented
- Reader UI (not yet started)

**Database:**
- `database/gloss.db` - Created and working

---

## Next Steps

### For Milestone 3 (Paragraph Extraction):
1. Test PDF paragraph extraction with sample PDFs
2. Implement paragraph splitting logic
3. Store extracted paragraphs in database
4. Create navigation endpoints for paragraphs
5. Update book total_paragraphs count

### For Milestone 4 (Compiler):
1. Implement word analysis pass
2. Implement background knowledge pass
3. Implement walkthrough generation
4. Implement difficulty rating
5. Test with sample paragraphs

### For Milestone 5 (Reader UI):
1. Create reader screen component
2. Display current paragraph
3. Show word meanings with hover tooltips
4. Show background knowledge section
5. Show walkthrough section
6. Add navigation controls (next/previous paragraph)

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