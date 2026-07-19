# Gloss

**Version:** 1.0

**Status:** Product Specification

---

# Vision

Gloss is an AI-powered reading companion for intellectually challenging books.

Its purpose is to help readers understand difficult texts while preserving the experience of reading the original work.

Rather than replacing the author's writing with AI-generated summaries, Gloss provides contextual assistance that removes obstacles to understanding.

The reader should always spend more time reading the original book than reading AI-generated content.

---

# Problem Statement

Many classic books are difficult to read not because they contain difficult vocabulary, but because they assume background knowledge the reader does not possess.

Books such as *Beyond Good and Evil* frequently reference philosophical ideas, historical events, schools of thought, religious traditions, and cultural assumptions without explaining them.

Even when readers understand every individual sentence, they often fail to understand:

- why the author is making a particular argument
- what assumptions the paragraph depends upon
- how the paragraph connects to the larger work

Traditional dictionaries solve vocabulary problems.

Wikipedia solves isolated knowledge problems.

General AI chatbots answer questions.

None of these are designed specifically to accompany someone reading a difficult book.

Gloss exists to fill that gap.

---

# Design Philosophy

## Primary Principle

> The reader should spend more time reading the original book than reading the AI.

Every feature should encourage returning to the book rather than replacing it.

---

## Secondary Principles

### Minimal Intervention

The AI never interrupts the reader.

All assistance is optional.

---

### Explain, Don't Replace

Gloss explains difficult passages.

It does not rewrite the book.

---

### Preserve the Author's Intent

The AI should never simplify ideas by changing their meaning.

It should preserve nuance while improving understanding.

---

### Stay Grounded

Every explanation must remain grounded in:

- the current paragraph
- nearby paragraphs
- explicitly identified background knowledge

Speculation should be avoided.

---

### Progressive Learning

As the reader progresses through the book they should gradually become less dependent on Gloss.

The goal is not permanent assistance.

The goal is independent understanding.

---

# Target Reader

Gloss is designed for:

An intelligent reader who enjoys literature but has never formally studied philosophy.

Assumptions about the reader:

- comfortable reading books
- generally educated
- curious
- willing to think carefully
- unfamiliar with specialized philosophical terminology

Gloss is not intended for:

- academic researchers
- philosophy professors
- complete beginners who rarely read books

---

# Core Architecture

Gloss consists of two completely separate systems.

## Book Compiler

Runs once.

Analyzes the uploaded PDF.

Generates annotations.

Stores everything for future use.

This process may take several minutes.

---

## Reading Companion

Runs every time the reader opens the book.

Uses previously generated annotations.

Provides contextual assistance.

Answers questions.

Never regenerates annotations during reading.

---

# Reader Experience

The original paragraph always remains the primary focus.

Every AI feature is secondary.

Reader flow:

Read paragraph

↓

Hover difficult words if needed

↓

Open Background Knowledge if needed

↓

Open Walkthrough if needed

↓

Ask Reading Companion if still confused

↓

Continue reading

---

# Core Features

## Original Paragraph

The paragraph currently being read remains the center of the interface.

Nothing should compete visually with it.

---

## Contextual Word Meanings

Certain uncommon words are subtly highlighted.

Hovering displays:

- dictionary definition

- meaning within the current paragraph

Words should only be highlighted if they are likely to be unfamiliar to the target reader.

---

## Background Knowledge

Provides only the knowledge genuinely required to understand the paragraph.

Not every unfamiliar term should appear.

Each item contains:

### What it is

A concise explanation.

### Why it matters here

One or two sentences connecting the concept to the paragraph.

---

## Walkthrough

Length:

120–180 words.

Purpose:

Explain the author's reasoning.

The walkthrough should naturally explain:

- what claim the author is making

- why the claim is being made

- how the argument develops

- how the paragraph connects to surrounding paragraphs

The walkthrough should NOT:

- redefine background concepts

- explain vocabulary again

- summarize by removing important ideas

- replace the original paragraph

---

## Role in the Book

Every walkthrough ends with exactly one sentence.

Purpose:

Explain why this paragraph exists in the overall structure of the book.

Examples:

"This paragraph begins Nietzsche's criticism of traditional morality."

"This paragraph develops the argument introduced previously."

"This paragraph concludes the discussion on free will."

---

## Difficulty Rating

Every paragraph receives one label.

Easy

Moderate

Hard

The rating estimates difficulty for the target reader.

---

## Reading Companion

A contextual AI assistant.

It always remains anchored to the current paragraph.

It may answer:

- paragraph questions

- requests for examples

- requests for simpler explanations

- background questions related to the paragraph

It should avoid becoming a general-purpose chatbot.

---

# Success Criteria

Gloss succeeds when readers can finish intellectually difficult books while gradually relying less on AI assistance.

The AI should function as temporary scaffolding rather than a permanent replacement for careful reading.

---

# Version 1 Scope

Included

- PDF upload

- Book compilation

- Paragraph navigation

- Contextual word meanings

- Background knowledge

- Walkthrough

- Role in the Book

- Difficulty rating

- Reading Companion chat

Not Included

- user accounts

- cloud sync

- semantic search

- multi-agent systems

- vector databases

- flashcards

- spaced repetition

- progress tracking

- mobile application

- social features

---

# Product Identity

Name:

Gloss

Tagline:

**Understand difficult books without replacing them.**

Mission:

Make humanity's most intellectually demanding books accessible while preserving the experience of reading them.