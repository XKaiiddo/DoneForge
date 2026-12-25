#!/usr/bin/env bash
# Install DoneForge into common coding-agent skill folders.
set -e
SRC="$(cd "$(dirname "$0")/.." && pwd)"
installed=0
for dir in "$HOME/.claude/skills" "$HOME/.config/opencode/skills" \
           "$HOME/.codex/skills" "$HOME/.cursor/skills" "$HOME/.agents/skills"; do
  parent="$(dirname "$dir")"
  if [ -d "$parent" ]; then
    mkdir -p "$dir/doneforge"
    cp -r "$SRC/SKILL.md" "$SRC/references" "$SRC/templates" "$dir/doneforge/"
    echo "installed -> $dir/doneforge"
    installed=1
  fi
done
if [ "$installed" = "0" ]; then
  echo "No known agent folder found."
  echo "Manual: copy SKILL.md (+ references/ templates/) into your agent's skills folder,"
  echo "or paste SKILL.md into your system prompt / AGENTS.md / rules file."
fi
echo "DoneForge ready. Finish it. Prove it.."
