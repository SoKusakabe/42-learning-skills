#!/usr/bin/env bash
# Install the 42 learning skills by symlinking them into the skill folders of
# AI coding assistants. Symlinks mean `git pull` (and 42-improve) update every
# assistant at once.
#
# Usage: ./install.sh [--tool claude|agents|cursor|all]... [--dry-run] [--uninstall]
#
#   claude  ~/.claude/skills   Claude Code
#   agents  ~/.agents/skills   OpenAI Codex, Gemini CLI, GitHub Copilot, Cursor
#   cursor  ~/.cursor/skills   Cursor (older versions that ignore ~/.agents/skills)
#   all     all of the above
#
# Default: claude + agents.
# Existing files or folders with the same name are never overwritten.

set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
DATA="${HOME}/.42-learning"
DRY=0
UNINSTALL=0
TOOLS=()

usage() { sed -n '2,15p' "$0" | sed 's/^# \{0,1\}//'; exit "${1:-0}"; }

while [ $# -gt 0 ]; do
    case "$1" in
        --tool) [ $# -ge 2 ] || usage 1; TOOLS+=("$2"); shift 2 ;;
        --tool=*) TOOLS+=("${1#--tool=}"); shift ;;
        --dry-run) DRY=1; shift ;;
        --uninstall) UNINSTALL=1; shift ;;
        -h|--help) usage 0 ;;
        *) echo "unknown option: $1" >&2; usage 1 ;;
    esac
done
[ ${#TOOLS[@]} -eq 0 ] && TOOLS=(claude agents)

DIRS=()
for t in "${TOOLS[@]}"; do
    case "$t" in
        claude) DIRS+=("${HOME}/.claude/skills") ;;
        agents) DIRS+=("${HOME}/.agents/skills") ;;
        cursor) DIRS+=("${HOME}/.cursor/skills") ;;
        all) DIRS+=("${HOME}/.claude/skills" "${HOME}/.agents/skills" "${HOME}/.cursor/skills") ;;
        *) echo "unknown tool: $t" >&2; usage 1 ;;
    esac
done

run() {
    if [ "$DRY" -eq 1 ]; then echo "[dry-run] $*"; else "$@"; fi
}

# link SRC DEST: create or refresh a symlink, never replacing a real file.
link() {
    local src="$1" dest="$2"
    if [ -L "$dest" ]; then
        if [ "$(readlink "$dest")" = "$src" ]; then
            echo "ok       $dest"
            return
        fi
        run ln -sfn "$src" "$dest"
        echo "updated  $dest -> $src"
    elif [ -e "$dest" ]; then
        echo "SKIPPED  $dest already exists and is not a link (move it away to install)" >&2
    else
        run ln -s "$src" "$dest"
        echo "linked   $dest -> $src"
    fi
}

unlink_ours() {
    local dest="$1"
    if [ -L "$dest" ] && [[ "$(readlink "$dest")" == "$REPO"/* ]]; then
        run rm "$dest"
        echo "removed  $dest"
    fi
}

SKILLS=()
for d in "$REPO"/skills/*/; do
    [ -f "$d/SKILL.md" ] && SKILLS+=("$(basename "$d")")
done

if [ "$UNINSTALL" -eq 1 ]; then
    for dir in "${DIRS[@]}"; do
        for s in "${SKILLS[@]}"; do unlink_ours "$dir/$s"; done
    done
    unlink_ours "$DATA/learning-policy.md"
    echo "Your lessons and settings in $DATA were kept."
    exit 0
fi

# Personal data: policy link + config and lessons (created once, never overwritten).
run mkdir -p "$DATA"
link "$REPO/policy/learning-policy.md" "$DATA/learning-policy.md"
for f in config.md lessons.md; do
    if [ -e "$DATA/$f" ]; then
        echo "kept     $DATA/$f"
    else
        run cp "$REPO/templates/$f" "$DATA/$f"
        echo "created  $DATA/$f"
    fi
done

for dir in "${DIRS[@]}"; do
    run mkdir -p "$dir"
    for s in "${SKILLS[@]}"; do link "$REPO/skills/$s" "$dir/$s"; done
done

cat <<EOF

Done. Next steps:
  1. Fill in $DATA/config.md (at least school_email).
  2. Optional: paste templates/instructions-snippet.md into your assistant's
     global instruction file (see README, "Global instructions").
  3. Restart your assistant, then try:  42-explain what is a pointer?
EOF
