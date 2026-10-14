"""Read-only: every place the bundle reads a talent's level or bonus, with context, for the talents named.

    python .claude/scratch/W54/trace.py "Meteor Shower" "Daggerang" ...
"""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
from idleonwikibot.core.extract.source import load_bundle
b = load_bundle().data.decode("utf-8", "replace")
d = json.load(open(HERE / "data_pages.json", encoding="utf-8"))
ids = {}
for r in d["Module:Talent/data.json"]["_tables"]["talents"]["rows"]:
    ids.setdefault(r["name"], []).append(r["id"])
width = int(next((a[2:] for a in sys.argv if a.startswith("-w")), 160))
for name in [a for a in sys.argv[1:] if not a.startswith("-w")]:
    for i in ids.get(name, []):
        pats = [rf'SkillLevels"\)\[{i}\]', rf'GetTalentNumber\(\d,\s*{i}\)', rf'getbonus2\(\d,\s*{i},', rf'CastAttackofID1?\({i}\)',
                rf'TalentCalc\({i}\b', rf'\bSkillLevelsMAX"\)\[{i}\]']
        hits = [(m.start(), p) for p in pats for m in re.finditer(p, b)]
        print(f"== {name} ({i}): {len(hits)}")
        for h, p in sorted(hits)[:8]:
            print("   ", b[max(0, h - width):h + width].replace("\n", " "))
