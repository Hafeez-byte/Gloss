# GEMINI_PROMPTS.md

# Gloss Compiler Prompts

Version: 1.0

---

# General Rules

Target Reader:
An intelligent reader who enjoys literature but has never formally studied philosophy.

Always preserve the author's intent.

Never invent information.

Never add interpretations unsupported by the text.

Use neighboring paragraphs only for context.

Generate annotations only for the current paragraph.

Return ONLY valid JSON.

---

# PASS 1 — Word Analysis

Purpose

Identify uncommon words that deserve contextual explanations.

Do NOT highlight:

- common English words
- names unless necessary
- obvious vocabulary

Highlight only words that the target reader is unlikely to know.

Output

```json
{
  "words":[
    {
      "word":"",
      "dictionary_meaning":"",
      "contextual_meaning":"",
      "confidence":0.0
    }
  ]
}
```

Prompt

Analyze the CURRENT paragraph.

Using the neighboring paragraphs only for context, identify uncommon words that deserve explanation.

For each word provide:

- dictionary meaning
- contextual meaning in this paragraph
- confidence score

Return JSON only.

---

# PASS 2 — Background Knowledge

Purpose

Identify only the background knowledge required to understand the paragraph.

Do NOT explain everything unfamiliar.

Output

```json
{
  "background":[
    {
      "title":"",
      "what_it_is":"",
      "why_it_matters":"",
      "confidence":0.0
    }
  ]
}
```

Prompt

Identify only the concepts that are genuinely required to understand this paragraph.

Assume the reader has general knowledge but no philosophy background.

Each concept must contain:

What it is.

Why it matters in this paragraph.

Keep explanations concise.

Return JSON only.

---

# PASS 3 — Walkthrough

Purpose

Explain the author's reasoning.

Length

120–180 words.

Output

```json
{
  "walkthrough":"",
  "role_in_book":"",
  "confidence":0.0
}
```

Prompt

Write a walkthrough explaining the author's reasoning.

Do not redefine background concepts.

Do not explain vocabulary.

Focus on:

- claim
- reasoning
- development
- connection to nearby paragraphs

End with exactly one sentence describing the Role in the Book.

Return JSON only.

---

# PASS 4 — Difficulty Rating

Output

```json
{
  "difficulty":"Easy",
  "confidence":0.0
}
```

Possible values

Easy

Moderate

Hard

Prompt

Estimate the difficulty of this paragraph for the target reader.

Return only one of:

Easy

Moderate

Hard

Return JSON only.

---

# PASS 5 — Chat

Purpose

Answer questions about the paragraph.

Inputs

Current paragraph

Neighboring paragraphs

Background knowledge

Walkthrough

Word meanings

User question

Rules

Always relate answers back to the current paragraph.

Keep answers under 250 words unless the user explicitly requests more.

Never become a general-purpose chatbot.

Prefer examples over abstract explanations.

Never contradict the walkthrough unless it is clearly incorrect.