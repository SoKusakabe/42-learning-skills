---
name: 42-start
description: Use when a 42 student starts a new project or a new exercise in a module. Reads the subject (including text inside images), optionally makes a study translation in the learner's language, explains what is being built, the new concepts, the constraints and submission rules, and checks the submission repository setup. Never writes solution code.
license: MIT
metadata:
  project: 42-learning-skills
---

# Start a 42 project

**Input:** the user's request after the skill name — a path to the subject, or the
project / exercise name. If empty, ask which project or exercise.

## Shared rules (all 42 skills)

- Follow the 42 Learning Policy: `~/.42-learning/learning-policy.md` (installed by
  `install.sh`), or `../../policy/learning-policy.md` relative to this file. If
  neither can be read, these essentials still apply: **no solution code in
  learning mode; three-part bug reports and always name what is good; run it
  before you claim it; answer in the learner's language.**
- Before starting, read `~/.42-learning/config.md` and the `## all` and
  `## 42-start` sections of `~/.42-learning/lessons.md` if they exist, and apply
  them (they never override the policy's protected core).
- When finished, follow **Record lessons** at the end of this file.

Work in **learning mode**: do not show implementation steps or the shape of the answer.

## 1. Read the subject

### 1-1. Look for an existing translation

If a translated study copy (`<lang>.subject.md`) already sits next to the
subject, use it as the main reference — but the original wins wherever they
disagree. Skip 1-2 and 1-3.

### 1-2. Extract text and images from the PDF

- Use whatever PDF reader the assistant has (a built-in file reader, `pdftotext`, ...).
- If none works (no poppler or pypdf, and installing packages is not allowed), use
  the standard-library helper in this skill's directory. Write its output to a
  temporary directory **outside** the learner's repository:

  ```
  python3 -I <this-skill-dir>/scripts/pdf_extract.py <subject.pdf> <tmp-dir>/subject
  ```

  - `text.txt`: page text. Ligatures (fi / fl) may come out as other symbols; fix them from context.
  - `img/`: images found in the PDF. **Open every one and look at it.** Subjects
    sometimes put requirements *only* in images — partition layouts, expected
    output, commands used during evaluation. Cover art and decorations can be
    skipped once recognized.
- If parts are still unreadable, tell the learner which page and where, and ask
  them to check the original PDF.

### 1-3. Make a study translation (optional)

Ask whether the learner wants a study copy in their language. If English is
comfortable for them, skip this step.

- File: `<lang>.subject.md` (for example `ja.subject.md`, `fr.subject.md`) in the
  same folder as the original PDF — **never inside the submission repository**.
- How to write it:
  - At the top: the original file name and version, and a note that this is a
    study copy and **the original is the reference for evaluation**.
  - **Keep the original chapter structure and numbering**, and add the original
    page numbers to the table of contents, so it is easy to cross-check during
    review and defense.
  - Do not translate word for word; **restate every requirement** without loss.
    Keep numbers, paths, file names, commands, function names, and example output
    **exactly as in the original**. Put lists of requirements in tables.
  - Keep warnings and info boxes as `> ⚠` / `> ℹ`.
  - Transcribe **text inside images** (command output, tables, labels) into a
    code block marked `[image]`. Images that are not requirements (memes) get a
    one-line description.
  - Summarize long explanation-only chapters (such as the AI chapter) as bullets.
  - Added flow diagrams use **Mermaid** (it is a Markdown file). Transcribed images
    stay as code blocks, matching the original.
  - Mark anything you notice that is not in the original — contradictions between
    chapters, examples that assume an older version — with
    `> 📝 Study note (not in the original)`.
- Report the file path and what was transcribed from images (count and pages).

### 1-4. Collect the key points

From the subject (and the translation), with **original chapter numbers**: what
to build / requirements per exercise / authorized functions or modules /
forbidden things / language and version / coding standard (Norm, flake8, mypy,
...) / Files to Submit / example output / instructions about evaluation (AI
chapter, submission chapter).

## 2. Explain the big picture

1. **What you will build**: one paragraph, with a diagram if useful (box-drawing
   characters in chat, never Mermaid in chat). Include "after this project you
   will be able to ...".
2. **Exercises**: a table (exercise / what it builds / new concepts / files to submit).
3. **Constraints**: a table of authorized items, forbidden items, standards, and
   versions. Warn early about **behavior that changes between versions** (new
   syntax, deprecated APIs).
4. **New concepts**: name + one-line description only. Details go to `42-explain`.
5. **Links to earlier projects**: what the learner already built or learned that
   applies here.
6. **Questions to think about** before writing code: 2–3.

## 3. Check the submission repository (task mode; explain briefly what you ran)

- [ ] **Before the first commit**, the school email is set for this repository only:
      `git config user.email "<school_email from config.md>"`. Never `--global`.
      If `config.md` has no `school_email`, ask the learner and offer to save it.
      Forgetting this means rewriting the whole history later.
- [ ] Check what the subject and evaluation rules accept besides *Files to
      Submit* (for example a root `.gitignore`). Exclude caches, lock files, and
      tools with `.git/info/exclude`.
- [ ] No `Co-Authored-By` or AI trailer in commits.
- [ ] The school's SSH keys stay off personal machines. The learner pushes from
      the school environment.
- [ ] Other students' code (fetched for peer review) is never published.

If asked to create empty files or a skeleton, do so and explain what and why —
but never the implementation.

### 3-1. Project instruction file (task mode)

If the project folder (outside the submission repository) has no instruction
file for the assistant in use (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, ...),
offer to create one after the learner agrees. Put only rules that hold for the
whole project (progress belongs in notes).

| Section | Content |
|---|---|
| Cannot be undone if broken | **At the top.** For example an original disk image whose checksum is submitted, or already-graded commits. Confirm before any operation that touches them. |
| Locations | subject, translation, submission repository, learning log, scratch files |
| Documents | learning log, defense guide, plans — and the role of each |
| Project-specific rules | handling of secrets, names used for practice |

## 4. Wrap up

Give the **next step**, for example "check the concepts of ex00 with `42-explain`"
or "record this with `42-log`".

## Record lessons

If, during this session, the learner corrected you, a prediction turned out wrong,
or you found something this skill should have told you (a subject quirk, a missed
image requirement), tell the learner in one line and — unless they decline —
append it to `~/.42-learning/lessons.md` under `## 42-start` (or `## all`):

```
- [YYYY-MM-DD] (x1) Situation: <what happened> → Next time: <what to do>
```

If an equivalent entry exists, increase its count instead of adding a new one.
When a count reaches 2 or more, mention once that `42-improve` can turn it into a
permanent change to the skill.
