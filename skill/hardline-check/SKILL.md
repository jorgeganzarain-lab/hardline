---
name: hardline-check
description: Check a PRD against the Hardline rules (non-goals, a success metric with a number, evals for AI features, assumptions, no TBD once ready) before calling it done. Use when writing, editing or reviewing a PRD, spec or product brief.
---

# Hardline check

Use this when you don't run Hardline as a hook. It's the same rules, run on request.

1. Run `python3 <path-to-hardline>/hardline check <prd-file>`.
2. If it prints FAIL, fix each rule it reports, using its "Fix:" line. Don't touch anything else.
3. Run it again. The PRD is done only when it prints PASS.
4. If a rule looks wrong for this PRD, tell the user. Don't add filler text to get past it:
   an empty or "TBD" section fails on purpose.

A skill is a request, so Claude can skip it. If you need the rules enforced, use the hooks
(`hardline init`) or the CI check.
