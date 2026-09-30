"""The Royal Armory table with its descriptions filled and no Bonus per Lv column.

    python .claude/scratch/w13_armory.py SECTIONS [--sandbox] [--go]

Dry by default: builds Module:RoyalArmory/data.json on 1.22 from SECTIONS,
guards it against the live page (only `bonus`, `explain` and `units` may be
new), applies the table change to the live Module:RoyalArmory and the
template's documentation, renders the draft through `scribunto-console`, parses
the render, and prints the diffs and the counts. Saves nothing.

`--sandbox` saves the live table beside the draft's on
User:<account>/sandbox/Royal Armory. `--go` publishes the data page, the
module and the template, revision-guarded, syncs wiki/, null-edits
Data:Royal Armory and purges Royal Guardian.
"""

from __future__ import annotations

import difflib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

from draft_module import Draft  # noqa: E402

from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subjects.royal_armory import royal_armory_data  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

MODULE = "Module:RoyalArmory"
DATA = "Module:RoyalArmory/data.json"
TEMPLATE = "Template:RoyalArmoryTable"
STORE = "Data:Royal Armory"
ARTICLE = "Royal Guardian"
NEW_FIELDS = {"bonus", "explain", "units"}
BLOCK = Path(__file__).resolve().parent / "w13" / "armory_table.lua"
CUT = "-- The game's description as a page shows it."
SUMMARY = "Royal Armory: descriptions filled from the game's code; Bonus per Lv folded in"

#: The template's documentation, where it describes what the table reads and
#: what an X means.
TEMPLATE_EDITS = (
    ("The rows come from the '''RoyalArmory''' Cargo table, which [[Data:Royal Armory]] "
     "fills from [[Module:RoyalArmory/data.json]].",
     "The rows come from [[Module:RoyalArmory/data.json]], which IdleonWikiBot writes "
     "from the game's own files."),
    ("=== X in a description ===\nStands for a number the game fills in from a save.\n",
     "=== The Bonus column ===\nThe game's description with its marks filled as the "
     "Armory screen fills them: <code>{4 per level}</code> is the upgrade's level times 4. "
     "A line in small type says what a value follows when it is another upgrade's "
     "level or a count from a save. An X stands for such a value.\n"),
)


def revision(w: Wiki, title: str) -> dict:
    got = w._call({"action": "query", "format": "json", "prop": "revisions",
                   "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return next(iter(got["query"]["pages"].values()))["revisions"][0]


def diff(title: str, old: str, new: str) -> None:
    sys.stdout.writelines(difflib.unified_diff(
        old.splitlines(True), new.splitlines(True), f"{title} (live)", f"{title} (new)", n=1))


def guarded_data(w: Wiki, text: str) -> None:
    live = json.loads(w.read(DATA) or "{}")
    new = json.loads(text)
    print(f"{DATA}: live from {live['_generated']['from']}, new from {new['_generated']['from']}")
    old_rows, new_rows = live["upgrades"], new["upgrades"]
    assert len(old_rows) == len(new_rows), "the upgrade count differs"
    for before, after in zip(old_rows, new_rows, strict=True):
        moved = {key for key in before.keys() | after.keys() if before.get(key) != after.get(key)}
        if moved - NEW_FIELDS:
            raise SystemExit(f"refused: {after['name']} differs in {sorted(moved - NEW_FIELDS)}")
    print(f"{DATA}: {len(new_rows)} rows; only {sorted(NEW_FIELDS)} change")


def module_text(live: str) -> str:
    at = live.find(CUT)
    assert at >= 0 and live.find(CUT, at + 1) < 0, "the description helper is not there once"
    assert live.rstrip().endswith("return p"), "the module does not end with return p"
    return live[:at] + BLOCK.read_text(encoding="utf-8")


def template_text(live: str) -> str:
    for old, new in TEMPLATE_EDITS:
        assert live.count(old) == 1, old[:50]
        live = live.replace(old, new, 1)
    return live


def check(w: Wiki, wikitext: str) -> None:
    got = w._call({"action": "parse", "format": "json", "text": wikitext, "title": ARTICLE,
                   "prop": "text", "disablelimitreport": "1"}, post=True)
    html = got["parse"]["text"]["*"]
    counts = {
        "rows": wikitext.count("\n|-"),
        "class=\"error\"": html.count('class="error"'),
        "scribunto-error": html.count("scribunto-error"),
        "<BAD NUMBER>": html.count("BAD NUMBER"),
        "1 in INF": html.count("1 in INF"),
        "leaked {{ or }}": html.count("{{") + html.count("}}"),
        "Bonus per Lv": html.count("Bonus per Lv"),
    }
    print("render:", counts)


def main() -> None:
    sections = Path(sys.argv[1])
    w = Wiki(DEFAULT_API)
    page = royal_armory_data(Source.for_version(Version("1.22", sections)), "1.22")
    guarded_data(w, page.text)
    bases = {title: revision(w, title) for title in (DATA, MODULE, TEMPLATE)}
    for title, base in bases.items():
        print(f"{title}: revid {base['revid']}, last editor {base['user']}")
    live_module, live_template = w.read(MODULE) or "", w.read(TEMPLATE) or ""
    new_module, new_template = module_text(live_module), template_text(live_template)
    diff(MODULE, live_module, new_module)
    diff(TEMPLATE, live_template, new_template)
    w.log_in(*upload.credentials(None, None))
    drawn = Draft(w, MODULE, new_module, page.text).expand("{{#invoke:RoyalArmory|table}}")
    (ROOT / ".claude" / "scratch" / "w13" / "armory_draft.wiki").write_text(drawn, encoding="utf-8")
    check(w, drawn)
    if "--sandbox" in sys.argv:
        user = w._call({"action": "query", "format": "json", "meta": "userinfo"})["query"]["userinfo"]["name"]
        title = f"User:{user}/sandbox/Royal Armory"
        text = ("Live [[Template:RoyalArmoryTable]] (first) and the draft (second), "
                "drawn from the draft module and data.\n\n== Live ==\n{{RoyalArmoryTable}}\n\n"
                "== Draft ==\n" + drawn)
        w.edit(title, text, "W13 sandbox: the Royal Armory beside its draft")
        print("sandbox saved:", title)
    if "--go" not in sys.argv:
        print("nothing published")
        return
    for title, base in bases.items():
        if revision(w, title)["revid"] != base["revid"]:
            raise SystemExit(f"{title} moved")
    w.edit(DATA, page.text, SUMMARY)
    w.edit(MODULE, new_module, SUMMARY)
    w.edit(TEMPLATE, new_template, SUMMARY)
    (ROOT / "wiki" / "Module_RoyalArmory.lua").write_text(w.read(MODULE) or "", encoding="utf-8", newline="\n")
    (ROOT / "wiki" / "Template_RoyalArmoryTable.wiki").write_text(w.read(TEMPLATE) or "", encoding="utf-8",
                                                                   newline="\n")
    print(STORE, "null-edited" if w.null_edit(STORE, SUMMARY) else "NOT null-edited")
    w._call({"action": "purge", "format": "json", "titles": ARTICLE}, post=True)
    print("published; wiki/ synced; purged", ARTICLE)


if __name__ == "__main__":
    main()
