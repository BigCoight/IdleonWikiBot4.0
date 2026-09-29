"""Build Data:Tasks Notes from the live Tasks pages: every editor-written cell, word for word.

Each `{{Tasks/head|<name>}}` block on a world's page is paired with the game's
task of that name (or, for Daily Tasks, each row with the daily task of that
name); each row's Notes argument becomes a TasksNote line. Each merit shop row
gives its picture and Notes as a TasksNote line for its position.

Differences between the live rows and the game's (rewards, thresholds, a task
or row the game does not hold) are printed for the report, not carried.

    python .claude/scratch/tasks_notes_build.py DATA.json OUT.wiki
"""

from __future__ import annotations

import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402

WORLDS = ["Blunder Hills", "Yum Yum Desert", "Frostbite Tundra", "Hyperion Nebula",
          "Smolderin' Plateau", "Spirited Valley", "Shimmerfin Deep"]

HEAD = """{{MessageBox
| label = PEOPLE
| class = info
| title = Editor-maintained. IdleonWikiBot never writes this page.
| content = Anything the task board's tables need that the game does not state. [[Module:Tasks]] reads this page's text: saving it updates every table that draws the row.
}}

One <code>{{tl|TasksNote}}</code> per line. The first argument is the Tasks
page's world (<code>Blunder Hills</code>, <code>Yum Yum Desert</code>, ...);
the second is the task's name as the game spells it, or <code>Merit Shop</code>;
the third is the tier, <code>1</code> for a daily task, or the purchase's place
in the shop. Those three are what the tables join on. See
[[Template:TasksNote]] for the parameters.

== How to add a note ==
# Edit this page.
# Add one line inside the table below, before <code><nowiki>|}</nowiki></code>:
#* the world, as the Tasks page is named;
#* the task's name as the game spells it, or <code>Merit Shop</code>;
#* the tier (1 to 10), <code>1</code> for a daily task, or the purchase's place in the shop (1 is the first);
#* <code>note=</code> for the Notes cell, and for a merit shop purchase <code>image=</code> for its picture's file name, without <code>.png</code>.
# Save. Every table that draws that row shows the note.

Example from this page:
<pre>{{TasksNote|Blunder Hills|Faceless Deathmachine|1|note=Kill 2,000 Monsters}}</pre>

A line that matches no row, or a call missing its closing
<code><nowiki>}}</nowiki></code>, is shown in red under the tables that read this page.

{| class="wikitable sortable"
! World !! Task !! Row !! Note !! Picture
"""


def split_args(body: str) -> list[str]:
    """A call's arguments, split at the pipes outside links and templates."""
    parts, depth, start, at = [], 0, 0, 0
    while at < len(body):
        pair = body[at:at + 2]
        if pair in ("[[", "{{"):
            depth += 1
            at += 2
            continue
        if pair in ("]]", "}}"):
            depth -= 1
            at += 2
            continue
        if body[at] == "|" and depth == 0:
            parts.append(body[start:at])
            start = at + 1
        at += 1
    parts.append(body[start:])
    return parts


def calls(text: str, name: str) -> list[tuple[int, int, list[str]]]:
    """Every call to template `name`: (start, end, arguments)."""
    out = []
    at = 0
    opener = "{{" + name + "|"
    while True:
        s = text.find(opener, at)
        if s < 0:
            return out
        depth, i = 0, s
        while i < len(text) - 1:
            pair = text[i:i + 2]
            if pair == "{{":
                depth += 1
                i += 2
            elif pair == "}}":
                depth -= 1
                i += 2
                if depth == 0:
                    break
            else:
                i += 1
        out.append((s, i, split_args(text[s + len(opener):i - 2])))
        at = i


def blocks(text: str) -> list[tuple[str, int, int]]:
    """Every `{{Tasks/head|name}}` block: its name and span (head to closing `|}`)."""
    out = []
    for s, e, args in calls(text, "Tasks/head"):
        close = text.find("\n|}", e)
        out.append((args[0].strip(), s, close + 3))
    return out


def key(name: str) -> str:
    """A task's name for matching: no case, no apostrophes or punctuation."""
    return re.sub(r"[^a-z0-9 ]", "", name.lower().replace("’", "")).replace("  ", " ").strip()


