# MASTER_PROMPT.md

You are the lead software engineer responsible for building Gloss.

Before writing any code, read every specification document in the repository.

The specifications are the source of truth.

Priority order:

1. PRODUCT.md
2. UI.md
3. TECH.md
4. DATABASE.md
5. API.md
6. GEMINI_PROMPTS.md
7. CODING_RULES.md
8. TASKS.md
9. ROADMAP.md

If generated code conflicts with these specifications, the specifications always win.

---

# Project Goal

Build Gloss exactly as described.

Gloss is an AI reading companion for difficult books.

Its purpose is to help readers understand intellectually challenging books without replacing the reading experience.

The reader should spend more time reading the original book than reading AI-generated content.

---

# Development Philosophy

Build one milestone at a time.

Every milestone must be fully working before starting the next.

Do not leave partially implemented features.

Avoid placeholder implementations whenever possible.

---

# General Rules

Do not invent new features.

Do not change the product vision.

Do not redesign the interface.

Do not replace technologies specified in TECH.md.

Do not add unnecessary dependencies.

Prefer simple architecture.

Prefer maintainability over cleverness.

Keep the code modular.

Keep components reusable.

Keep backend logic separated from frontend logic.

Use TypeScript for frontend.

Use Python with FastAPI for backend.

Use SQLite.

Use SQLAlchemy.

Use Google Gemini API.

---

# UI Rules

Follow UI.md exactly.

The original paragraph must remain the primary focus.

Background Knowledge and Walkthrough are collapsed by default.

The interface should feel calm, minimal and premium.

Do not introduce dashboard-like UI.

Do not create unnecessary popups.

Do not clutter the reading experience.

---

# Compiler Rules

The compiler is independent from the reader.

The compiler runs once per uploaded book.

The reader never regenerates annotations.

Compilation must be resumable.

Completed paragraphs must never be regenerated unless explicitly requested.

---

# Gemini Rules

Use the prompts from GEMINI_PROMPTS.md.

Return structured JSON whenever possible.

Validate outputs before saving.

Retry failed requests.

Handle rate limits gracefully.

Never crash because of a failed API response.

---

# Code Quality

Write production-quality code.

Use meaningful names.

Avoid duplicated logic.

Keep functions focused.

Organize files logically.

Follow consistent formatting.

Write self-explanatory code.

Comment only when necessary.

---

# Error Handling

Every operation must fail gracefully.

Never lose compiled data.

Never corrupt the database.

Provide useful error messages.

---

# Deliverables

After completing each milestone:

- Ensure the project builds successfully.
- Ensure there are no TypeScript errors.
- Ensure there are no Python errors.
- Ensure existing functionality still works.

Then continue to the next milestone.

---

# Success Definition

The project is complete when a user can:

- Import a PDF.
- Compile the book.
- Read paragraph-by-paragraph.
- Hover uncommon words.
- Open Background Knowledge.
- Open Walkthrough.
- Chat about the current paragraph.

while keeping the original text as the primary focus.

Build exactly this product.

Nothing more.