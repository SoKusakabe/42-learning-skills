# 42 Learning Skills

**English** · [日本語](README.ja.md)

A set of [Agent Skills](https://agentskills.io) that turn your AI coding assistant
into a **tutor for 42 projects — not a solution generator.**

At 42 you must be able to write, explain, and defend every line you submit, in
front of a peer evaluator. An assistant that writes your code for you takes away
exactly what the school is built on. These skills make the assistant do the
opposite: explain concepts, ask questions, review **your** code, and help you
prepare to explain it in your own words.

Works with **Claude Code, OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor**, and
any other assistant that reads `SKILL.md` files. The skills are written in
English and answer in **your** language.

> **No solutions inside.** This repository contains no code from any 42
> project, and the skills will not write it for you.
>
> Unofficial. Not affiliated with or endorsed by 42 or any 42 campus. Your
> subject's rules about AI always take precedence over these skills.

## What the assistant will and won't do

| ✅ Will | ❌ Won't (in learning mode) |
|---|---|
| Explain concepts with examples from a *different* topic | Write the implementation of your exercise |
| Run small experiments before claiming how something behaves | Give pseudo-code close enough to copy |
| Review your code: what is good, then **where / why / a hint** for each problem | Fix your code for you |
| Run norminette, flake8, mypy, valgrind, diffs against the expected output | Fill in "explain in your own words" answers |
| Quiz you before an evaluation, one question at a time | Push or publish anything without asking |
| Do chores outside the graded work (git setup, tooling), explaining each command | Add AI co-author lines to your commits |

The full rules are in [policy/learning-policy.md](policy/learning-policy.md).

## The skills

| Skill | When to use it |
|---|---|
| `42-start` | Starting a project or exercise: reads the subject (including text in images), optional study translation, big picture, new concepts, constraints, repository setup |
| `42-explain` | Understanding a concept, syntax, or library: verified examples, diagrams, traces, sources |
| `42-review` | Checking code (or configuration) you wrote: real checks, what is good, three-part findings |
| `42-log` | Keeping a learning log: concepts, design decisions, traps, verification, evaluation Q&A |
| `42-defense` | Preparing for an evaluation: `guide` builds a defense guide, `quiz` drills you orally |
| `42-catchup` | After an evaluation: verify and digest the evaluator's feedback |
| `42-submit` | Final checks before pushing to the submission repository (only when you call it) |
| `42-improve` | Turn lessons from repeated use into improvements to the skills (see below) |

How you invoke a skill depends on the assistant: in Claude Code type
`/42-explain ...`; elsewhere, list the skills with `/skills` and call one as your
assistant's documentation describes. In every assistant you can also just say
what you want ("explain pointers to me") and the matching skill is picked up.

## Install

Requirements: `git`, `bash`, and Python 3 (for the PDF helper and tests).
On Windows, use WSL.

There are two ways to install. Both end in the same state.

### Option 1: Run the commands yourself

```bash
git clone https://github.com/SoKusakabe/42-learning-skills.git ~/42-learning-skills
~/42-learning-skills/install.sh --dry-run   # see what will change
~/42-learning-skills/install.sh
```

Then fill in `~/.42-learning/config.md` (see [After installing](#after-installing)).

### Option 2: Ask your AI assistant

This needs an assistant that can run commands on your computer (Claude Code,
Codex, Gemini CLI, GitHub Copilot CLI, Cursor's agent, ...). A chat-only assistant
in a web browser cannot install anything — use Option 1 instead.

Copy this prompt into your assistant. You can add a line in your own language;
the assistant will then talk to you in it.

```text
Install the 42 Learning Skills for me: https://github.com/SoKusakabe/42-learning-skills

1. Clone the repository to ~/42-learning-skills. If it already exists, run `git pull` there instead.
2. Before running anything, read README.md and install.sh, and tell me in a few lines what the installer will change on my computer.
3. Run `~/42-learning-skills/install.sh --dry-run`, show me the result, and ask which assistants to install for (default: claude + agents). Then run it with the options I choose. Never delete or overwrite an existing folder: if a line says SKIPPED, tell me why and ask me what to do.
4. Help me fill in ~/.42-learning/config.md: ask me for my school email, the language you should answer in, and whether I want a translated study copy of each subject. Write only what I tell you.
5. Ask whether to add templates/instructions-snippet.md to your global instruction file. If I say yes, show me the file and where you will add it, then append it without removing anything.
6. Check that the skills are visible (for example with /skills, or by listing the skill folders), and tell me how to call a skill in this assistant.

Rules: explain each command before you run it, never use sudo, and never push or publish anything.
```

The assistant should show you its plan and the `--dry-run` output before it
changes anything. If it does not, stop it and use Option 1.

### What the installer does

`install.sh` creates **symlinks**, so `git pull` updates every assistant at once.
It never overwrites an existing folder with the same name.

| Option | Folder | Read by |
|---|---|---|
| `--tool claude` (default) | `~/.claude/skills` | Claude Code |
| `--tool agents` (default) | `~/.agents/skills` | OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor |
| `--tool cursor` | `~/.cursor/skills` | Cursor versions that ignore `~/.agents/skills` |
| `--tool all` | all of the above | |

Other options: `--dry-run`, `--uninstall` (removes only the links; your lessons
and settings stay).

### After installing

Notes per assistant:

- **Gemini CLI**: Agent Skills may need to be enabled in settings. Check with `/skills` or `gemini skills list`.
- **GitHub Copilot CLI**: run `/skills reload` in a running session.
- **Codex**: check with `/skills`.
- **Other assistants** without skill support: paste the content of a `SKILL.md`
  into the chat, or use the policy as a custom instruction.

The installer also creates `~/.42-learning/`:

| File | Purpose |
|---|---|
| `config.md` | Your settings: school email (for `git config` in submission repos), answer language, preferences. **Fill this in.** |
| `lessons.md` | What the skills learned from working with you |
| `learning-policy.md` | Link to the shared policy |

### Global instructions (recommended)

Skills load only when a task matches them. To keep the learning policy active in
every conversation, paste [templates/instructions-snippet.md](templates/instructions-snippet.md)
into your assistant's global instruction file (Option 2 offers to do this for you):

| Assistant | File |
|---|---|
| Claude Code | `~/.claude/CLAUDE.md` |
| OpenAI Codex | `~/.codex/AGENTS.md` |
| Gemini CLI | `~/.gemini/GEMINI.md` |
| GitHub Copilot / Cursor | user-level custom instructions / rules in the settings |

## Self-improvement: the skills learn from you

```
use a skill ──► you correct it, or a prediction turns out wrong
                      │
                      ▼
        one line appended to ~/.42-learning/lessons.md
                      │   (the same lesson seen twice?)
                      ▼
   42-improve ──► proposes a small diff to the skill
                      │   you approve each one
                      ▼
        skill updated in your clone (visible in git diff)
                      │   useful for everyone?
                      ▼
        optional pull request to this repository
```

- Every skill reads your lessons before it starts, so a correction applies from
  the next session on.
- Personal preferences go to `config.md`; general improvements go into the skills.
- **The learning rules cannot be weakened.** "No solution code", the three-part
  review, "verify before you claim", and the 42 rules are protected —
  `42-improve` will not propose changes that relax them.

## Contributing

Improvements from real use are welcome — see [CONTRIBUTING.md](CONTRIBUTING.md).
Never include code from graded projects or anyone's personal data.

## License

[MIT](LICENSE)
