"""W28's first publish: the Upgrade Vault, Arcade and Emperor calculators (decision 12).

Order: the three data pages (the modules read their new fields), then
`Module:GameTable`, then the three subject modules. The gadget build that
computes the cost lines is installed by the maintainer before this runs (the
bot never writes a `MediaWiki:` page); without it the Vault table's 445 fields
pass the installed gadget's 200 and its level boxes stop.

Guards, every page:

- a data page is regenerated from 1.22 only if its live `_generated.from` is
  1.22, and only if the parsed rows differ from the live ones in the fields W28
  adds and nowhere else, numbers compared to 1e-12;
- a module is written only on the revision its draft was built on (`drafts/`
  names it), last edited by the bot's account, and its saved text must read back
  as the draft; the local copy under `wiki/` is then the saved text;
- every revision is re-read just before its save.

Without --write it prints the plan and the changed fields, and writes nothing.

    python .claude/scratch/W28/publish_first.py [--write]
"""

from __future__ import annotations

import json
import math
import sys
from collections.abc import Callable
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import arcade, boss, upgrade_vault
from idleonwikibot.core.wiki.subjects.shared import DataPage
from idleonwikibot.repos.version import Version

HERE = Path(__file__).resolve().parent
WIKI = HERE.parents[2] / "wiki"
SECTIONS = Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
ACCOUNT = "BigCoight"
SUMMARY = "W28: calculators for costs -- {what}"

#: Data page -> (builder, the list or object W28 adds to, fields new to it). Every other value must
#: equal the live one, numbers to 1e-12.
DATA: dict[str, tuple[Callable[[Source, str], DataPage], str, set[str]]] = {
    "Module:UpgradeVault/data.json": (upgrade_vault.upgrade_vault_data, "upgrades", {"costFormula"}),
    "Module:Arcade/data.json": (arcade.arcade_data, "bonuses", {"costFormula", "curve"}),
    "Module:Bosses/data.json": (boss.boss_data, "showdowns", {"healthFormula", "rewardFormula", "rewards"}),
}
#: Module -> (its local copy, what changes).
MODULES = {
    "Module:GameTable": ("Module_GameTable.lua",
                         "costs (next level, spent, to max on a row's level box) and atLevel (a box over a "
                         "per-level table)"),
    "Module:UpgradeVault": ("Module_UpgradeVault.lua", "each upgrade's cost lines, in coins"),
    "Module:Arcade": ("Module_Arcade.lua", "the bonus filled from its curve, with its cost lines under it"),
    "Module:Bosses": ("Module_Bosses.lua", "the showdown box; the caption counts its rows"),
}


def norm(text: str) -> str:
    return text.replace("\r\n", "\n").rstrip("\n")


def revision(wiki: Wiki, title: str) -> tuple[int, str]:
    got = wiki._call({"action": "query", "format": "json", "prop": "revisions", "titles": title,
                      "rvprop": "ids|user", "rvlimit": "1"})
    one = next(iter(got["query"]["pages"].values()))["revisions"][0]
    return int(one["revid"]), str(one["user"])


def draft(title: str) -> tuple[int, str]:
    stem = title.replace(":", "_")
    found = sorted((HERE / "drafts").glob(f"{stem}.*.lua"), key=lambda path: int(path.name.split(".")[1]))
    return int(found[-1].name.split(".")[1]), found[-1].read_text(encoding="utf-8")


def close(a: Any, b: Any) -> bool:
    return isinstance(a, float | int) and isinstance(b, float | int) and math.isclose(a, b, rel_tol=1e-12)


def same(a: Any, b: Any) -> bool:
    """Equal as parsed values, numbers to 1e-12: the wiki re-lays out a saved JSON page
    (``4.743992565120849e+16`` is stored as ``47439925651208490``)."""
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(same(x, y) for x, y in zip(a, b, strict=True))
    return a == b or close(a, b)


def changed_fields(live: Any, new: Any, added: set[str]) -> list[str]:
    """Every difference between the live and new rows outside the fields W28 adds."""
    wrong: list[str] = []
    live_rows = live if isinstance(live, list) else [live]
    new_rows = new if isinstance(new, list) else [new]
    if len(live_rows) != len(new_rows):
        return [f"{len(live_rows)} rows live, {len(new_rows)} new"]
    for at, (old, one) in enumerate(zip(live_rows, new_rows, strict=True)):
        for key in set(old) | set(one):
            if key in added:
                continue
            if not same(old.get(key), one.get(key)):
                wrong.append(f"row {at} {key}: {old.get(key)!r} -> {one.get(key)!r}")
    return wrong


def check_data(wiki: Wiki, source: Source) -> list[tuple[str, int, str]]:
    """Each data page's new text, after its guards."""
    out = []
    for title, (builder, where, added) in DATA.items():
        base, user = revision(wiki, title)
        live = json.loads(wiki.read(title) or "{}")
        if live.get("_generated", {}).get("from") != "1.22":
            raise SystemExit(f"{title} is from {live.get('_generated')}, not 1.22; nothing written")
        text = builder(source, "1.22").text
        new = json.loads(text)
        others = [key for key in set(live) | set(new) if key not in (where, "_generated") and not same(live.get(key), new.get(key))]
        wrong = changed_fields(live[where], new[where], added) + [f"{key} differs" for key in others]
        if wrong:
            raise SystemExit(f"{title}: changes beyond {sorted(added)}:\n" + "\n".join(wrong[:20]))
        first = new[where][0] if isinstance(new[where], list) else new[where]
        print(f"{title} {base} ({user}): adds {', '.join(f'{k}={json.dumps(first.get(k))[:80]}' for k in sorted(added))}")
        out.append((title, base, text))
    return out


def check_modules(wiki: Wiki) -> list[tuple[str, int, str]]:
    out = []
    for title, (_local, what) in MODULES.items():
        base, text = draft(title)
        live, user = revision(wiki, title)
        if live != base or user != ACCOUNT:
            raise SystemExit(f"{title} is at {live} by {user}; its draft is on {base}: rebuild it on live")
        print(f"{title} {base}: {what}")
        out.append((title, base, text))
    return out


def main() -> None:
    wiki = Wiki(DEFAULT_API)
    source = Source.for_version(Version("1.22", sections_root=SECTIONS))
    data = check_data(wiki, source)
    modules = check_modules(wiki)
    if "--write" not in sys.argv:
        return
    wiki.log_in(*upload.credentials(None, None))
    for title, base, text in data + modules:
        if revision(wiki, title)[0] != base:
            raise SystemExit(f"{title} moved while publishing; stopped before it")
        what = "the cost formulas the calculators read" if title.endswith("data.json") else MODULES[title][1]
        wiki.edit(title, text, SUMMARY.format(what=what))
        saved = wiki.read(title) or ""
        if title.endswith("data.json"):
            if not same(json.loads(saved), json.loads(text)):
                raise SystemExit(f"{title}: saved rows differ from the new ones")
        else:
            if norm(saved) != norm(text):
                raise SystemExit(f"{title}: saved text differs from the draft")
            (WIKI / MODULES[title][0]).write_text(norm(saved) + "\n", encoding="utf-8", newline="\n")
        print(title, revision(wiki, title)[0])


if __name__ == "__main__":
    main()
