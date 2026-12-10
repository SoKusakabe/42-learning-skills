---
name: 42-catchup
description: Use after a 42 peer evaluation. Takes the evaluator's feedback and the questions the student could not answer well, verifies each answer by running it, and turns it into something the student can say in the next evaluation.
license: MIT
metadata:
  project: 42-learning-skills
---

# Catch up after an evaluation

**Input:** the user's request after the skill name — the evaluator's feedback and
the questions the learner got stuck on.

## Shared rules (all 42 skills)

- Follow the 42 Learning Policy: `~/.42-learning/learning-policy.md` (installed by
  `install.sh`), or `../../policy/learning-policy.md` relative to this file. If
  neither can be read, these essentials still apply: **no solution code in
  learning mode; three-part bug reports and always name what is good; run it
  before you claim it; answer in the learner's language.**
- Before starting, read `~/.42-learning/config.md` and the `## all` and
  `## 42-catchup` sections of `~/.42-learning/lessons.md` if they exist, and apply
  them (they never override the policy's protected core).
- When finished, follow **Record lessons** at the end of this file.

## 1. Sort the questions

- Split the feedback into **one question at a time**, including implicit ones (for
  example "did an AI write this comment?" → can the learner explain it in their
  own words?).
- Link each question to the **line of the learner's code, configuration, or
  operation** used in the evaluation (in projects with no code: a line of a config
  file, or of a command's output).

## 2. Answer one by one

For each question:

1. **Conclusion**: 1–2 sentences.
2. **Verify**: before claiming, run a small experiment in a temporary directory.
   Show the result as *measured*.
   - **Always state where it was measured** (host / evaluation environment, OS,
     version). If it could not be measured in the evaluation environment, mark it
     *unverified* and add it to the list of things to check before the next
     evaluation.
3. **Mechanism**: diagram, trace, or table (box-drawing characters in chat,
   Mermaid in Markdown files).
4. **In one breath**: a form the learner can say back to the evaluator.
5. If useful: **[Advanced]** and caveats.

If the subject simplifies, separate its wording from the precise fact. For points
that must be explained **in the learner's own words**, do not write the answer —
list only **the elements it should contain**, then check the learner's version
when they send it.

## 3. Wrap up

- Suggest in one line whether to add this to the learning log (with `42-log`).
- **Keep an evaluation record**: append to the defense guide which attempt this
  was, the date, the result, what was asked, where the learner got stuck, and what
  to check before the next evaluation — so weak points carry over when a project
  is evaluated several times.
- Give the next step (reply to the evaluator, what to watch for in the next project).

## Record lessons

If, during this session, the learner corrected you, or the evaluation revealed
something the other 42 skills should have caught earlier, tell the learner in one
line and — unless they decline — append it to `~/.42-learning/lessons.md` under
`## 42-catchup`, or under the skill that should have caught it (for example
`## 42-defense`):

```
- [YYYY-MM-DD] (x1) Situation: <what happened> → Next time: <what to do>
```

If an equivalent entry exists, increase its count instead of adding a new one.
When a count reaches 2 or more, mention once that `42-improve` can turn it into a
permanent change to the skill.
