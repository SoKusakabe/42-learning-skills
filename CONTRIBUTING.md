# Contributing

Thank you for helping other 42 students learn. Issues and pull requests may be
written in English or Japanese; the skills themselves stay in English.

## What makes a good contribution

- **A lesson from real use** that would help any 42 student: a missing check in
  `42-review`, a subject quirk `42-start` should warn about, a clearer step.
  `42-improve` can draft the pull request description for you.
- **Support for another assistant**: an install location, a note about how it
  invokes skills — ideally tested with that assistant.
- **Fixes** to wording, the PDF helper, the installer, or the tests.

## What we will not accept

- Changes that weaken the **protected core** of the
  [learning policy](policy/learning-policy.md#8-protected-core): solution code in
  learning mode, skipping verification, filling in "your own words" answers, AI
  attribution in submission commits.
- **Solutions, or code from graded 42 projects** — yours or anyone else's — even as
  examples. Examples must use a topic different from any exercise.
- Personal data: logins, emails, campus-internal links or tools.

## Checklist

```bash
python3 tests/validate_skills.py   # format, name rules, forbidden words
bash tests/test_install.sh         # installer in a throwaway HOME
```

- Keep each `SKILL.md` self-contained: the "Shared rules" and "Record lessons"
  blocks are repeated on purpose, so a skill works even when copied alone.
- Use only standard Agent Skills frontmatter keys (`name`, `description`,
  `license`, `metadata`, ...). `name` must equal the folder name.
- Write instructions in assistant-neutral terms ("read the file", "a temporary
  directory"), not one product's tool names.
- Mention which assistants you tested with in the pull request.

To catch your own personal data before pushing, list it (login, email, campus) one
per line in `~/.42-learning/private-words.txt`; `validate_skills.py` will flag it.
That file stays outside the repository.
