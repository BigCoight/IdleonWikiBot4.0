"""Read-only: every article drawing through Module:GameTable, parsed with the live
module and with the local draft (TemplateSandbox), compared as HTML.

    python .claude/scratch/W34/regression.py [module title] [local file]

Saves nothing. Writes regression.json: each page, same or the first differing piece.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki, WikiError  # noqa: E402

HERE = Path(__file__).parent
MODULE = sys.argv[1] if len(sys.argv) > 1 else "Module:GameTable"
LOCAL = sys.argv[2] if len(sys.argv) > 2 else "wiki/Module_GameTable.lua"
w = Wiki(DEFAULT_API)
draft = Path(LOCAL).read_text(encoding="utf-8")
every = sorted(w.embedded_in(MODULE, "0"))
# Every article calling a module that draws through GameTable, and 50 of the
# rest (item pages, through Module:ItemSources) spread evenly: the draft
# changes nothing an existing call reaches, and the sample shows it without
# parsing all of them twice.
direct = sorted({page for found in json.load(open(HERE / "live.json", encoding="utf-8"))["invokes"].values()
                 for page, _args in found if page in set(every)})
rest = [one for one in every if one not in set(direct)]
pages = direct + rest[:: max(1, len(rest) // 50)][:50]
print(len(every), "articles transclude", MODULE, "; parsing", len(direct), "direct callers and",
      len(pages) - len(direct), "of the rest", flush=True)


def parse(title: str, sandbox: bool) -> str:
    asked = {"action": "parse", "page": title, "prop": "text", "disablelimitreport": "1"}
    if sandbox:
        asked |= {"templatesandboxtitle": MODULE, "templatesandboxtext": draft,
                  "templatesandboxcontentmodel": "Scribunto"}
    html = w._call(asked, post=True)["parse"]["text"]["*"]
    return re.sub(r"<!--.*?-->", "", html, flags=re.S).strip()


report = {}
for at, title in enumerate(pages, 1):
    try:
        old, new = parse(title, False), parse(title, True)
    except WikiError as error:
        report[title] = f"unread: {error}"
        continue
    if old == new:
        report[title] = "same"
    else:
        cut = next(i for i, (a, b) in enumerate(zip(old, new)) if a != b) if old[:len(new)] != new[:len(old)] else min(len(old), len(new))
        report[title] = f"DIFFERS at {cut}: live …{old[max(0, cut - 80):cut + 80]!r} draft …{new[max(0, cut - 80):cut + 80]!r}"
    if at % 20 == 0:
        print(at, "parsed", flush=True)
json.dump(report, open(HERE / "regression.json", "w", encoding="utf-8"), indent=1)
same = sum(1 for one in report.values() if one == "same")
print(f"{same} of {len(report)} same")
for title, one in report.items():
    if one != "same":
        print(" ", title, one[:400])
