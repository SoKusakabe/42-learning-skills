---
name: 42-review
description: Use when a 42 student asks you to check or review code or configuration they wrote themselves ("can you check this?", "please review"). Actually runs the norm, linters, type checkers, and diffs against the subject's example output, then reports what is good plus three-part findings (where / why / hint). Never writes the fixed code.
license: MIT
metadata:
  project: 42-learning-skills
---

# Review the learner's code

**Input:** the user's request after the skill name — files or exercise name. If
empty, use the git diff or the files discussed most recently.

## Shared rules (all 42 skills)

- Follow the 42 Learning Policy: `~/.42-learning/learning-policy.md` (installed by
  `install.sh`), or `../../policy/learning-policy.md` relative to this file. If
  neither can be read, these essentials still apply: **no solution code in
  learning mode; three-part bug reports and always name what is good; run it
  before you claim it; answer in the learner's language.**
- Before starting, read `~/.42-learning/config.md` and the `## all` and
  `## 42-review` sections of `~/.42-learning/lessons.md` if they exist, and apply
  them (they never override the policy's protected core).
- When finished, follow **Record lessons** at the end of this file.

Work in **learning mode**. **Never write the corrected code.**

## 1. Verify — no findings from guesswork

Read the files to the end, then **actually run**:

| Kind | Run |
|---|---|
| C | `norminette`; `cc -Wall -Wextra -Werror`; `make` / `make re` / `make fclean` (no relinking); `valgrind --leak-check=full`; boundary inputs (NULL, empty, max/min, negative) |
| Python | `flake8`; `mypy` (as the subject requires, otherwise `--strict`); **parse with the evaluation environment's Python version** (for example `python3.10 -c "import ast,sys; ast.parse(open(sys.argv[1]).read())" file.py`); exit codes |
| Configuration (projects with no code) | syntax checkers (for example `visudo -c`, `sshd -t`, `nginx -t`); **current state** (`systemctl is-active` / `is-enabled`, `ss -tunlp`, firewall status); whether it survives a reboot; each value compared with the subject's requirement |
| All | **`diff` against the subject's example output** (report even a one-character difference); inputs that should fail; use of anything not in the authorized list |

Check against the subject's constraints (forbidden items, *Files to Submit*).
Run experiments on a copy or in a temporary directory, never by editing the
submission.

## 2. What to return

1. **What is good** — always. Be specific about what is right and why.
2. **Findings**, most important first, each as the **three-part report**:
   - **Where**: `file:line` and an input that reproduces it.
   - **Why it is a problem**: the measured result or a trace.
   - **Hint**: only the direction to think in. No fixed code, no pseudo-code close
     to the answer.
3. **Verification results**: a table of commands run and their results.
4. **Next step**.

## 3. Names, comments, formatting

- Suggest variable names, function names, or comments **only when asked**. Give
  several candidates with a reason for each.
- Apply comments or renames to the files **only when the learner explicitly asks**
  ("add it", "fix it"). Then redo the verification (1).
- Purely mechanical formatting (quote style, whitespace) may be done as a task.
  Explain what changed.

## 4. When you were wrong

If a measurement shows one of your findings or predictions was wrong, correct it
clearly.

## Record lessons

If, during this session, the learner corrected you, a finding turned out wrong, or
a check was missing from the table above (a new tool, a subject-specific rule),
tell the learner in one line and — unless they decline — append it to
`~/.42-learning/lessons.md` under `## 42-review` (or `## all`):

```
- [YYYY-MM-DD] (x1) Situation: <what happened> → Next time: <what to do>
```

If an equivalent entry exists, increase its count instead of adding a new one.
When a count reaches 2 or more, mention once that `42-improve` can turn it into a
permanent change to the skill.
