# DATABASE.md

# Gloss Database Specification

Version: 1.0

---

# Database

Engine

SQLite

Reason

- Lightweight
- Local-first
- No setup required
- Fast enough for Version 1
- Easy to migrate later

---

# Table: books

Stores imported books.

Columns

id INTEGER PRIMARY KEY

title TEXT NOT NULL

author TEXT

cover_path TEXT

file_path TEXT NOT NULL

total_pages INTEGER

total_paragraphs INTEGER

status TEXT

created_at DATETIME

updated_at DATETIME

Status Values

- pending
- compiling
- completed
- failed

---

# Table: paragraphs

Stores every paragraph.

Columns

id INTEGER PRIMARY KEY

book_id INTEGER

chapter TEXT

paragraph_number INTEGER

page_number INTEGER

text TEXT

difficulty TEXT

difficulty_confidence REAL

created_at DATETIME

Foreign Key

book_id → books.id

---

# Table: word_meanings

Columns

id INTEGER PRIMARY KEY

paragraph_id INTEGER

word TEXT

dictionary_meaning TEXT

contextual_meaning TEXT

confidence REAL

Foreign Key

paragraph_id → paragraphs.id

---

# Table: background_knowledge

Columns

id INTEGER PRIMARY KEY

paragraph_id INTEGER

title TEXT

what_it_is TEXT

why_it_matters TEXT

confidence REAL

Foreign Key

paragraph_id → paragraphs.id

---

# Table: walkthroughs

Columns

id INTEGER PRIMARY KEY

paragraph_id INTEGER

content TEXT

role_in_book TEXT

confidence REAL

Foreign Key

paragraph_id → paragraphs.id

---

# Table: compilation_progress

Purpose

Allows interrupted compilation to resume.

Columns

id INTEGER PRIMARY KEY

book_id INTEGER

current_pass INTEGER

current_paragraph INTEGER

completed BOOLEAN

last_updated DATETIME

Foreign Key

book_id → books.id

---

# Relationships

Book

↓

Paragraphs

↓

Word Meanings

↓

Background Knowledge

↓

Walkthrough

Each paragraph owns its annotations.

---

# Indexes

Create indexes on

book_id

paragraph_number

paragraph_id

status

These improve reading performance.

---

# Deletion Rules

Deleting a book removes

- paragraphs

- word meanings

- background knowledge

- walkthroughs

- compilation progress

Cascade delete.

---

# Reading Flow

Book

↓

Paragraph

↓

Annotations

The UI never loads the whole book.

Only the requested paragraph.

---

# Future Compatibility

Reserved for Version 2

Bookmarks

Notes

Highlights

User Progress

Search

These are intentionally omitted from Version 1.