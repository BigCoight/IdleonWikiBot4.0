"""``Module:Colosseum/data.json``: each colosseum's waves and its chests' scores.

`ColosseumRepo` holds the waves as the game sends them, a wave being groups of
one monster each; `ColosseumChestRepo` the score each chest needs, run from the
code that spawns it. **A wave's groups are published as the game holds them**:
two groups of one monster are two groups, and a table that shows a monster once
adds them up itself.

The keys the unconverted ``Module:Colosseum`` reads (colosseums) are published
beside the declared tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.overrides.constants import wiki_choice
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.world_1.colosseum.colosseum_chest_repo import ColosseumChestRepo
from idleonwikibot.repos.world_1.colosseum.colosseum_repo import ColosseumRepo


def _colosseums(source: Source) -> list[dict[str, Any]]:
    chests = source.repo(ColosseumChestRepo).as_list
    return [
        {
            "name": name,
            "waves": [
                [{"enemy": source.enemy_name(one.monster), "count": one.quantity} for one in wave]
                for wave in arena.waves
            ],
            "chests": [
                {"chest": one.chest, "order": one.order, "score": one.score}
                for one in chests
                if one.colosseum == name
            ],
        }
        for name, arena in source.repo(ColosseumRepo).items()
    ]


#: The order a chest's reward is given in, by its place among its kind's.
ORDINALS = ("First", "Second", "Third", "Fourth", "Fifth")

#: The waves screen lists four monsters a row; a wave of more stacks the rest
#: under them in the same columns.
PER_ROW = wiki_choice(4, why="how many monsters a row of the wiki's wave table holds, as the waves screen lays them out")


def _merged(wave: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """A wave's monsters, each once, in the order they first come, their groups added."""
    count: dict[str, float] = {}
    for group in wave:
        count[group["enemy"]] = count.get(group["enemy"], 0) + float(group["count"])
    return [{"kind": "enemy", "enemy": enemy, "count": total, "total_file": None} for enemy, total in count.items()]


class Colosseum(Subject):
    """Every colosseum's waves and chests, one colosseum a call (name=)."""

    place = Place("Colosseum")

    waves = Table("wave_rows", key="wave", filters=("name",))
    # By score; a tie keeps the game's kinds in order. A chest's name is the
    # wiki's: a note's name= on the chests table, its mark= after the reward.
    thresholds = Table("chest_rows", key="chest_key", filters=("name",), files={"chest_file": "{chest}.png"})

    def wave_rows(self) -> list[dict[str, Any]]:
        out = []
        for arena in _colosseums(self.source):
            total = 0.0
            for number, wave in enumerate(arena["waves"], 1):
                row: dict[str, Any] = {"name": arena["name"], "wave": str(number)}
                columns: list[list[dict[str, Any]]] = [[] for _ in range(PER_ROW)]
                for at, monster in enumerate(_merged(wave)):
                    total += monster["count"]
                    columns[at % PER_ROW].append(monster)
                out.append(row | {f"e{at}": entries for at, entries in enumerate(columns, 1)})
            out.append({"name": arena["name"], "wave": "Total",
                        "e1": [{"kind": "total", "enemy": None, "count": total,
                                "total_file": f"{arena['name']}_Colosseum.png"}],
                        "e2": [], "e3": [], "e4": []})
        return out

    def chest_rows(self) -> list[dict[str, Any]]:
        out = []
        for arena in _colosseums(self.source):
            chests = sorted(arena["chests"], key=lambda one: (one["score"], one["chest"], one["order"]))
            for one in chests:
                order = int(one["order"])
                out.append({
                    "name": arena["name"], "chest": one["chest"], "chest_key": f"{one['chest']} {order}",
                    "score": one["score"],
                    "ordinal": ORDINALS[order] if order < len(ORDINALS) else str(order + 1),
                })
        return out
