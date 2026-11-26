#!/usr/bin/env bash
# Scripted demo: the same hooks Claude Code runs, fed the same JSON it sends.
# No model involved, so it's free and identical every time. For the real thing,
# see demo/live.sh.
set -uo pipefail
HL="$(cd "$(dirname "$0")/.." && pwd)/hardline"
P="$(mktemp -d)"; mkdir -p "$P/prd"
export CLAUDE_PROJECT_DIR="$P" HARDLINE_MODE=enforce
say() { printf '\n\033[1m$ %s\033[0m\n' "$1"; sleep "${DEMO_PAUSE:-1}"; }

write() {  # write <file> <content-file>: what Claude Code sends to PreToolUse for a Write
  python3 -c 'import json,sys; print(json.dumps({"session_id":"demo","cwd":sys.argv[1],"tool_name":"Write","tool_input":{"file_path":sys.argv[2],"content":open(sys.argv[3]).read()}}))' \
    "$P" "$P/prd/$1" "$2" | python3 "$HL" hook pre
  echo "(hook exit $?)"
}

D="$(cd "$(dirname "$0")/.." && pwd)/tests"
say "Claude writes prd/call-summaries.md (an AI feature, no evals section) and says it's done"
write call-summaries.md "$D/decoys/r3-ai-feature-without-evals.md"

say "Claude adds the evals section, but leaves a TBD in a PRD marked ready"
write call-summaries.md "$D/decoys/r5-tbd-in-a-ready-prd.md"

say "Claude resolves the TBD"
write call-summaries.md "$D/controls/ai-feature-complete.md"

say "hardline test"
python3 "$HL" test | tail -4

say "No hooks? Same rules from the terminal or CI: hardline check prd.md"
cp "$D/decoys/r3-ai-feature-without-evals.md" "$P/prd/call-summaries.md"
(cd "$P" && python3 "$HL" check prd/call-summaries.md; echo "(exit $?)")