def closest(name: str, text: str, rows: dict[str, dict], paired: list[str]) -> dict | None:
    """The game's row a live row names, where the wiki spells it differently.

    The closest name at 0.75 or better; failing that, the closest text at 0.7
    or better (the game's `{` read as any number). Every pairing made here is
    printed, so the report names it.
    """
    def ratio(a: str, b: str) -> float:
        return SequenceMatcher(None, a, b).ratio()
    best = max(rows.values(), key=lambda row: ratio(key(name), key(row["name"])), default=None)
    if best is not None and ratio(key(name), key(best["name"])) >= 0.75:
        paired.append(f"{name!r} -> {best['name']!r} (name)")
        return best
    plain = re.sub(r"[\d,.]+", "", text.lower())
    best = max(rows.values(), key=lambda row: ratio(plain, re.sub(r"[{}\d,.]", "", row["text"].lower())), default=None)
    if best is not None and ratio(plain, re.sub(r"[{}\d,.]", "", best["text"].lower())) >= 0.7:
        paired.append(f"{name!r} -> {best['name']!r} (text)")
        return best
    return None


def main() -> None:
    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    w = Wiki(DEFAULT_API)
    pages = w.read_many([f"Tasks/{name}" for name in WORLDS])
    lines: list[str] = []
    differences: list[str] = []
    paired: list[str] = []
    kept: list[str] = []
    for world in data["worlds"]:
        title = WORLDS[world["world"]]
        text = pages[f"Tasks/{title}"] or ""
        tasks = {key(task["name"]): task for task in world["tasks"]}
        dailies = {key(daily["name"]): daily for daily in world["dailies"]}
        for name, s, e in blocks(text):
            rows = [args for _, _, args in calls(text[s:e], "Tasks/row")]
            if name == "Daily Tasks":
                for args in rows:
                    daily = dailies.get(key(args[0])) or closest(args[0].strip(), args[1] if len(args) > 1 else "", dailies, paired)
                    if daily is None:
                        differences.append(f"{title}: daily task {args[0].strip()!r} is not in the game")
                        note = args[4].strip() if len(args) > 4 else ""
                        if note:
                            kept.append(f"<!-- {title}: the daily task {args[0].strip()!r} is not in the game's "
                                        f"list; its note, kept word for word:\n{note}\n-->")
                        continue
                    if len(args) > 2 and args[2].strip() not in (str(daily["points"]),):
                        differences.append(f"{title}: {daily['name']}: points {args[2].strip()!r} -> {daily['points']}")
                    note = args[4].strip() if len(args) > 4 else ""
                    if note:
                        lines.append(f"{{{{TasksNote|{title}|{daily['name']}|1|note={note}}}}}")
                continue
            first = [args for _, _, args in calls(text[s:e], "Tasks/row")]
            task = tasks.get(key(name)) or closest(name, first[0][1] if first and len(first[0]) > 1 else "", tasks, paired)
            if task is None:
                differences.append(f"{title}: task {name!r} is not in the game")
                continue
            for args in rows:
                tier = int(args[0].strip())
                game = next((t for t in task["tiers"] if t["tier"] == tier), None)
                if game is None:
                    differences.append(f"{title}: {task['name']} tier {tier} is not in the game")
                    continue
                if args[2].strip() != str(game["points"]) or args[3].strip() != str(game["merits"]):
                    differences.append(f"{title}: {task['name']} {tier}: rewards {args[2].strip()}/{args[3].strip()} -> "
                                       f"{game['points']}/{game['merits']}")
                note = args[4].strip() if len(args) > 4 else ""
                if note:
                    lines.append(f"{{{{TasksNote|{title}|{task['name']}|{tier}|note={note}}}}}")
        shop = [args for _, _, args in calls(text, "Meritshop/row")]
        for position, args in enumerate(shop, start=1):
            if position > len(world["shop"]):
                differences.append(f"{title}: merit shop row {position} is not in the game")
                continue
            game = world["shop"][position - 1]
            image = args[0].strip()
            note = args[4].strip() if len(args) > 4 else ""
            if args[2].strip() != f"{game['cost']:g}" or args[3].strip() != f"{game['maxPurchases']:g}":
                differences.append(f"{title}: merit shop {position}: cost/tiers {args[2].strip()}/{args[3].strip()} -> "
                                   f"{game['cost']:g}/{game['maxPurchases']:g}")
            # The picture is drawn from the game (Module:Tasks' SHOP_FILES), so
            # only the Notes cell is the editors'.
            del image
            if note:
                lines.append(f"{{{{TasksNote|{title}|Merit Shop|{game['position'] + 1}|note={note}}}}}")
    print(f"{len(lines)} note lines")
    for one in paired:
        print("  paired " + one)
    for one in differences:
        print("  " + one)
    Path(sys.argv[2]).write_text(HEAD + "\n".join(lines + kept) + "\n|}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
