"""Every max-level change at once: data pages, module edits and article tables.

    python max_levels_batch.py <out dir> [--changes] [--go]

Dry (default): builds each data page from 1.23, diffs it against the live page
(parsed, numbers as numbers), applies each module and article edit to its live
text, renders each article with its new text and new data swapped in, and prints
what it found. ``--changes`` also saves the red/green change list to the sandbox.
``--go`` saves every page, each guarded on the revision it was read at, in the
order data, modules, articles; then purges and scans each article.
"""

from __future__ import annotations

import difflib
import html
import json
import sys
from pathlib import Path
from typing import Any

from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos.version import Version
from idleonwikibot.subjects.atom_collider import AtomCollider
from idleonwikibot.subjects.breeding import Breeding
from idleonwikibot.subjects.construction import Construction
from idleonwikibot.subjects.cooking import Cooking
from idleonwikibot.subjects.coral_reef import CoralReef
from idleonwikibot.subjects.farming import Farming
from idleonwikibot.subjects.gaming import Gaming
from idleonwikibot.subjects.talent_book_library import TalentBookLibrary
from idleonwikibot.subjects.upgrade_vault import UpgradeVault

HERE = Path(__file__).parent
VERSION = "1.23"
CHANGES = "User:BigCoight/sandbox/Max Level/Changes"
SUBJECTS = (Farming, AtomCollider, Cooking, Gaming, CoralReef, Breeding, UpgradeVault, Construction, TalentBookLibrary)

#: Each table's rows a max level reaches, by the field that holds it.
MAX_FIELDS = {"markets": "maxLevel", "landRanks": "maxLevel", "atoms": "max_level", "meals": "max_level",
              "corals": "maxLevel", "shinyLevels": "level", "upgrades": "max_level"}


def _table(subject: str, name: str, caption: str) -> str:
    return f"{{{{#invoke:Max Level|table|subject={subject}|name={name}|caption={caption}}}}}"


#: Module edits, each on its live text: (title, old, new); ``None`` old replaces the page with a draft file.
MODULES: list[tuple[str, str | None, str]] = [
    ("Module:Max Level", None, "Module_Max_Level.lua"),
    ("Module:Farming",
     "        rows[#rows + 1] = { key = one.name, cells = {\n            image = '[[File:Land Rank Icon Rank '",
     "        -- A fifth-column upgrade's level box stops at its max level (the data's maxLevel).\n"
     "        rows[#rows + 1] = { key = one.name, maxLevel = one.maxLevel, cells = {\n"
     "            image = '[[File:Land Rank Icon Rank '"),
    ("Module:Cooking", "layout.meals = {\n    caption = 'Meals',\n",
     "layout.meals = {\n    caption = 'Meals',\n    max_level = 'max_level',\n"),
    ("Module:UpgradeVault", "{ kind = 'amount', field = 'max_level', before = \"'''Max Level:''' \" }",
     "{ kind = 'amount', field = 'max_level', before = \"'''Max Level:''' \", empty = \"'''Max Level:''' no cap\" }"),
]

