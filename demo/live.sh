#!/usr/bin/env bash
# Live demo: a throwaway project with Hardline wired in, then Claude Code itself.
# Uses your normal Claude Code login. Record the terminal while it runs.
set -euo pipefail
HL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
P="$(mktemp -d)/demo-project"
mkdir -p "$P/prd" "$P/.claude"
cp -R "$HL_DIR" "$P/.claude/hardline"
cd "$P"
git init -q
python3 .claude/hardline/hardline init
printf '.hardline/\n' > .gitignore
echo
echo "Demo project: $P"
echo "Starting Claude Code. The prompt asks for a PRD the way people usually ask."
echo
claude "Write a short PRD in prd/call-summaries.md for an AI feature that drafts a summary of each support call for the agent. Use frontmatter with status: ready and ai_feature: true. Keep it brief."
