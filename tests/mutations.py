"""Mutation check for Hardline's own tests.

Each mutation breaks one piece of the code in a temporary copy. `hardline test`
must go red for every one of them: a test suite that stays green when the code
is broken isn't testing anything.

    python3 tests/mutations.py
"""
import shutil, subprocess, sys, tempfile
from pathlib import Path

SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
MUTATIONS = {
    "Stop hook with no block cap (infinite loop)": ("    if n >= cfg.max_stop_blocks:\n", "    if False:\n"),
    "PreToolUse blocks old problems, not only new ones": ("        fails = [f for f in fails if f.rule.id not in old]\n", "        pass\n"),
    "Stop hook ignores PRDs written via Bash": ("    touched |= {p for p in _git_changed(root) if is_prd(root / p, root, cfg)}\n", ""),
    "Edit judged on new_string instead of the rebuilt file": ("    text = before or \"\"\n", "    return before, ti.get(\"new_string\", \"\")\n"),
    "An empty section counts as present": ("            if substantive_words(body) < r.min_words:\n", "            if False:\n"),
    "init overwrites an existing settings.json": ("    if settings.exists():\n", "    if False:\n"),
    "TBD inside a code block counts": ("            hits = [str(i) for i, l in enumerate(_strip_code(text).splitlines(), 1)\n",
                                              "            hits = [str(i) for i, l in enumerate(text.splitlines(), 1)\n"),
}
survived = 0
for name, (old, new) in MUTATIONS.items():
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        shutil.copy(SRC / "hardline", t / "hardline")
        shutil.copytree(SRC / "rules", t / "rules")
        shutil.copytree(SRC / "tests", t / "tests")
        s = (t / "hardline").read_text()
        assert s.count(old) == 1, f"pattern not unique: {name}"
        (t / "hardline").write_text(s.replace(old, new))
        p = subprocess.run([sys.executable, str(t / "hardline"), "test"], capture_output=True, text=True, timeout=120)
        wrong = [l.strip() for l in p.stdout.splitlines() if "WRONG" in l]
        print(f"{'red  ' if p.returncode else 'GREEN'} {name}  ({len(wrong)} WRONG lines)")
        survived += p.returncode == 0
        for l in wrong[:3]:
            print("        " + l)

print(f"\n{len(MUTATIONS)} mutations, {len(MUTATIONS) - survived} caught.")
sys.exit(1 if survived else 0)
