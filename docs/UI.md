# UI.md

# Gloss User Interface Specification

Version: 1.0

---

# Design Philosophy

The interface should disappear behind the book.

Readers should feel like they are reading a beautifully typeset book with an intelligent assistant sitting quietly beside them.

The UI must never compete with the text.

Every design decision should prioritize readability.

---

# Design Language

Style

Minimal

Elegant

Academic

Distraction-free

Premium

Think:

Apple Books

Kindle

Notion

Medium

Avoid:

Dashboard aesthetics

Busy interfaces

Large colorful cards

AI chatbot styling

---

# Theme

Default:

Light Mode

Background:

Warm off-white (#FAF9F6)

Primary Text:

Almost black (#1F1F1F)

Secondary Text:

Dark gray

Accent:

Deep Blue

Hover:

Very subtle

Borders:

Light gray

Rounded corners:

Small

No glassmorphism.

No neon.

No gradients.

No excessive animations.

---

# Typography

Book Text

Font:

Lora

Fallback:

Georgia

Font Size:

20px

Line Height:

1.9

Maximum line width:

70 characters

Paragraph spacing:

Generous

Everything should encourage long-form reading.

---

# Application Structure

There are four screens.

1.

Library

↓

2.

Book Compilation

↓

3.

Reader

↓

4.

Settings

Nothing else.

---

# Screen 1

Library

Purpose

Display all imported books.

Layout

Top Navigation

---------------------------------

Gloss

Import Book

Settings

---------------------------------

Books

Book Card

Book Card

Book Card

Book Card

Book Card

Each card displays

Cover

Title

Author

Compilation Status

Open Button

Delete Button

If compilation is incomplete

Show

Continue Compilation

instead of Open.

---

# Import Book

User clicks

Import Book

Choose PDF

Book immediately appears

Status:

Compiling...

---

# Screen 2

Compilation Screen

Purpose

Show preprocessing progress.

Layout

Book Cover

Book Title

Progress Bar

Current Paragraph

Estimated Time Remaining

Compiler Activity

Example

Generating Walkthrough...

Analyzing Background Knowledge...

Saving Paragraph...

The user may close the app.

Compilation resumes later.

---

# Screen 3

Reader

This is the heart of Gloss.

Layout

----------------------------------------------------

Header

----------------------------------------------------

Book Title

Chapter

Paragraph Number

Difficulty Rating

----------------------------------------------------

Main Reading Area

----------------------------------------------------

Current Paragraph

----------------------------------------------------

Background Knowledge ▼

----------------------------------------------------

Walkthrough ▼

----------------------------------------------------

Chat

----------------------------------------------------

The paragraph occupies most of the screen.

Everything else is secondary.

---

# Paragraph

Largest element.

Centered.

Wide margins.

No borders.

No cards.

It should feel like reading paper.

---

# Highlighted Words

Appearance

Very subtle underline.

Not bright colors.

Hovering

Small floating tooltip.

Contents

Word

Dictionary Meaning

Meaning in this paragraph

Tooltip disappears when cursor leaves.

---

# Difficulty Rating

Displayed beside paragraph number.

Values

Easy

Moderate

Hard

Color

Gray

Blue

Amber

Small badge.

Not visually dominant.

---

# Background Knowledge

Collapsed by default.

Header

Background Knowledge ▼

Click expands.

Each item appears as

Concept Name

↓

What it is

Why it matters here

Items separated with spacing.

No huge cards.

---

# Walkthrough

Collapsed by default.

Header

Walkthrough ▼

Expanded

120–180 words.

At bottom

Role in the Book

Displayed separately.

Example

Role in the Book

This paragraph begins Nietzsche's criticism of modern morality.

Use a subtle divider.

---

# Reading Companion

Position

Bottom of page.

Simple.

No giant chat window.

Layout

Question Input

Send Button

Conversation

Scrollable

Messages

User

Right aligned

Assistant

Left aligned

Markdown supported.

Code blocks unnecessary.

Tables allowed.

Lists allowed.

---

# Chat Behaviour

Assistant should answer briefly.

Default length

100–250 words.

Only produce longer answers if explicitly requested.

---

# Loading States

Book compiling

Progress bar.

Reader loading

Skeleton paragraph.

Chat generating

Animated typing indicator.

---

# Error States

Gemini unavailable

Display

Unable to contact AI.

Retry

Cancel

Book compilation failed

Show

Retry Failed Paragraphs

instead of restarting.

---

# Settings

Contains

Theme

Gemini API Key

Font Size

Paragraph Width

Context Window

Reset Compiler Cache

About Gloss

---

# Keyboard Shortcuts

Next Paragraph

↓

Arrow Down

Previous Paragraph

↑

Toggle Background Knowledge

B

Toggle Walkthrough

W

Focus Chat

/

Escape

Close expanded section.

---

# Animations

Very subtle.

Expand

200ms

Collapse

200ms

Tooltip

Fade

Buttons

Small hover effect.

Nothing flashy.

---

# Responsive Behaviour

Desktop

Optimized.

Tablet

Supported.

Mobile

Not included in Version 1.

---

# Accessibility

Keyboard navigable.

Screen reader labels.

Adjustable font size.

High contrast mode.

No information conveyed solely through color.

---

# Overall Feeling

The interface should feel calm.

Readers should forget they are using software.

The AI should feel like handwritten scholarly notes in the margin rather than another application demanding attention.

If users describe Gloss as "peaceful to read," the interface has succeeded.