---
title: Call summaries for support agents
status: draft
ai_feature: true
---

# Call summaries for support agents

## Problem
Support agents spend about four minutes after each call writing notes by hand. Notes are
inconsistent, so the next agent often asks the customer to repeat everything.

## Goals
- Agents get a draft summary of every call within 30 seconds of hanging up.
- The next agent can resolve a repeat contact without re-asking for context.

## Non-goals
- We will not summarise calls in languages other than English in this release.
- We will not write summaries back to the CRM automatically; agents approve each one.

## Success metric
After-call work time per agent, from a baseline of 4.1 minutes to 2.5 minutes within
eight weeks of launch, with repeat-contact rate not rising above 18%.

## Scope
Inbound calls from the billing queue, English only, web agent console.

## Evals
- Test set: 200 recorded calls, labelled by two senior agents.
- We measure factual errors per summary and missing next steps.
- Pass bar: fewer than 1 factual error per 20 summaries, and no missed refund promise.

## Assumptions
- Agents will edit a draft rather than ignore it. We test this first with 10 agents for a week.
- Call audio quality is good enough for transcription on at least 90% of calls.

## Open questions
- Retention period for transcripts: TBD with legal.
- Which CRM fields the summary maps to is to be decided with the CRM team.