#: Article edits: (title, anchor that must occur once, text put after it).
ARTICLES: list[tuple[str, str, str]] = [
    ("Farming", "{{#invoke:Farming|landRanks}}",
     "\nThe fifth column's upgrades have a max level; what raises it:\n"
     + _table("Farming", "landRank", "Land Rank Fifth Column Max Level")),
    ("Farming", "'''Farming Upgrades Calculations can be found [[Farming/Market|HERE]].'''",
     "\n\nEach upgrade's max level is raised by:\n" + _table("Farming", "market", "Market Upgrade Max Level")),
    ("Atom Collider", "{{#invoke:AtomCollider|atoms}}",
     "\n\nEvery atom starts at a max level of {{#invoke:Max Level|base|subject=AtomCollider|name=atom}}; what raises it:\n"
     + _table("AtomCollider", "atom", "Atom Max Level")),
    ("Cooking", "{{#invoke:Cooking|meals}}",
     "\n\nEvery meal starts at a max level of {{#invoke:Max Level|base|subject=Cooking|name=meal}}; what raises it:\n"
     + _table("Cooking", "meal", "Meal Max Level")),
    ("Gaming", "{{#invoke:Gaming|snails}}",
     "\n\nThe Immortal Snail starts at a max level of {{#invoke:Max Level|base|subject=Gaming|name=snail}}; "
     "what raises it:\n" + _table("Gaming", "snail", "Immortal Snail Max Level")),
    ("Coral Reef", "{{#invoke:CoralReef|corals}}",
     "\n\nOne coral's max level is raised:\n" + _table("CoralReef", "coral", "Coral Max Level")),
    ("Breeding", "{{#invoke:Breeding|shinyLevels}}",
     "\n\nA pet's shiny level reaches {{#invoke:Max Level|base|subject=Breeding|name=shiny}}; what raises it:\n"
     + _table("Breeding", "shiny", "Shiny Max Level")),
    ("Upgrade Vault", "{{#invoke:UpgradeVault|upgrades}}",
     "\n\nAn upgrade's max level is raised past its own by:\n" + _table("UpgradeVault", "vault", "Vault Max Level")),
    ("Construction", "===Utilities===\n",
     "The Talent Book Library and the Trapper Drone have a max level; what raises each:\n"
     + _table("Construction", "tower101", "Talent Book Library Max Level") + "\n"
     + _table("Construction", "tower15", "Trapper Drone Max Level") + "\n\n"),
    ("Construction", "===Towers===\n",
     "Every Wizard Tower's max level, and what raises it:\n"
     + _table("Construction", "tower50", "Wizard Tower Max Level") + "\n\n"),
    ("Construction", "===Shrines===\n",
     "Every shrine's max level, and what raises it:\n"
     + _table("Construction", "tower100", "Shrine Max Level") + "\n\n"),
]

#: Article rewrites on the live text: (title, old, new), each ``old`` occurring once.
REWRITES: list[tuple[str, str, str]] = [
    ("Talent Book Library",
     " (+{{#invoke:TalentBookLibrary|figure|least.sources.atom.each}} &times;"
     "{{#invoke:TalentBookLibrary|figure|least.sources.atom.times}})",
     " (+{{#invoke:TalentBookLibrary|figure|least.sources.atom.each}} per level)"),
    ("Talent Book Library",
     "''This results in a minimum book level of {{#invoke:TalentBookLibrary|figure|least.total}}.''",
     "''This results in a minimum book level of {{#invoke:TalentBookLibrary|figure|least.total}},"
     " plus the Oxygen atom's level.''"),
]

#: The data page each article's new text reads, for its render before sending.
READS = {"Farming": "Farming", "Atom Collider": "AtomCollider", "Cooking": "Cooking", "Gaming": "Gaming",
         "Coral Reef": "CoralReef", "Breeding": "Breeding", "Upgrade Vault": "UpgradeVault",
         "Construction": "Construction", "Talent Book Library": "TalentBookLibrary"}

BOLD = "'''"
RED, GREEN, GREY = "background:#fdd", "background:#dfd", "color:#777"


def revision(wiki: Wiki, title: str) -> dict[str, Any]:
    got = wiki._call({"action": "query", "prop": "revisions", "titles": title, "rvprop": "ids|user", "rvlimit": "1"})
    return dict(next(iter(got["query"]["pages"].values()))["revisions"][0])


def floats(value: Any) -> Any:
    """A parsed page with every number a float: the wiki writes a large float back as a whole number."""
    if isinstance(value, dict):
        return {k: floats(v) for k, v in value.items()}
    if isinstance(value, list):
        return [floats(one) for one in value]
    if isinstance(value, int | float) and not isinstance(value, bool):
        return float(value)
    return value


