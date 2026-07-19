# TASKS.md

# Gloss Development Tasks

Version: 1.0

---

# Milestone 1 — Project Setup

- [ ] Create frontend (Next.js + TypeScript)
- [ ] Create backend (FastAPI)
- [ ] Configure TailwindCSS
- [ ] Configure SQLite
- [ ] Configure SQLAlchemy
- [ ] Configure Gemini API
- [ ] Environment variable loading
- [ ] Basic project structure

Goal:

Project runs successfully.

---

# Milestone 2 — PDF Import

- [ ] Upload PDF
- [ ] Save PDF locally
- [ ] Extract metadata
- [ ] Extract cover (if available)
- [ ] Store book in database
- [ ] Show book in library

Goal:

Books appear in the library.

---

# Milestone 3 — Paragraph Extraction

- [x] Extract text using PyMuPDF
- [x] Split into paragraphs
- [x] Number paragraphs
- [x] Store paragraphs

Goal:

Books can be navigated paragraph-by-paragraph.

---

# Milestone 4 — Book Compiler

Implement compiler passes.

- [x] Word Analysis
- [x] Background Knowledge
- [x] Walkthrough
- [x] Difficulty Rating
- [x] Confidence Score

Goal:

Compiled book stored in database.

---

# Milestone 5 — Reader

- [x] Reader screen
- [x] Paragraph navigation
- [x] Highlight uncommon words
- [x] Hover tooltips
- [x] Background Knowledge
- [x] Walkthrough
- [x] Difficulty badge

Goal:

User can comfortably read.

---

# Milestone 6 — Reading Companion

- [ ] Chat input
- [ ] Prompt builder
- [ ] Gemini integration
- [ ] Markdown rendering
- [ ] Error handling

Goal:

Chat works for every paragraph.

---

# Milestone 7 — Polish

- [ ] Resume compilation
- [ ] Loading screens
- [ ] Error screens
- [ ] Settings
- [ ] Keyboard shortcuts
- [ ] Performance improvements

Goal:

Version 1 complete.