#!/usr/bin/env bash
# Run install.sh against a throwaway HOME and check the result.
set -euo pipefail
REPO="$(cd "$(dirname "$0")/.." && pwd -P)"
FAKE="$(mktemp -d)"
trap 'rm -rf "$FAKE"' EXIT
fail() { echo "FAIL: $*"; exit 1; }

# A pre-existing real folder must survive.
mkdir -p "$FAKE/.claude/skills/42-explain"
echo keep > "$FAKE/.claude/skills/42-explain/SKILL.md"

HOME="$FAKE" "$REPO/install.sh" --tool all >/dev/null 2>&1
HOME="$FAKE" "$REPO/install.sh" --tool all >/dev/null 2>&1   # idempotent

for dir in .claude/skills .agents/skills .cursor/skills; do
    for s in "$REPO"/skills/*/; do
        n="$(basename "$s")"
        [ "$dir/$n" = ".claude/skills/42-explain" ] && continue
        [ -L "$FAKE/$dir/$n" ] || fail "$dir/$n is not a link"
        [ -f "$FAKE/$dir/$n/SKILL.md" ] || fail "$dir/$n/SKILL.md unreadable"
    done
done
[ "$(cat "$FAKE/.claude/skills/42-explain/SKILL.md")" = keep ] || fail "existing folder was overwritten"
[ -f "$FAKE/.42-learning/learning-policy.md" ] || fail "policy link missing"
[ -f "$FAKE/.42-learning/config.md" ] || fail "config.md missing"

echo "custom" >> "$FAKE/.42-learning/lessons.md"
HOME="$FAKE" "$REPO/install.sh" >/dev/null 2>&1
grep -q custom "$FAKE/.42-learning/lessons.md" || fail "lessons.md was overwritten"

HOME="$FAKE" "$REPO/install.sh" --tool all --uninstall >/dev/null 2>&1
[ -e "$FAKE/.agents/skills/42-start" ] && fail "uninstall left a link"
[ -d "$FAKE/.claude/skills/42-explain" ] || fail "uninstall removed a foreign folder"
grep -q custom "$FAKE/.42-learning/lessons.md" || fail "uninstall removed lessons"

echo "install test passed"
