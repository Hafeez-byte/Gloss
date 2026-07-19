# API.md

# Gloss Backend API

Version: 1.0

---

# POST /upload

Purpose

Upload a PDF.

Request

multipart/form-data

Response

Book metadata

Compilation status

---

# POST /compile/{book_id}

Purpose

Begin or resume compilation.

Response

Current status

Estimated progress

---

# GET /books

Returns

All imported books.

---

# GET /books/{book_id}

Returns

Book metadata.

Compilation status.

---

# GET /books/{book_id}/paragraphs

Returns

A list of paragraph summaries for the requested book.

---

# GET /books/{book_id}/paragraphs/{paragraph_number}

Returns

Paragraph details for the requested paragraph number, including annotations when available.

---

# GET /paragraph/{paragraph_id}

Returns

{
  "paragraph": {},
  "word_meanings": [],
  "background_knowledge": [],
  "walkthrough": {},
  "difficulty": ""
}

---

# POST /chat

Request

{
  "paragraph_id": 15,
  "question": "Why is Nietzsche saying this?"
}

Response

{
  "answer": "..."
}

---

# DELETE /books/{book_id}

Deletes

Book

Paragraphs

Annotations

Compilation progress

---

# GET /status/{book_id}

Returns

Compilation progress

Current paragraph

Current pass

Completion percentage