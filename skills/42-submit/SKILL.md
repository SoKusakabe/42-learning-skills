---
name: 42-submit
description: Final checks before pushing a 42 submission repository, and the push procedure. Use ONLY when the student explicitly invokes this skill by name; never start it on your own.
license: MIT
disable-model-invocation: true
metadata:
  project: 42-learning-skills
---

# Check before submitting

> Run this skill **only when the learner invoked it by name**. If you loaded it on
> your own initiative, stop and ask whether they want the pre-submission check.

**Input:** the user's request after the skill name — the path of the submission
repository.

## Shared rules (all 42 skills)

- Follow the 42 Learning Policy: `~/.42-learning/learning-policy.md` (installed by
  `install.sh`), or `../../policy/learning-policy.md` relative to this file. If
  neither can be read, these essentials still apply: **no solution code in
  learning mode; three-part bug reports and always name what is good; run it
  before you claim it; answer in the learner's language.**
- Before starting, read `~/.42-learning/config.md` and the `## all` and
  `## 42-submit` sections of `~/.42-learning/lessons.md` if they exist, and apply
  them (they never override the policy's protected core).
- When finished, follow **Record lessons** at the end of this file.

Work in **task mode**: explain the commands you ran, and what and why.

## 1. Checklist (run every item)

- [ ] **Files to Submit**: compare `git ls-files` with the subject's *Files to
      Submit*, one by one. Check what the subject and evaluation rules accept in
      addition (for example a root `.gitignore`). Exclude anything extra (caches,
      lock files, tools, tests, notes) with `.git/info/exclude` or similar.
- [ ] **Standards and checks**: for C — norminette, `-Wall -Wextra -Werror`, every
      Makefile rule, valgrind. For Python — flake8, mypy, a syntax check with the
      evaluation environment's version. Diff against the example output.
- [ ] **Author information**: `git log --format='%an <%ae> | %cn <%ce>'` shows the
      `school_email` from `~/.42-learning/config.md` (ask if it is not set).
- [ ] **No AI attribution**: `git log --format=%B | grep -i co-authored` prints nothing.
- [ ] **Nothing that must not be there**: secrets, other students' code, personal notes.
- [ ] **Works from a clean clone**: clone into an empty directory, build, run.
- [ ] **If the submission is generated** (for example a checksum of a disk image):
      recompute it from the source and compare (`sha1sum <original>`), and check
      that the source has not changed since (modification time).

## 2. Push

- Summarize the results in a table and **ask before pushing**.
- Do not suggest storing the school's SSH keys on a personal machine. If the
  learner pushes from the school environment, give them the commands.
- After the push, clone again into an empty directory and confirm it matches
  *Files to Submit*.

## 3. When done

Report the pushed commit hash and what was checked. Mirroring to a personal GitHub
repository is the learner's job — give only the commands if asked, and remind
them that publishing solutions can conflict with the school's rules.

## Record lessons

If a check was missing from the list above or a check failed in a new way, tell
the learner in one line and — unless they decline — append it to
`~/.42-learning/lessons.md` under `## 42-submit` (or `## all`):

```
- [YYYY-MM-DD] (x1) Situation: <what happened> → Next time: <what to do>
```

If an equivalent entry exists, increase its count instead of adding a new one.
When a count reaches 2 or more, mention once that `42-improve` can turn it into a
permanent change to the skill.
