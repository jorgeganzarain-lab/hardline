#!/usr/bin/env bash
# Live demo: a throwaway project with Hardline wired in, then Claude Code itself.
# Uses your normal Claude Code login. Record the terminal while it runs.
#
#   demo/live.sh      a short PRD, asked for the way people usually ask
#   demo/live.sh 2    the same feature from a template that leaves the vendor as TBD
#
# What Claude writes is up to Claude: nothing here tells it to leave anything out, so the
# first draft may trip different rules each time, or none.
set -euo pipefail
HL_DIR="$(cd "$(dirname "$0")/.." && pwd)"

case "${1:-1}" in
  1) PROMPT="Write a short PRD in prd/call-summaries.md for an AI feature that drafts a summary of each support call for the agent. Use frontmatter with status: ready and ai_feature: true. Keep it brief, and reply in English." ;;
  2) PROMPT="Write a one-page PRD in prd/call-summaries.md for an AI feature that drafts a summary of each support call for the agent. Sections: Problem, Solution, Requirements, Success metric, Rollout. We haven't picked the model vendor yet, so leave that as TBD. Frontmatter: status: ready, ai_feature: true. Reply in English." ;;
  *) echo "usage: demo/live.sh [1|2]" >&2; exit 2 ;;
esac

P="$(mktemp -d)/demo-project"
mkdir -p "$P/prd" "$P/.claude"
cp -R "$HL_DIR" "$P/.claude/hardline"
cd "$P"
git init -q
python3 .claude/hardline/hardline init > /dev/null
printf '.hardline/\n.claude/hardline/\n' > .gitignore
clear 2>/dev/null || true
echo "Demo project: $P"
echo

# Only this project's settings, so the recording shows Hardline and not your own hooks or plugins.
exec claude --setting-sources project --strict-mcp-config --permission-mode acceptEdits "$PROMPT"
