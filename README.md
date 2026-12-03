# Hardline

PRD rules Claude Code can't talk its way around. Each rule is a hook that blocks the write, and
each one ships with a decoy that must fail and a control that must pass. If you don't use hooks,
`hardline check prd.md` runs the same rules from the terminal or CI.

```
BLOCKED by Hardline: prd/call-summaries.md
  R3 Evals for AI features: AI feature PRD has no evals section.
    Fix: Add a '## Evals' section: what you'll measure, the pass bar, and the test set.
```

![Claude Code writes a PRD, Hardline blocks it because the evals and assumptions are missing, and Claude adds them and saves it](demo/demo.gif)

## Why I built it

I write a lot of my working rules into CLAUDE.md, and Claude follows them most of the time. Most
of the time is fine for style, and too little for the rules that decide whether a document is
ready to hand to a team, so in my own setup I moved those into hooks and wrote test scripts that
try to sneak past them. Hardline is that pattern applied to PRDs, in a form anyone
can drop into a project.

Guests on The Growth Podcast describe the same gap from their side:

- Pawel Huryn, [01:27:12](https://www.youtube.com/watch?v=bITUsUsrxjM&t=5232s): "we hope that agents will follow our instructions, more or less"
- Hannah Stulberg, [00:55:17](https://www.youtube.com/watch?v=0UArKLQ6bXA&t=3317s): "Skills only have like a 70% or so like auto invoke rate"
- Carl Vellotti, [00:44:07](https://www.youtube.com/watch?v=Eqh2iwSl570&t=2647s): "auto invocation of skills is really finicky"

A hook runs whether or not the model remembers it, and there's no model inside the check either:
it's one Python file with no dependencies and no API key, so the same PRD gets the same verdict
every time.

## The rules

| | Rule | Blocks |
|---|---|---|
| R1 | Non-goals | a PRD with no section on what this release won't do |
| R2 | Success metric | a PRD with no success metric, or one with no number in it (baseline, target, threshold) |
| R3 | Evals for AI features | a PRD marked `ai_feature: true` with no evals section |
| R4 | Assumptions | a PRD with no list of assumptions or hypotheses |
| R5 | No TBD once ready | `TBD` / `TBC` / "to be decided" in a PRD whose status is ready, approved or final. Drafts can keep them |
| R6 | Don't finish red | Claude ending its turn while a PRD it touched still fails (Stop hook) |

A heading on its own doesn't pass. `## Non-goals` followed by "None." or "TBD" fails R1, an empty
`## Evals` fails R3, and a comment like `<!-- fill in before review -->` doesn't count as content.
That's the shortcut a model under pressure takes, so it's the first thing each rule checks.

[RULES.md](RULES.md) has every rule with the podcast moments behind it, each linked to the
second it was said. Five of the six rules have them; R6 is my own mechanical rule, and R5 goes
further than anything a guest said (RULES.md explains how).

## Try it in one minute

Python 3.11 or newer, nothing to install.

```bash
git clone https://github.com/jorgeganzarain-lab/hardline .claude/hardline
python3 .claude/hardline/hardline test
python3 .claude/hardline/hardline check path/to/your-prd.md
```

`check` prints PASS or FAIL per file, with the fix for each failure, and exits 1 if anything
fails. `--json` gives you the same report for scripts.

To watch it work, `demo/run.sh` plays the hooks with no model involved, and `demo/live.sh` opens
Claude Code in a throwaway project and asks for a PRD.

## Wire it into Claude Code

```bash
python3 .claude/hardline/hardline init --shadow
```

This writes `.claude/settings.json` with two hooks (PreToolUse on `Write|Edit`, and Stop) and a
`.hardline.toml`. If you already have a settings file, `init` leaves it untouched and prints the
block to merge into it. Add `.hardline/` to your `.gitignore`: it keeps per-session state.

What happens then:

1. Claude writes or edits a file under `prd/` (or any path in `paths`). The PreToolUse hook
   rebuilds the file as it would be after the edit and checks it. If the edit breaks a rule, it
   exits 2, the write doesn't happen, and Claude gets the message and the fix.
2. It only blocks what that edit makes worse. Fixing a typo in a PRD that was already red goes
   through, so the hook doesn't punish people for problems they didn't create.
3. When Claude tries to finish, the Stop hook checks every PRD it touched in the session, plus
   any PRD git shows as changed (that covers files written through Bash, which never reach
   PreToolUse). If one is still red, it blocks and sends the list back. After 3 blocks in a row
   it lets go and tells Claude to report what's failing, because a Stop hook that never lets go
   is an infinite loop.

**Shadow mode** (`mode = "shadow"`, or `HARDLINE_MODE=shadow`) logs what it would have blocked
to `.hardline/shadow.log` and never blocks. I'd run it like that for the first week to see the
false positives before turning it on.

Other ways to run it: a GitHub Action in [examples/github/hardline.yml](examples/github/hardline.yml)
that checks every PRD a pull request touches, and a skill in
[skill/hardline-check](skill/hardline-check/SKILL.md). A skill is a request, so Claude can skip
it; use it where hooks aren't an option.

## How I know the checks check something

```
$ hardline test
...
6 rules, 6 proven able to go red. Documents: 11 decoys red, 5 controls green. Hooks: 6 red, 7 green.
PASS
```

- **Decoys** (`tests/decoys/`) are synthetic PRDs that must fail on exactly the rule they target,
  and no other. One per trick: missing section, heading with "None.", heading with only a comment,
  metric with no number, TBD in a ready doc.
- **Controls** (`tests/controls/`) must pass every rule: a draft that keeps its TBDs, a non-AI
  PRD with no evals, a TBD inside a code block, numbered headings with emoji and a `Status:` line
  instead of frontmatter.
- **Hook cases** run the hooks the way Claude Code runs them, JSON on stdin and the exit code
  back, following the [hooks reference](https://code.claude.com/docs/en/hooks).
- If any rule has no decoy that goes red, the whole test fails.

And a suite that stays green when the code is broken proves nothing, so `tests/mutations.py`
breaks the code on purpose, seven ways (no Stop cap, empty sections count, edits judged on the
new text only, `init` overwriting your settings...), and checks that `hardline test` goes red for
every one.

```
$ python3 tests/mutations.py
...
7 mutations, 7 caught.
```

## Your own rules

Each rule is a small TOML file in `rules/`. Two kinds: `section` (a heading from a list of
aliases, with at least N words of content, optionally matching a pattern) and `forbid` (a pattern
that mustn't appear). Point `rules_dir` in `.hardline.toml` at your own folder, and add a decoy
for every rule you write. If you skip the decoy, `hardline test` fails, which is deliberate.

## What it doesn't do

- It checks structure. A PRD can pass every rule and still be a bad PRD; Hardline only makes sure
  the parts a team needs are there and aren't placeholders.
- It reads Markdown headings. A PRD that uses bold labels instead of headings will fail R1-R4.
- A PRD written through Bash is caught at Stop, through git, and only if the project is a git
  repo.
- After 3 Stop blocks it lets the turn end, and Claude finishes by telling you what's still red.
- R2's "has a number" is a rough test for "has a target". "Activation goes up 5%" passes it, and so
  does a date.

## Credits

The rules are my own wording. The quotes in this README and in RULES.md come from
[The Growth Podcast with Aakash Gupta](https://www.news.aakashg.com), from its public transcript
archive at https://github.com/aakashg/growth-podcast-transcripts. Guests describe these practices
in their own work; none of them reviewed or endorses Hardline. I listened to every quote on YouTube
before publishing it, and you can check every quote against
your own clone of the archive: `python3 tools/moments.py verify --clone <path>`.

Code under the MIT license. Built by Jorge Ganzarain ([teklabia.com](https://teklabia.com)).
