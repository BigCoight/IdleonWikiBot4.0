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

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field, Noted
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.misc.colosseum_chest_repo import ColosseumChestRepo
from idleonwikibot.repos.misc.colosseum_repo import ColosseumRepo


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
PER_ROW = 4


def _merged(wave: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """A wave's monsters, each once, in the order they first come, their groups added."""
    count: dict[str, float] = {}
    for group in wave:
        count[group["enemy"]] = count.get(group["enemy"], 0) + float(group["count"])
    return [{"kind": "enemy", "enemy": enemy, "count": total, "total_file": None} for enemy, total in count.items()]


def _enemy(at: int) -> Any:
    """Enemy column ``at``: each monster as {{Enemy}}, or the text a note gives in
    its place (``enemies|<name>|shown=``) for one the wiki has no page for; under
    the waves, the colosseum's total."""
    return col.list_of(f"Enemy {at}", f"e{at}", id=f"enemy{at}", each=col.choose(by=Field("kind"), kinds={
        "enemy": col.amount(field="count", after="x ", then=[
            col.template(None, "Enemy", "{enemy}", noted=Noted("shown", table="enemies", key="enemy"))]),
        "total": col.amount(field="count", after="x ", then=[
            col.picture(file=lambda entry: entry["total_file"] or "", id="total", link=False)]),
    }))


class Colosseum(Subject):
    """Every colosseum's waves and chests, one colosseum a call (name=)."""

    waves = Table(
        "wave_rows", key="wave", caption="{name} Colosseum Waves", filters=["name"], form="upgrade",
        sortable=True, collapsible=True, style="width:100%;",
        columns=[col.plain("Wave", "wave", align="center"), *(_enemy(at) for at in range(1, PER_ROW + 1))],
    )
    # By score; a tie keeps the game's kinds in order. A chest's name is the
    # wiki's: a note's name= on the chests table, its mark= after the reward.
    thresholds = Table(
        "chest_rows", key="chest_key", caption="Point Thresholds", filters=["name"], form="table", head=False,
        title=False,
        style="min-width:300px;",
        columns=[
            # A plain cell, as the table has always classed it, not a picture cell.
            col.picture("Chest", file="{chest}.png", id="chest", size=50, link=False, role="plain",
                        noted=Noted("name", table="chests", key="chest", format="{}.png")),
            col.amount("Score", "score", bold=True),
            col.plain("Reward", "ordinal", id="reward", then=[
                col.link(field="chest", before=" ", noted=Noted("name", table="chests", key="chest"),
                         to=Noted("name", table="chests", key="chest", format="#{}")),
                col.plain(noted=Noted("mark", table="chests", key="chest")),
            ]),
        ],
    )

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

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Colosseum`` reads until its tables are drawn from ``_tables``."""
        return {"colosseums": _colosseums(self.source)}
