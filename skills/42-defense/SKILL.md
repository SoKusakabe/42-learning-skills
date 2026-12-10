---
name: 42-defense
description: Use when a 42 student prepares for a peer evaluation (defense). "guide" builds a defense guide from the subject and evaluation sheet (requirement map, likely questions, live-modification drills); "quiz" runs an oral-exam practice, one question at a time.
license: MIT
metadata:
  project: 42-learning-skills
---

# Prepare for the evaluation

**Input:** the user's request after the skill name — `guide` (default) or `quiz`,
and the project name.

## Shared rules (all 42 skills)

- Follow the 42 Learning Policy: `~/.42-learning/learning-policy.md` (installed by
  `install.sh`), or `../../policy/learning-policy.md` relative to this file. If
  neither can be read, these essentials still apply: **no solution code in
  learning mode; three-part bug reports and always name what is good; run it
  before you claim it; answer in the learner's language.**
- Before starting, read `~/.42-learning/config.md` and the `## all` and
  `## 42-defense` sections of `~/.42-learning/lessons.md` if they exist, and apply
  them (they never override the policy's protected core).
- When finished, follow **Record lessons** at the end of this file.

## guide: build a defense guide

Sources: the subject's submission and evaluation chapters, the evaluation sheet
(ask the learner to paste it if available), the learning log, and the learner's
own code.

| Section | Content |
|---|---|
| Requirements | Quote the subject and evaluation sheet; map each requirement to the guide section that covers it |
| Map | The whole project and the role of each exercise (Mermaid — the guide is Markdown) |
| Likely questions | Mostly "why did you write it this way?". Key points only |
| Live-modification drills | Add a feature, change a behavior, feed an input that must error. Steps to try it **on a copy, without touching the submission**, and the result |
| Evaluation sheet checklist | As a checklist |
| Self-check | Questions with hidden answers |
| In my own words | **Blank fields.** Do not write the answers |
| Evaluation-day run-through | From preparation (setting up the environment, confirming it matches the submission) to cleanup (restoring the original state, confirming originals are intact). **Rehearse it once** — environment problems (for example a VM that cannot be registered twice) often appear only in a rehearsal |
| Quiz log | Appended after each quiz (see quiz step 5) |

**Glossary for evaluators** (when asked, or when the project is term-heavy): a
separate document (for example `docs/learning/<project>_concepts_for_review.md`)
that explains terms and mechanisms from the basics, in the order of the
evaluation sheet. It must stand alone — no "see the other document". End with an
index giving each term's pronunciation and origin.

Location: next to the learning log (for example `docs/learning/<project>_defense_guide.md`).

## quiz: oral-exam practice

1. Ask likely evaluation questions **one at a time**. Do not show the answer first.
2. After each answer: what was good, what was missing, and a more precise wording.
   Run an experiment if needed.
3. Keep track of mistakes and hesitations; return them at the end as a review list.
4. Mix in the **naive questions evaluators ask outside the sheet** (for example
   "what does this colon in the signature mean?", "why is this in an `else`?").
5. Afterwards, append to the guide's quiz log: date, notes per question (summary of
   the learner's answer, what was good, what was missing), and the review list.
   From the second session on, start with last time's review points, asked
   differently.

## Rules

- The goal is that the learner can explain their own code **in their own words**.
  Never produce text to memorize — give key points and reasons.
- Never modify the project's code.

## Record lessons

If, during this session, the learner corrected you, or a question type turned out
especially useful or useless, tell the learner in one line and — unless they
decline — append it to `~/.42-learning/lessons.md` under `## 42-defense` (or
`## all`):

```
- [YYYY-MM-DD] (x1) Situation: <what happened> → Next time: <what to do>
```

If an equivalent entry exists, increase its count instead of adding a new one.
When a count reaches 2 or more, mention once that `42-improve` can turn it into a
permanent change to the skill.
