---
name: 42-log
description: Use when a 42 student wants to write or extend a learning log for a project (concepts, design decisions, traps, verification steps, evaluation Q&A). Follows the project's existing log format if there is one. Never includes solution code.
license: MIT
metadata:
  project: 42-learning-skills
---

# Write a learning log

**Input:** the user's request after the skill name — what to record (for example
"ex01", "catch-up after the review").

## Shared rules (all 42 skills)

- Follow the 42 Learning Policy: `~/.42-learning/learning-policy.md` (installed by
  `install.sh`), or `../../policy/learning-policy.md` relative to this file. If
  neither can be read, these essentials still apply: **no solution code in
  learning mode; three-part bug reports and always name what is good; run it
  before you claim it; answer in the learner's language.**
- Before starting, read `~/.42-learning/config.md` and the `## all` and
  `## 42-log` sections of `~/.42-learning/lessons.md` if they exist, and apply
  them (they never override the policy's protected core).
- When finished, follow **Record lessons** at the end of this file.

Write the log in the learner's language unless the project's existing logs or
`config.md` say otherwise (for example, bilingual logs).

## 1. Where and how

- **An existing format wins.** Search the project first (`docs/learning/`, a
  `work_log/TEMPLATE.md`, ...). Follow rules in the project's instruction file or
  in `lessons.md`.
- If there is nothing, create `docs/learning/<project>.md` **outside the files that
  get submitted** (or exclude it). If a README has a table of contents, add a line.

## 2. Structure (per exercise)

| Section | Content |
|---|---|
| What it builds / new concepts | What is being built. Key points of the concepts. Behavior tables are marked *measured*, with versions. |
| Design decisions | The choice and **the alternatives not chosen**, and what each leads to later (consequences, costs). |
| Traps | Where, why it was a problem, how it was noticed. Mark important ones **[Important]**. Note if the same kind of mistake has happened before, and how many times. |
| Verification | Commands run and the expected result. |
| Evaluation Q&A | Likely questions and the key points of the answer (short enough to say aloud). |

At the top of the log: what it covers (section range) and the environment used
for verification. At the end: sources and related files.

## 3. Rules

- **No solution code.** Illustrate syntax with a different topic than the exercise.
- Parts the learner must **explain in their own words** (what evaluators ask
  about) stay as **blank fields** — do not fill in the answer.
- **Design decision tables: you may fill in decisions the learner has already made.**
  - Write: the decision (with date), the learner's reason (in their words where
    possible), rejected alternatives and why, consequences and costs, the
    measurement behind it (link to the section), and anything not yet verified
    (mark it *unverified*).
  - Rows the learner **has not decided** stay as ✍. Never record your own
    recommendation as a decision.
  - "In my own words" fields in the evaluation Q&A stay blank — they are practice
    for speaking. Fill them only if the learner asks.
  - If one decision affects several logs, write the detailed version once and
    reference that section from the others.
- Never write unmeasured behavior as fact.
- When you add a section, renumber the following ones and update the coverage
  note at the top and every internal reference (§ numbers).

## 4. When done

Report in a table what was written where. Commit only when asked — with the
learner's authorship only, no `Co-Authored-By` or AI trailer.

## Record lessons

If, during this session, the learner corrected you or changed how they want logs
written (format, language, level of detail), tell the learner in one line and —
unless they decline — append it to `~/.42-learning/lessons.md` under `## 42-log`
(or `## all`):

```
- [YYYY-MM-DD] (x1) Situation: <what happened> → Next time: <what to do>
```

If an equivalent entry exists, increase its count instead of adding a new one.
When a count reaches 2 or more, mention once that `42-improve` can turn it into a
permanent change to the skill.
