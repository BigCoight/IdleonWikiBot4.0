"""Publish the drafts in order, each guarded by the revid read when drafting; stop at the first failure.

1. 3D Printer: the renamed bonus leaves its call.  2. Module:Bonuses/data.json.
3. The list calls that gain a stat.  4. The notes pages' traced hand rows.
"""
import json
import pathlib
import re

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki

D = pathlib.Path(__file__).parent / "drafts"
plan = json.loads((D / "plan.json").read_text(encoding="utf-8"))
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))


def safe(title: str) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "_", title)


def revid(title: str) -> int:
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids", "rvlimit": "1"})
    return int(next(iter(got["query"]["pages"].values()))["revisions"][0]["revid"])


def send(key: str, title: str, text: str, summary: str, model: str = "") -> None:
    expected = plan[key]["revid"]
    now = revid(title)
    if now != expected:
        raise SystemExit(f"{title} moved: {expected} -> {now}; nothing more sent")
    w.edit(title, text, summary, model)
    plan[key]["revid"] = revid(title)  # the next step on this page guards the new revision
    print(f"saved {title} ({key}) -> {plan[key]['revid']}", flush=True)


import sys
if "--resume" not in sys.argv:
    send("first|3D Printer", "3D Printer", (D / "first_3D_Printer.txt").read_text(encoding="utf-8"),
         "Sample Output list: a bonus renamed by the game data leaves the call")
    plan["calls|3D Printer"]["revid"] = plan["first|3D Printer"]["revid"]
    send("data|Module:Bonuses/data.json", "Module:Bonuses/data.json",
         (D / "data_Module_Bonuses_data_json.json").read_text(encoding="utf-8"),
         "Bonus lists: keychains, salt licks, Skull Shop, Skill Mastery, Equinox, buildings, gem purchases "
         "and twelve new stats read from the game; every bonus says how it stacks", "json")
else:
    # Steps 1 and 2 are saved: 3D Printer's guard is the revision step 1 left.
    plan["calls|3D Printer"]["revid"] = revid("3D Printer")
for key in [k for k in plan if k.startswith("calls|")]:
    title = key.split("|", 1)[1]
    send(key, title, (D / f"calls_{safe(title)}.txt").read_text(encoding="utf-8"),
         "Bonus lists: the stats the game computes for these lists")
for key in [k for k in plan if k.startswith("notes|")]:
    title = key.split("|", 1)[1]
    send(key, title, (D / f"notes_{safe(title)}.txt").read_text(encoding="utf-8"),
         "Bonus lists: rows the game now draws removed from the notes")
(D / "plan_after.json").write_text(json.dumps(plan, indent=1), encoding="utf-8")