def code(text: str) -> str:
    return "<code>" + html.escape(text).replace("|", "&#124;").replace("{", "&#123;").replace("}", "&#125;") + "</code>"


def line_table(title: str, old: str, new: str) -> str:
    out = [f"=== {title} ===", '{| class="wikitable" style="width:100%"']
    for group in difflib.SequenceMatcher(None, old.splitlines(), new.splitlines()).get_grouped_opcodes(1):
        for tag, a0, a1, b0, b1 in group:
            if tag == "equal":
                out += [line for one in old.splitlines()[a0:a1] for line in (f'|- style="{GREY}"', "| " + code(one))]
                continue
            out += [line for one in old.splitlines()[a0:a1] for line in (f'|- style="{RED}"', "| " + code(one))]
            out += [line for one in new.splitlines()[b0:b1] for line in (f'|- style="{GREEN}"', "| " + code(one))]
        out += ["|-", "| …"]
    return "\n".join(out + ["|}"])


def flat(value: Any, path: str = "") -> dict[str, Any]:
    """A nested value as ``path: leaf`` pairs."""
    if isinstance(value, dict):
        return {k: v for key, one in value.items() for k, v in flat(one, f"{path}.{key}" if path else key).items()}
    if isinstance(value, list) and any(isinstance(one, dict | list) for one in value):
        return {k: v for at, one in enumerate(value) for k, v in flat(one, f"{path}[{at}]").items()}
    return {path: value}


def data_table(title: str, live: dict[str, Any], new: dict[str, Any]) -> tuple[str, list[str]]:
    """The rows whose max level changes, old against new, and any other change, by table."""
    out, other = [f"=== {title} ===", f"Live from {live.get('_generated', {}).get('from')}, new from {VERSION}."], []
    for name in sorted(set(live.get("_tables", {})) | set(new.get("_tables", {}))):
        a, b = live.get("_tables", {}).get(name), new.get("_tables", {}).get(name)
        if floats(a) == floats(b):
            continue
        if name == "max_levels":
            out.append(f"* '''max_levels''' {'added' if a is None else 'changed'}: "
                       + ", ".join(sorted((b or {}).get("values", {}))))
            continue
        if a is None or b is None:
            other.append(f"{name} {'added' if a is None else 'removed'}")
            continue
        before_values, after_values = flat(floats(a.get("values") or {})), flat(floats(b.get("values") or {}))
        moved = [path for path in sorted(set(before_values) | set(after_values))
                 if before_values.get(path) != after_values.get(path)]
        if moved:
            out.append(f"* {BOLD}{name}{BOLD} values:")
            out += [f'** {path}: <span style="{RED}">{before_values.get(path, "—")}</span> → '
                    f'<span style="{GREEN}">{after_values.get(path, "none")}</span>' for path in moved]
        key, field = b.get("key"), MAX_FIELDS.get(name)
        before = {str(row.get(key)): row for row in a.get("rows", [])}
        after = {str(row.get(key)): row for row in b.get("rows", [])}
        rows, changed = [], []
        for row_key in list(dict.fromkeys([*before, *after])):
            old_row, new_row = before.get(row_key), after.get(row_key)
            if floats(old_row) == floats(new_row):
                continue
            fields = sorted({f for f in (old_row or {}) | (new_row or {})
                             if floats((old_row or {}).get(f)) != floats((new_row or {}).get(f))})
            changed.extend(fields)
            if field and (field in fields or old_row is None):
                rows.append(f'|-\n| {row_key} || <span style="{RED}">{(old_row or {}).get(field, "—")}</span>'
                            f' || <span style="{GREEN}">{(new_row or {}).get(field, "no cap") if new_row else "—"}</span>')
        out.append(f"* '''{name}''': {len(rows)} row(s) change their max; fields changed: "
                   + ", ".join(sorted(set(changed))))
        if rows:
            out += ['{| class="wikitable mw-collapsible"', f"! {key} !! Live !! New", *rows, "|}"]
        unintended = set(changed) - {field, "ownMaxLevel", "own_max_level", "total_cost", "totalCost", "days"}
        if unintended:
            other.append(f"{name}: {', '.join(sorted(unintended))}")
    return "\n".join(out), other


