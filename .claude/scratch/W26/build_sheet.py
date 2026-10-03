"""Builds the review sheet's wikitext (User:BigCoight/sandbox/Card Review):
one sample card from every bot table, grouped by the form it draws.

Each module|function pair invoked on an article (invokes.json, written by
invokes.py) is one entry, with the first article's arguments; the item-page
tables drawn through wrapper templates are added by hand (EXTRA). Each entry
is drawn once with scribunto-console through the review module (saves
nothing) to learn its form: board, upgrade, numbers or table. An entry that
draws no bot table, or fails, is listed in sheet_skipped.json and left off.

    python .claude/scratch/W26/build_sheet.py   -> sheet.wiki, sheet_skipped.json
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from idleonwikibot.core.wiki import upload  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

HERE = Path(__file__).parent
REVIEW = (HERE / "Module_GameTable_review.lua").read_text(encoding="utf-8")

# Tables drawn through a wrapper template or from the page's own title, with
# arguments that name what the article's title would have.
EXTRA = {
    "Bosses|drops": ("Amarok", "|boss=Amarok"),
    "Bosses|spawns": ("Secrets", "|boss=Mutated Mush"),
    "Bosses|showdowns": ("Emperor", "|boss=Emperor"),
    "CardTable|render": ("Cards", "|category=Blunder Hills"),
    "ItemTable|render": ("Trophies", "|type=Trophy|caption=Trophies|groups=main"),
    "ItemUsedIn|render": ("Copper Bar", "|CopperBar"),
    "SetTable|render": ("Equipment Sets", "|set=Copper|image=Copper Platebody"),
    "SkillMastery|draw": ("Alchemy", "|Alchemy"),
}
OVERRIDES = {
    "Anvil|tab": "|tab=1",
}
# Cards that list what something costs: the quantity rule's tables.
RECIPES = {"Anvil|tab", "Dungeon|summonItems", "Events|box", "Events|prizes"}
# Tables drawn inside a tabber: the console returns the tabber's strip marker,
# so their form is the one a live render shows.
TABBED = {"Arcade|buckets": "numbers", "Bosses|drops": "numbers", "Breeding|mobs": "numbers", "Farming|crops": "numbers"}
# Tables drawn through a template's own invoke, which loads the live stylesheet
# and would override the draft on the whole sheet.
LIVE_ONLY = {"Bosses|drops"}
KINDS = [
    ("recipe", "Recipe cards", "Cards listing what an item costs: quantity before the item, the source last."),
    ("upgrade", "Upgrade cards", "Tables with a text column: a grid of cards at every width."),
    ("numbers", "Number cards", "Tables of names and numbers: a table on a desktop, cards at 850 px or less."),
    ("board", "Boards", "A game's board: its shape on every screen, numbered tiles and a key on a phone."),
    ("table", "Tables", "Tables kept as tables (form table): one row each."),
]


def split_args(text: str) -> list[str]:
    """Top-level |-separated arguments, nested {{ }} and [[ ]] kept whole."""
    out, depth, current = [], 0, ""
    at = 0
    while at < len(text):
        two = text[at:at + 2]
        if two in ("{{", "[["):
            depth += 1
            current += two
            at += 2
            continue
        if two in ("}}", "]]"):
            depth -= 1
            current += two
            at += 2
            continue
        if text[at] == "|" and depth == 0:
            out.append(current)
            current = ""
        else:
            current += text[at]
        at += 1
    out.append(current)
    return [one for one in out[1:]] if text.startswith("|") else out


def lua_string(text: str) -> str:
    level = 0
    while f"]{'=' * level}]" in text:
        level += 1
    return f"[{'=' * level}[{text}]{'=' * level}]"


def lua_args(module: str, fn: str, args: str) -> str:
    pairs = [f"gt_module = {lua_string(module)}", f"gt_fn = {lua_string(fn)}"]
    position = 0
    for one in split_args(args) if args else []:
        if "=" in one and not one.split("=", 1)[0].strip().startswith(("{", "[")):
            key, value = one.split("=", 1)
            pairs.append(f"[ {lua_string(key.strip())} ] = {lua_string(value.strip())}")
        else:
            position += 1
            pairs.append(f"[ {position} ] = {lua_string(one.strip())}")
    return ", ".join(pairs)


def kind_of(drawn: str) -> str | None:
    if 'class="gt-cards' in drawn:
        return "board"
    if 'class="gt-up' in drawn:
        return "upgrade"
    if "gt-ncards" in drawn:
        return "numbers"
    if "gt-table" in drawn:
        return "table"
    return None


def main() -> None:
    invokes = json.loads((HERE / "invokes.json").read_text(encoding="utf-8"))
    entries = {pair: (calls[0][0], OVERRIDES.get(pair, calls[0][1])) for pair, calls in invokes.items()}
    entries.update(EXTRA)
    w = Wiki(DEFAULT_API)
    w.log_in(*upload.credentials(None, None))
    token = w._call({"action": "query", "meta": "tokens"})["query"]["tokens"]["csrftoken"]
    live = REVIEW.replace("local DRAFT = true", "local DRAFT = false")
    grouped: dict[str, list] = {key: [] for key, _, _ in KINDS}
    skipped = {}
    for pair in sorted(entries):
        page, args = entries[pair]
        module, fn = pair.split("|")
        question = f"=p.card(mw.getCurrentFrame():newChild{{title = 'Card Review', args = {{{lua_args(module, fn, args)}}}}})"
        got = w._call({"action": "scribunto-console", "title": "Module:GameTable/review", "content": live,
                       "question": question, "token": token, "clear": "1"}, post=True)
        drawn = str(got.get("return", "")) if got.get("type") == "normal" else ""
        kind = TABBED.get(pair) or kind_of(drawn)
        if got.get("type") != "normal" or "Module:GameTable/review:" in drawn or kind is None:
            skipped[pair] = (got.get("message") or re.sub(r"<[^>]+>", "", drawn))[:160]
            print("skip", pair, skipped[pair][:80], flush=True)
            continue
        if pair in LIVE_ONLY:
            skipped[pair] = "loads the live stylesheet through its own invoke; joins after publishing"
            continue
        grouped["recipe" if pair in RECIPES else kind].append((pair, page, args))
        print(kind, pair, flush=True)
    lines = [
        "One sample card from every table the bot draws through [[Module:GameTable]], through the real modules"
        " and stylesheet ([[Module:GameTable/review]]). Read it once on a phone and once on a desktop; each comment"
        " becomes a rule in the style list and is applied to every table of its kind.",
        "",
    ]
    for key, title, note in KINDS:
        if not grouped[key]:
            continue
        lines += [f"== {title} ==", f"''{note}'' ({len(grouped[key])} tables)", ""]
        for pair, page, args in grouped[key]:
            module, fn = pair.split("|")
            shown = f" <code><nowiki>{args}</nowiki></code>" if args else ""
            lines += [
                f"=== {module} · {fn} ===",
                f"<small>[[{page}]] · [[Module:{module}]]{shown}</small>",
                "{{#invoke:GameTable/review|card|gt_module=" + module + "|gt_fn=" + fn + args + "}}",
                "",
            ]
    (HERE / "sheet.wiki").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    (HERE / "sheet_skipped.json").write_text(json.dumps(skipped, indent=1, ensure_ascii=False), encoding="utf-8")
    print({key: len(v) for key, v in grouped.items()}, len(skipped), "skipped")


if __name__ == "__main__":
    main()
