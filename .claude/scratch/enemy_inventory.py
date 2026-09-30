"""Every enemy article against the 1.22 repositories. Read-only.

    python .claude/scratch/enemy_inventory.py <fetch-dir>

Reads what `enemy_fetch.py` cached and writes `inventory.json` beside it: per
page, the monster it matches, each infobox field against the game, each drop
row against `MonsterDropRepo` and `DropTableRepo`, and the text outside the
infobox and the drop block.
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys

sys.path.insert(0, "../IdleonWikiBot4.0")
sys.path.insert(0, ".")
from idleonwikibot.core.wiki import drops as drops_module  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.models.enums.drop_kind import DropKind  # noqa: E402
from idleonwikibot.repos.enemy.drop_table_repo import DropTableRepo  # noqa: E402
from idleonwikibot.repos.enemy.enemy_repo import EnemyRepo  # noqa: E402
from idleonwikibot.repos.enemy.monster_map_repo import MonsterMapRepo  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

DIR = pathlib.Path(sys.argv[1])
SECTIONS = pathlib.Path("C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot4.0/generated/sections")
source = Source.for_version(Version("1.22", sections_root=SECTIONS))
pages = json.loads((DIR / "pages.json").read_text(encoding="utf-8"))
embedded = json.loads((DIR / "embedded.json").read_text(encoding="utf-8"))

DROP_CALL = re.compile(r"\{\{\s*(DropTable(?:/(?:head|coin|card|talent|append|recipe))?)\s*[|}]")


def closes_at(text: str, start: int) -> int:
    depth, at = 0, start
    while at < len(text) - 1:
        pair = text[at:at + 2]
        if pair == "{{":
            depth += 1
            at += 2
        elif pair == "}}":
            depth -= 1
            at += 2
            if depth == 0:
                return at
        else:
            at += 1
    raise ValueError(f"unclosed call at {start}")


def split(call: str) -> tuple[list[str], dict[str, str]]:
    inner = call[2:-2]
    parts, depth, square, start, at = [], 0, 0, 0, 0
    while at < len(inner):
        two = inner[at:at + 2]
        if two in ("{{", "}}", "[[", "]]"):
            if two == "{{":
                depth += 1
            elif two == "}}":
                depth -= 1
            elif two == "[[":
                square += 1
            else:
                square -= 1
            at += 2
            continue
        if inner[at] == "|" and depth == 0 and square == 0:
            parts.append(inner[start:at])
            start = at + 1
        at += 1
    parts.append(inner[start:])
    positional, named = [], {}
    for part in parts[1:]:
        key, eq, value = part.partition("=")
        if eq and re.fullmatch(r"\s*[\w\s]+\s*", key) and not key.strip().isdigit():
            named[key.strip()] = value.strip()
        else:
            positional.append(part.strip())
    return positional, named


def calls(text: str, name: str) -> list[tuple[int, int]]:
    out = []
    for found in re.finditer(r"\{\{\s*" + re.escape(name) + r"\s*[|}\n]", text):
        out.append((found.start(), closes_at(text, found.start())))
    return out


def num(value: str) -> float | None:
    try:
        return float(value.replace(",", ""))
    except (ValueError, AttributeError):
        return None


# --- the game's side -------------------------------------------------------
enemies = source.repo(EnemyRepo)
tables = source.repo(DropTableRepo)
maps = source.repo(MonsterMapRepo)
areas: dict[str, list[str]] = collections.defaultdict(list)
for entry in maps.as_list:
    name = str(entry.map.name)
    if name not in areas[str(entry.enemy)]:
        areas[str(entry.enemy)].append(name)

by_title: dict[str, list[str]] = collections.defaultdict(list)
for key, _enemy in enemies.items():
    by_title[source.enemy_name(key)].append(key)


def game_drop(drop) -> dict:
    kind = drop.kind
    if kind is DropKind.Card:
        name = "Card"
    elif kind is DropKind.Coin:
        name = "Coin"
    elif kind is DropKind.Talent:
        name = source.talent_at(drops_module._talent_index(int(drop.quantity)))
    elif kind is DropKind.Recipe:
        tab = int(drop.item.removeprefix("SmithingRecipes") or 0)
        name = source.recipe_at(tab, int(drop.quantity))
    elif kind is DropKind.SubTable:
        name = drop.item
    else:
        name = source.item_name(drop.item)
    return {"kind": str(kind), "name": name, "chance": float(drop.chance),
            "quantity": float(drop.quantity), "quest": drop.quest_link or ""}


def wiki_drop(tpl: str, positional: list[str], named: dict[str, str]) -> dict:
    get = lambda i: positional[i] if i < len(positional) else ""  # noqa: E731
    special = named.get("special", "")
    if tpl == "DropTable/coin":
        return {"kind": "Coin", "name": "Coin", "quantity": num(get(0)), "chance": num(get(1)), "special": special}
    if tpl == "DropTable/card":
        return {"kind": "Card", "name": "Card", "quantity": 1.0, "chance": num(get(0)), "special": special}
    if tpl == "DropTable/talent":
        return {"kind": "Talent", "name": get(0), "quantity": 1.0, "chance": num(get(1)), "special": special}
    if tpl == "DropTable/recipe":
        return {"kind": "Recipe", "name": get(1), "quantity": 1.0, "chance": num(get(2)), "special": special,
                "tab": get(0)}
    if tpl == "DropTable/append":
        return {"kind": "SubTable", "name": get(0) or named.get("appendsource", ""), "chance": num(get(1) or named.get("chance", "")),
                "quantity": num(get(2)) if get(2) else 1.0, "special": special}
    item = named.get("item") or get(0)
    return {"kind": named.get("itemtype", "Item"), "name": item,
            "chance": num(named.get("dropchance") or get(1)), "quantity": num(named.get("quantity") or get(2)),
            "special": special, "extra": {k: v for k, v in named.items() if k not in ("item", "dropchance", "quantity", "special")}}


def close(a: float | None, b: float | None) -> bool:
    if a is None or b is None:
        return a is b
    return abs(a - b) <= 1e-9 + 1e-6 * max(abs(a), abs(b))


def compare_drops(wiki: list[dict], game: list[dict]) -> dict:
    """Row-for-row by (kind, name), in order, with what differs."""
    left = list(game)
    matched, wiki_only, differ = [], [], []
    for row in wiki:
        hit = next((g for g in left if g["kind"] == row["kind"] and g["name"].lower() == (row["name"] or "").lower()), None)
        if hit is None:
            wiki_only.append(row)
            continue
        left.remove(hit)
        diffs = {}
        if not close(row["chance"], hit["chance"]):
            diffs["chance"] = (row["chance"], hit["chance"])
        if row["kind"] not in ("Card", "Talent", "Recipe") and not close(row["quantity"], hit["quantity"]):
            diffs["quantity"] = (row["quantity"], hit["quantity"])
        if bool(row.get("special")) != bool(hit["quest"]):
            diffs["gate"] = (row.get("special"), hit["quest"])
        (differ if diffs else matched).append({"name": row["name"], "kind": row["kind"], **({"diff": diffs} if diffs else {})})
    return {"matched": len(matched), "differ": differ, "wiki_only": wiki_only, "game_only": left,
            "order_same": [r["name"].lower() for r in wiki if r["name"]] == [g["name"].lower() for g in game][:len(wiki)]}


FIELDS = {
    "attack": lambda d, e: d.damages[0] if d.damages else None,
    "health": lambda d, e: d.monster_hp_total,
    "defence": lambda d, e: d.defence,
    "speed": lambda d, e: d.move_speed,
    "exp": lambda d, e: d.exp_given,
    "respawn": lambda d, e: d.respawn_time,
}


def pick(title: str) -> str | None:
    found = by_title.get(title, [])
    if not found:
        return None
    # Prefer the one with a navigation entry, then drops, then the first.
    ranked = sorted(found, key=lambda k: (enemies.get(k).navigation is None, enemies.get(k).drops is None))
    return ranked[0]


inventory: dict[str, dict] = {}
wanted = sorted(set(embedded["Template:InfoEnemy"]) | set(embedded["Template:DropTable/head"])
                | set(embedded["Template:Boss"]) | set(embedded["Template:DropTable"]))
for title in wanted:
    page = pages.get(title) or {}
    text = page.get("text", "")
    if not text:
        continue
    record: dict = {"bytes": len(text.encode("utf-8")), "user": page.get("user"), "revid": page.get("revid")}
    key = pick(title)
    record["internal"] = key
    record["candidates"] = by_title.get(title, [])
    spans = []
    for name in ("InfoEnemy", "Boss"):
        for start, end in calls(text, name):
            spans.append((start, end))
            positional, named = split(text[start:end])
            record[name] = named
    if key and "InfoEnemy" in record:
        e = enemies.get(key)
        d = e.details
        checks = {}
        for field, getter in FIELDS.items():
            wiki_value = record["InfoEnemy"].get(field)
            game_value = getter(d, e) if d else None
            checks[field] = {"wiki": wiki_value, "game": game_value,
                             "same": close(num(wiki_value or ""), float(game_value) if game_value is not None else None)}
        wiki_area = [a.strip() for a in record["InfoEnemy"].get("area", "").split(",") if a.strip()]
        checks["area"] = {"wiki": wiki_area, "game": areas.get(key, []), "same": sorted(wiki_area) == sorted(areas.get(key, []))}
        world = e.map_data.world if e.map_data else None
        checks["world"] = {"wiki": record["InfoEnemy"].get("world"), "game": world, "same": record["InfoEnemy"].get("world") == world}
        nav = e.navigation
        for field, value in (("nextenemy", nav.next if nav else None), ("prevenemy", nav.prev if nav else None),
                             ("crystalname", nav.crystal_name if nav else None)):
            named_value = source.enemy_name(value) if value else value
            checks[field] = {"wiki": record["InfoEnemy"].get(field), "game": named_value,
                             "same": (record["InfoEnemy"].get(field) or None) == (named_value or None)}
        record["checks"] = checks
    # Drop rows, in page order.
    rows = []
    first = last = None
    for found in DROP_CALL.finditer(text):
        start = found.start()
        if any(s <= start < e_ for s, e_ in spans):
            continue
        end = closes_at(text, start)
        spans.append((start, end))
        first = start if first is None else first
        last = end
        tpl = found.group(1)
        if tpl == "DropTable/head":
            continue
        positional, named = split(text[start:end])
        rows.append({"tpl": tpl, **wiki_drop(tpl, positional, named)})
    record["rows"] = rows
    if key:
        e = enemies.get(key)
        game = [game_drop(d) for d in (e.drops.drops if e.drops else [])]
        record["game_rows"] = len(game)
        record["compare"] = compare_drops(rows, game)
    elif title in tables.keys() if hasattr(tables, "keys") else False:
        pass
    table = tables.get(title)
    if table is not None:
        game = [game_drop(d) for d in table.drops]
        record["table"] = True
        record["game_rows"] = len(game)
        record["compare"] = compare_drops(rows, game)
    # The rest of the page: everything not inside a claimed call.
    spans.sort()
    rest, at = [], 0
    for start, end in spans:
        rest.append(text[at:start])
        at = max(at, end)
    rest.append(text[at:])
    other = "".join(rest)
    record["rest_bytes"] = len(other.strip().encode("utf-8"))
    record["rest"] = other.strip()
    record["other_calls"] = sorted(set(re.findall(r"\{\{\s*([^|{}\n]+?)\s*[|}]", other)))
    inventory[title] = record

(DIR / "inventory.json").write_text(json.dumps(inventory, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
print(f"{len(inventory)} pages inventoried")