def main(out: str, changes: bool, go: bool) -> None:
    wiki, source = Wiki(DEFAULT_API), Source.for_version(Version(VERSION))
    sections, saves = ["Red is removed, green added. Nothing here is live until it is sent."], []
    sections.append("== Data pages ==")
    data_text: dict[str, str] = {}
    for subject in SUBJECTS:
        page = subject(source, VERSION).page()
        Path(out, f"{subject.__name__}-data.json").write_text(page.text, encoding="utf-8")
        live = json.loads(wiki.read(page.title) or "{}")
        drawn, other = data_table(page.title, live, json.loads(page.text))
        sections.append(drawn)
        print(page.title, "OTHER CHANGES:" if other else "only max levels", other)
        data_text[subject.wiki_name()] = page.text
        saves.append((page.title, page.text, revision(wiki, page.title),
                      "Max levels raised by their sources, drawn from the game (1.23)"))
    sections.append("== Modules ==")
    for title, old, new in MODULES:
        live = wiki.read(title)
        if old is None:
            text = (HERE / new).read_text(encoding="utf-8")
        else:
            assert live.count(old) == 1, f"{title}: anchor found {live.count(old)} times"
            text = live.replace(old, new, 1)
        rev = revision(wiki, title)
        sections.append(line_table(f"{title} (rev {rev['revid']}, last edited by {rev['user']})", live, text))
        saves.append((title, text, rev, "Max levels: a level box stops at the max level its sources reach"))
    sections.append("== Articles ==")
    texts: dict[str, str] = {}
    for title, anchor, new_text in [(t, a, a + add) for t, a, add in ARTICLES] + REWRITES:
        live = texts.get(title) or wiki.read(title)
        assert live.count(anchor) == 1, f"{title}: {anchor!r} found {live.count(anchor)} times"
        texts[title] = live.replace(anchor, new_text, 1)
    for title, text in texts.items():
        live, rev = wiki.read(title), revision(wiki, title)
        sections.append(line_table(f"{title} (rev {rev['revid']}, last edited by {rev['user']})", live, text))
        saves.append((title, text, rev, "What raises the max levels here, drawn from the game"))
        if title in READS:
            html_ = wiki.rendered_with(title, text, f"Module:{READS[title]}/data.json", data_text[READS[title]], "json")
            print(title, {"errors": html_.count('class="error"') + html_.count("scribunto-error"),
                          "leaked": html_.count("{{"), "redlinks": html_.count('class="new"'),
                          "bad number": html_.count("BAD NUMBER"), "max tables": html_.count("Max Level<")})
    Path(out, "max-level-changes.wiki").write_text("\n\n".join(sections), encoding="utf-8")
    if not (changes or go):
        return
    wiki.log_in(*upload.credentials(None, None))
    if changes:
        wiki.edit(CHANGES, "\n\n".join(sections), "Max levels: the change list")
        print("saved", CHANGES)
    if not go:
        return
    for title, text, rev, summary in saves:
        if revision(wiki, title)["revid"] != rev["revid"]:
            raise SystemExit(f"{title} moved")
        wiki.edit(title, text, summary)
        print("saved", title)
    wiki._call({"action": "purge", "titles": "|".join(texts)}, post=True)
    for title in texts:
        html_ = wiki.rendered(title)
        print(title, {"errors": html_.count('class="error"') + html_.count("scribunto-error"),
                      "leaked": html_.count("{{"), "max tables": html_.count("Max Level<")})


if __name__ == "__main__":
    main(sys.argv[1], "--changes" in sys.argv, "--go" in sys.argv)

