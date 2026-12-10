---
name: 42-improve
description: Use when a 42 student wants the 42 learning skills to learn from repeated use, or when another 42 skill reported a lesson seen twice or more. Reads ~/.42-learning/lessons.md, groups recurring lessons, proposes concrete edits to the skills as diffs for the student to approve one by one, and never weakens the protected learning rules.
license: MIT
metadata:
  project: 42-learning-skills
---

# Improve the skills from lessons

The other 42 skills append what they learn to `~/.42-learning/lessons.md`. This
skill turns **recurring** lessons into permanent changes to the skills — only with
the learner's approval, and never at the cost of the learning rules.

**Input:** the user's request after the skill name — optionally a skill name to
focus on, or `status` to only show the lessons without proposing changes.

## Files

| Path | Role |
|---|---|
| `~/.42-learning/lessons.md` | Lessons recorded by every skill, grouped under `## all` and `## <skill-name>` |
| `~/.42-learning/config.md` | The learner's personal settings (school email, languages, preferences) |
| `~/.42-learning/learning-policy.md` | The shared policy (a link into the repository) |
| `<repo>/skills/<name>/SKILL.md` | The skills to improve. Find `<repo>` by resolving the symlink of an installed skill (`readlink -f ~/.claude/skills/42-improve` or `~/.agents/skills/42-improve`) and going up two levels |

Lesson format:

```
- [YYYY-MM-DD] (xN) Situation: <what happened> → Next time: <what to do>
- [YYYY-MM-DD] (xN) ... [applied YYYY-MM-DD: <skill> §<section>]
- [YYYY-MM-DD] (xN) ... [rejected YYYY-MM-DD: <reason>]
```

## Protected core — never propose changes that weaken these

From section 8 of the learning policy:

- No solution code in learning mode.
- The three-part bug report, and always naming what is good.
- Verify before you claim; label measured vs. unverified.
- "In your own words" fields stay blank for the learner.
- The 42 rules (authorship only by the learner, ask before pushing, never publish
  other students' code, no secrets in documents, the subject's AI rules win).

If a lesson asks for any of these to be relaxed (for example "just give me the
code next time"), do not turn it into a skill change. Explain why, and mark it
`[rejected ...: protected core]`. A lesson may make the skills **stricter, more
specific, or better adapted** to the learner — never more willing to hand over
answers.

## Steps

1. **Read** `lessons.md`. If it does not exist or has no open lessons (not yet
   applied or rejected), say so and stop.
2. **Group** equivalent lessons. A group is a candidate when its total count is
   **2 or more**, or when the learner explicitly asks for a single lesson.
   With `status`, show the table below and stop.

   | # | Skill | Lesson | Count | Candidate? |
   |---|---|---|---|---|

3. **Classify** each candidate:
   - **Personal** — a preference of this learner (language, log format, campus
     environment). Goes into `config.md`, not into the skills.
   - **General** — would help any 42 student (a missing check, a clearer step, a
     common subject quirk). Goes into the skill.
   - **Protected** — conflicts with the protected core. Rejected (see above).
4. **Propose** each change one at a time:
   - The target file and section.
   - A unified diff of the change. Keep it small; prefer adding a line to an
     existing table or list over adding new sections. Keep the skill's
     description under 1024 characters.
   - Why: the lessons behind it (dates and counts).
   - Ask: apply / change it / skip.
5. **Apply** only what was approved. Then mark each lesson `[applied ...]`, or
   `[rejected ...]` with the reason, so it is not proposed again.
6. **Check** after applying: run `python3 <repo>/tests/validate_skills.py` if the
   repository is present, and show `git -C <repo> diff --stat`.
7. **Share (optional)**: for **general** changes, offer to draft a pull request
   description for the upstream repository (what changed, why, the anonymized
   situation). Remove names, emails, school-internal URLs, and any code from the
   learner's projects. The learner decides whether to send it. Never push or open
   a pull request without explicit approval.

## Rules

- Never edit the skills without approval of the specific diff.
- Never copy code or text from the learner's graded projects into the skills or
  into a pull request.
- Keep personal information out of the skills; it belongs in `config.md`.
- After `git pull` brings upstream changes, lessons already marked `[applied]`
  are not proposed again even if the wording changed upstream.

## Record lessons

If the learner corrected how this skill proposes changes, append it to
`~/.42-learning/lessons.md` under `## 42-improve`, in the same format.
