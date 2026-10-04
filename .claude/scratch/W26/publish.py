"""Publishes W26: Module:GameTable/titles.json, Template:GameTable/styles.css,
Module:GameTable and the subject modules, each change rebuilt on the live
text.

    python .claude/scratch/W26/publish.py          plan, guards and diffs (publish.diff)
    python .claude/scratch/W26/publish.py --go     write, in that order

A page is refused when its live text is not the base the change was built
on (live_<file> beside this script, the local copy for the stylesheet) or
when an account other than the bot's edited it last: what moved is shown
first. Each save is guarded by the revid read with the text, and the saved
text is written back to its local file under wiki/ (wiki/_pages.json).
"""

import difflib
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

import cards_css  # noqa: E402
import gametable_changes  # noqa: E402
import subject_changes  # noqa: E402

GO = "--go" in sys.argv
BOT = "BigCoight"
SUMMARY = "W26: cards read well (grid, Main Page frame, costs at the foot, quantity first, every table titled)"
SUBJECTS = ["Anvil", "Breeding", "Colosseum", "Dungeon", "Events", "Laboratory", "Skilling",
            "Alchemy", "Construction", "Dungeons", "Obols", "Caverns"]

w = Wiki(DEFAULT_API)


def rev(title):
    got = w._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values())).get("revisions", [None])[0]


def same(a, b):
    return a.replace("\r\n", "\n").strip() == b.replace("\r\n", "\n").strip()


plan = []  # (title, base text or None, new text, revid or None, content model)
problems = []
titles = (HERE / "titles.json").read_text(encoding="utf-8")
if rev("Module:GameTable/titles.json") is not None:
    problems.append("Module:GameTable/titles.json exists")
plan.append(("Module:GameTable/titles.json", None, titles, None, "json"))

pages = [("Template:GameTable/styles.css", ROOT / "wiki" / "Template_GameTable_styles.css", cards_css.apply),
         ("Module:GameTable", HERE / "live_Module_GameTable.lua", gametable_changes.apply)]
pages += [(f"Module:{name}", HERE / f"live_Module_{name}.lua", (lambda n: lambda t: subject_changes.apply(n, t))(name))
          for name in SUBJECTS]
for title, base_file, change in pages:
    now = rev(title)
    live = w.read(title)
    base = base_file.read_text(encoding="utf-8")
    if not same(live, base):
        moved = "\n".join(difflib.unified_diff(base.splitlines(), live.splitlines(), "base", "live", lineterm="", n=1))
        problems.append(f"{title} moved since the change was built (rev {now['revid']}, last {now['user']}):\n{moved}")
        continue
    if now["user"] != BOT:
        problems.append(f"{title}: last edited by {now['user']} (rev {now['revid']})")
        continue
    plan.append((title, live, change(live), now["revid"], "sanitized-css" if title.endswith(".css") else ""))

diff = []
for title, base, new, revid, _ in plan:
    diff += [f"=== {title} " + (f"(rev {revid})" if revid else "(new page)")]
    diff += difflib.unified_diff((base or "").splitlines(), new.splitlines(), "live", "new", lineterm="", n=2)
    diff += [""]
(HERE / "publish.diff").write_text("\n".join(diff), encoding="utf-8", newline="\n")
for title, base, new, revid, _ in plan:
    changed = sum(1 for line in difflib.unified_diff((base or "").splitlines(), new.splitlines(), lineterm="")
                  if line[:1] in "+-" and line[:3] not in ("+++", "---"))
    print(f"{title:40} {'new' if revid is None else 'rev ' + str(revid):10} {changed} lines changed")
if problems:
    print("\n".join(problems))
    raise SystemExit("refused: nothing written")
if not GO:
    raise SystemExit("dry run: nothing written; diffs in publish.diff")

w.log_in(*upload.credentials(None, None))
pages_map = json.loads((ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8"))
files = {one["title"]: one["file"] for one in pages_map}
for title, _base, new, revid, model in plan:
    now = rev(title)
    if (revid is None and now is not None) or (revid is not None and now["revid"] != revid):
        raise SystemExit(f"{title} moved; stopped before it")
    w.edit(title, new, SUMMARY, content_model=model)
    saved = w.read(title)
    name = files.get(title)
    if name is None:
        name = title.replace("Module:", "Module_").replace("/", "_").replace(" ", "_")
        pages_map.append({"file": name, "title": title})
        files[title] = name
    (ROOT / "wiki" / name).write_text(saved, encoding="utf-8", newline="\n")
    print("written", title, rev(title)["revid"])
# A new page's entry goes into the map's text in file order, the rest untouched.
NL = chr(10)
raw = (ROOT / "wiki" / "_pages.json").read_text(encoding="utf-8").replace(chr(13) + NL, NL)
OPEN = ' {' + NL + '  "file": "'
for one in pages_map:
    if f'"title": "{one["title"]}"' in raw:
        continue
    entry = OPEN + one["file"] + '",' + NL + '  "title": "' + one["title"] + '"' + NL + ' },' + NL
    at = next(i for i in range(len(raw)) if raw.startswith(OPEN, i)
              and raw[i + len(OPEN):raw.index('"', i + len(OPEN))] > one["file"])
    raw = raw[:at] + entry + raw[at:]
(ROOT / "wiki" / "_pages.json").write_text(raw, encoding="utf-8", newline=NL)
