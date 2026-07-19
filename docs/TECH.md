# TECH.md

# Gloss Technical Architecture

Version: 1.0

---

# Overview

Gloss consists of two completely independent systems.

1.

Book Compiler

Runs once.

Produces annotations.

Stores results.

---

2.

Reading Companion

Reads compiled data.

Answers questions.

Never regenerates annotations.

---

# Technology Stack

Frontend

Next.js

TypeScript

Tailwind CSS

React

Backend

Python

FastAPI

Database

SQLite

AI

Google Gemini API

PDF Processing

PyMuPDF

ORM

SQLAlchemy

---

# High Level Architecture

                PDF

                 │

         Book Compiler

                 │

            Gemini API

                 │

             SQLite

────────────────────────────────

         Reading Companion

                 │

            Gemini API

                 │

             Frontend

---

# Project Structure

gloss/

frontend/

backend/

database/

prompts/

compiler/

chat/

api/

models/

README.md

PRODUCT.md

UI.md

TECH.md

PROMPTS.md

---

# Compiler Pipeline

Every book passes through the same stages.

Extract PDF

↓

Split Paragraphs

↓

Generate Word Meanings

↓

Generate Background Knowledge

↓

Generate Walkthrough

↓

Assign Difficulty

↓

Estimate Confidence

↓

Save

Each stage is independent.

---

# Context Window

For paragraph N

Gemini receives

Paragraph N-2

Paragraph N-1

Paragraph N

Paragraph N+1

Paragraph N+2

Only paragraph N receives annotations.

Neighboring paragraphs exist only to improve understanding.

---

# Database

Books

id

title

author

cover

status

created_at

---

Paragraphs

id

book_id

chapter

paragraph_number

text

difficulty

---

Word Meanings

id

paragraph_id

word

dictionary_meaning

contextual_meaning

confidence

---

Background Knowledge

id

paragraph_id

title

what_it_is

why_it_matters

confidence

---

Walkthrough

id

paragraph_id

content

role_in_book

confidence

---

Compilation Status

id

book_id

current_paragraph

completed

failed

updated_at

---

# Compiler Behaviour

Compilation occurs paragraph-by-paragraph.

Every successful paragraph is immediately saved.

If compilation stops unexpectedly

Resume from the next unfinished paragraph.

Never restart the book.

---

# Gemini Usage

Gemini performs

Word Analysis

Background Knowledge

Walkthrough

Difficulty Rating

Confidence Estimation

The application should use structured JSON output whenever possible.

---

# Prompt Isolation

Each compiler pass has its own prompt.

Never combine multiple passes into one giant prompt.

This keeps prompts maintainable.

---

# Reading Companion

When a question is asked

Load

Current Paragraph

Previous Two Paragraphs

Next Two Paragraphs

Background Knowledge

Walkthrough

Word Meanings

↓

Construct Prompt

↓

Gemini

↓

Answer

No vector search.

No embeddings.

No semantic retrieval.

---

# Cache

Compiled annotations are permanent.

Chat responses are temporary.

Do not store conversations in Version 1.

---

# API

POST

/upload

Upload PDF.

---

POST

/compile

Begin compilation.

---

GET

/books

Library.

---

GET

/book/{id}

Book metadata.

---

GET

/paragraph/{id}

Return

paragraph

background knowledge

walkthrough

difficulty

word meanings

---

POST

/chat

Ask Reading Companion.

---

# Error Handling

Gemini unavailable

Retry automatically.

If retries fail

Pause compilation.

Resume later.

Never lose completed paragraphs.

---

# Security

Gemini API Key

Stored locally.

Never hardcoded.

Never committed.

---

# Performance Goals

Book opens instantly.

Paragraph loads instantly.

Chat begins within a few seconds.

Compilation may take several minutes.

---

# Future Expansion

Possible future additions

Multiple models

Cloud sync

Shared annotations

Book export

Search

Version 1 intentionally excludes these.

Architecture should remain simple.

---

# Guiding Principle

Prefer simple architecture over fashionable architecture.

Version 1 should be understandable by a single developer.

Avoid introducing unnecessary technologies.

Every dependency must solve a real problem.