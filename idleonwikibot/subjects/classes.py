"""``Module:Classes/data.json``: the classes' family bonuses, and the class pages' tables.

- **Family bonuses** (`GameClassRepo`): the Family screen's classes in its own
  order (``ClassFamilyBonusDISPorder``), each with the game's text, its curve
  (form, x1, x2) and the class level it counts from. A class the screen lists
  with no bonus of its own -- its text is its name, or ``txt`` -- is left out.
- **Breakpoints** (`FamilyBonusBreakpointRepo`): per class of the family list
  with a ``decay`` bonus, the class level at which the bonus first reaches each
  whole point.
- **The Arcane Cultist's crystal** (`ArcaneCrystalStepFacts`): each multiplier
  step and the total kills on the map it needs.
- **Master classes** (`MasterClassTaskFacts`): each class's Inner Voice line, the
  task it sets, with the master class it promotes into (its last promotion).

The keys the unconverted ``Module:Classes`` reads (family, breakpoints,
arcaneCrystal, arcaneCrystalFormula, masters) are published beside the declared
tables until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.cost_formula import check
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import AtLevel, Subject, Table
from idleonwikibot.repos.misc.arcane_crystal_step_facts import ArcaneCrystalStepFacts
from idleonwikibot.repos.misc.family_bonus_breakpoint_repo import (
    FamilyBonusBreakpointRepo,
)
from idleonwikibot.repos.misc.game_class_repo import GameClassRepo
from idleonwikibot.repos.misc.master_class_task_facts import MasterClassTaskFacts

#: A curve that is text, not a number.
TEXT = "txt"


def _titled(name: str) -> str:
    return " ".join(word.capitalize() for word in name.replace("_", " ").split())


def _family(source: Source) -> list[dict[str, Any]]:
    out = []
    listed = (one for one in source.repo(GameClassRepo).as_list if one.family_bonus_order is not None)
    for one in sorted(listed, key=lambda one: one.family_bonus_order or 0):
        scaling, text = one.family_scaling, str(one.family_bonus).replace("_", " ")
        if scaling is None or scaling.func == TEXT or text.strip() == str(one.name).strip():
            continue
        out.append({
            "class": _titled(str(one.name)), "text": text, "form": scaling.func,
            "x1": scaling.x1, "x2": scaling.x2, "from": one.account_bonus_level,
        })
    return out


def _breakpoints(source: Source, family: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    names = {one.index: _titled(str(one.name)) for one in source.repo(GameClassRepo).as_list}
    listed = {one["class"] for one in family}
    out: dict[str, list[dict[str, Any]]] = {}
    for one in source.repo(FamilyBonusBreakpointRepo).as_list:
        if names[one.class_index] in listed:
            out.setdefault(names[one.class_index], []).append({"points": one.points, "level": one.level_required})
    return out


def _masters(source: Source) -> list[dict[str, Any]]:
    classes = {one.index: one for one in source.repo(GameClassRepo).as_list}
    out = []
    for one in source.repo(MasterClassTaskFacts).as_list:
        if one.class_id is None:
            continue
        promotions = classes[one.class_id].promotions
        out.append({
            "class": _titled(str(classes[one.class_id].name)),
            "master": _titled(str(classes[promotions[-1]].name)) if promotions else None,
            "line": str(one.line).replace("_", " "),
        })
    return out


#: The game's ``getLOG`` and ``Log2`` of the kills, as the formula language writes them.
_LOG10 = "(log(max(L, 1)) / 2.30259)"
_LOG2 = "(log(max(L, 1)) / log(2))"

#: The crystal's multiplier at ``L`` kills on its map: 1 plus ``ArcaneMapMulti`` in
#: hundredths, before the cap a talent and an Arcane upgrade set.
ARCANE_CRYSTAL_FORMULA = check(
    f"1 + ifless(L, 1, 0, (2 * max(0, {_LOG10} - 3.5) + max(0, {_LOG2} - 12)) * ({_LOG10} / 2.5)"
    f" + min(2, L / 1000) + max(5 * ({_LOG10} - 5), 0)) / 100"
)


#: The family bonuses' curve kinds ``Module:PerLevel`` writes; any other is written out.
CURVES = ("decay", "decayMulti", "intervalAdd")


def _plain(value: float) -> str:
    """A number as the curves write it: whole where it is whole."""
    return f"{int(value)}" if value == int(value) else f"{value:.14g}"


class Classes(Subject):
    """The family bonuses, their breakpoints, the Arcane Cultist's crystal and the master class tasks."""

    family = Table(
        "family_rows", key="class", caption="Family Bonuses", collapsible=True, style="margin:0; min-width:65%;",
        columns=[
            col.template("Class", "ClassIcon", "{class}", id="class", size=38),
            # The bonus counts the class level past the one it counts from.
            col.text("Family Bonus", "text", id="bonus", screen="Classes Family", fill={
                "{": col.choose(by=Field("curve_kind"), kinds={
                    "curve": col.per_level(field="curve", bold=True),
                    "text": col.plain(field="curve_text", bold=True),
                }),
            }),
            col.number("Counts From Lv", "from", format="%d"),
        ],
    )
    breakpoints = Table(
        "breakpoint_rows", key="points", caption="Breakpoints", filters=["class"], per_row=2, collapsible=True,
        columns=[col.number("Points", "points", format="%d"), col.amount("Level", "level")],
    )
    # Any kill count, past the listed steps too, from the formula.
    arcaneCrystal = Table(
        "crystal_rows", key="kills", caption="Required Kills To Level Up Bonus", collapsible=True,
        at_level=AtLevel("arcaneCrystal", "Kills", (("Bonus", ARCANE_CRYSTAL_FORMULA),), least=0),
        columns=[
            col.number("Bonus", "multiplier", id="bonus", format="%.3fx"),
            col.amount("Kills Diff.", "diff"),
            col.amount("Total Kills", "kills", id="total"),
        ],
    )
    masters = Table(
        "master_rows", key="master", caption="All Tasks",
        columns=[
            col.picture("Class", file="{master}.png", id="class", size=32, name="master", name_link=True),
            col.text("The Inner Voice", "line", id="voice"),
            col.note("Task", id="task"),
            col.note("Notes", id="notes"),
        ],
    )

    def family_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _family(self.source):
            curved = one["form"] in CURVES
            out.append(one | {
                "curve_kind": "curve" if curved else "text",
                "curve": {"kind": one["form"], "x1": one["x1"], "x2": one["x2"], "offset": -(one["from"] or 0)}
                if curved else None,
                "curve_text": None if curved else f"({_plain(one['x1'])}/{_plain(one['x2'])} {one['form']})",
            })
        return out

    def breakpoint_rows(self) -> list[dict[str, Any]]:
        return [one | {"class": name} for name, points in _breakpoints(self.source, _family(self.source)).items()
                for one in points]

    def crystal_rows(self) -> list[dict[str, Any]]:
        out, before = [], 0.0
        for one in self.source.repo(ArcaneCrystalStepFacts).as_list:
            kills = float(one.kills_required)
            out.append({"multiplier": one.multiplier, "kills": one.kills_required, "diff": kills - before})
            before = kills
        return out

    def master_rows(self) -> list[dict[str, Any]]:
        return [one | {"master": one["master"] or one["class"]} for one in _masters(self.source)]

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:Classes`` reads until its tables are drawn from ``_tables``."""
        family = _family(self.source)
        return {
            "family": family,
            "breakpoints": _breakpoints(self.source, family),
            "arcaneCrystal": [
                {"multiplier": one.multiplier, "kills": one.kills_required}
                for one in self.source.repo(ArcaneCrystalStepFacts).as_list
            ],
            "arcaneCrystalFormula": ARCANE_CRYSTAL_FORMULA,
            "masters": _masters(self.source),
        }
