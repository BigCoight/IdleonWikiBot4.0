"""Read the live bonus pages into .claude/scratch/W55/live/."""
import json, pathlib
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
out = pathlib.Path(".claude/scratch/W55/live"); out.mkdir(exist_ok=True)
w = Wiki(DEFAULT_API)
for t in ["Data:Skilling Bonus Notes", "Data:3D Printer Notes", "Data:Coins Notes",
          "Data:Crystal Monster Notes", "Module:Bonuses/data.json", "Module:Bonuses"]:
    (out / (t.replace(":", "_").replace("/", "_").replace(" ", "_") + ".txt")).write_text(w.read(t), encoding="utf-8")
