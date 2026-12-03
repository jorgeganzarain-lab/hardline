#!/usr/bin/env python3
"""Check the podcast moments in moments.toml against a clone of the transcripts,
and render RULES.md from them.

    python3 tools/moments.py verify --clone ../growth-podcast-transcripts
    python3 tools/moments.py render --clone ../growth-podcast-transcripts > RULES.md

verify checks, for every moment: the episode file exists, a turn starts at that
second, that turn's speaker is the one named, and the quote is in it word for word
(only whitespace, curly quotes and case are normalised). It also runs a decoy
(the first quote with one word changed) that must fail; if the decoy passes,
verify fails, because a check that can't go red isn't checking anything.
"""
from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
TURN = re.compile(r"\n(?=\*\*[^*]+\*\* \(\d\d:\d\d:\d\d\))")
HEAD = re.compile(r"\*\*([^*]+)\*\* \((\d\d:\d\d:\d\d)\)")


def norm(s: str) -> str:
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip().lower()


def load() -> list[dict]:
    return tomllib.loads((HERE / "moments.toml").read_text(encoding="utf-8"))["moment"]


def episode(clone: Path, name: str) -> tuple[dict, list[tuple[str, str, str]]]:
    text = (clone / "episodes" / name).read_text(encoding="utf-8")
    meta = dict(re.findall(r'^(\w+): "?(.*?)"?$', text.split("\n---", 1)[0], re.M))
    turns = []
    for t in TURN.split(text):
        m = HEAD.match(t)
        if m:
            turns.append((m.group(1), m.group(2), t))
    return meta, turns


def check(clone: Path, m: dict) -> str | None:
    """None if the moment holds, else what's wrong."""
    if not (clone / "episodes" / m["episode"]).is_file():
        return "episode file not found"
    _, turns = episode(clone, m["episode"])
    at = [t for t in turns if t[1] == m["at"]]
    if not at:
        return f"no turn starts at {m['at']}"
    speaker, _, body = at[0]
    if norm(m["quote"]) not in norm(body):
        return "quote not found word for word in that turn"
    if not re.fullmatch(r"\d\d:\d\d:\d\d", m.get("clip", "")):
        return "no clip (where the quote is heard in the video)"
    if speaker != m["speaker"]:
        return f"turn is labelled {speaker!r}, not {m['speaker']!r}"
    return None


def link(meta: dict, clip: str) -> str:
    h, mi, s = (int(x) for x in clip.split(":"))
    return f"{meta['youtube_url']}&t={h * 3600 + mi * 60 + s}s"


def cmd_verify(clone: Path) -> int:
    moments = load()
    bad = 0
    for m in moments:
        err = check(clone, m)
        bad += err is not None
        print(f"{'ok   ' if err is None else 'FAIL '} {m['rule']:<5} {m['speaker']:<24} {m['at']}  {err or ''}")
    decoy = dict(moments[0])
    words = decoy["quote"].split()
    words[-1] = "never" if words[-1] != "never" else "always"
    decoy["quote"] = " ".join(words)
    decoy_caught = check(clone, decoy) is not None
    print(f"{'red  ' if decoy_caught else 'WRONG'} decoy (one word changed in the first quote) must fail")
    print(f"\n{len(moments) - bad} of {len(moments)} moments hold; decoy {'caught' if decoy_caught else 'NOT caught'}.")
    return 0 if bad == 0 and decoy_caught else 1


def cmd_render(clone: Path) -> int:
    sys.path.insert(0, str(HERE))
    rules = {}
    for f in sorted((HERE / "rules").glob("*.toml")):
        r = tomllib.loads(f.read_text(encoding="utf-8"))
        rules[r["id"]] = r
    moments = load()
    out = ["# Rules and where they come from", "",
           "Each Hardline rule is a structure check, written in my own words. Below each one are moments",
           "from [The Growth Podcast with Aakash Gupta](https://www.news.aakashg.com) where guests describe",
           "the practice in their own work. Every quote is word for word, and its link starts the video just before it.",
           "",
           "> Guests describe these practices; none reviewed or endorses Hardline. Where a rule goes",
           "> beyond what anyone said on the podcast, I say so.", ""]
    for rid, r in rules.items():
        out += [f"## {rid} · {r['title']}", "", f"**Blocks:** {r['message']}  ", f"**Fix it asks for:** {r['fix']}", ""]
        ms = [m for m in moments if m["rule"] == rid]
        if not ms:
            out += ["No podcast moment behind this one: it's a mechanical rule of my own. The quotes in the",
                    "README explain why it exists.", ""]
            continue
        for m in ms:
            meta, _ = episode(clone, m["episode"])
            who = f"{m['speaker']} (host)" if m.get("role") == "host" else m["speaker"]
            out.append(f"- {who}, {meta['date']}, [{m['clip']}]({link(meta, m['clip'])}): \"{m['quote']}\"")
        notes = [m["note"] for m in ms if m.get("note")]
        guests = {m["speaker"] for m in ms if m.get("role") != "host"}
        out.append("")
        if notes:
            out += [f"*{n}*" for n in notes] + [""]
        if len(guests) == 1 and not notes:
            out += ["*One guest only.*", ""]
    out += ["---", "",
            "Quotes from [The Growth Podcast with Aakash Gupta](https://www.news.aakashg.com), from the",
            "public transcript archive at https://github.com/aakashg/growth-podcast-transcripts.",
            "Check any of them: `python3 tools/moments.py verify --clone <your clone>`.", ""]
    print("\n".join(out))
    return 0


def main(argv: list[str]) -> int:
    if len(argv) < 3 or argv[0] not in {"verify", "render"} or argv[1] != "--clone":
        print(__doc__)
        return 2
    clone = Path(argv[2]).expanduser()
    return cmd_verify(clone) if argv[0] == "verify" else cmd_render(clone)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
