"""``Module:SetBonuses/data.json``: every equipment set and the bonus it gives.

`EquipmentSetRepo` holds each set in the game's display order: its armour (all
worn), its tools and weapons with how many of each the set needs, and its
bonus text with the value its mark stands for.

The keys the unconverted ``Module:SetBonuses`` reads (sets) are published
beside the declared table until nothing reads them.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki.columns import Field
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, Table
from idleonwikibot.repos.misc.equipment_set_repo import EquipmentSetRepo


def _sets(source: Source) -> list[dict[str, Any]]:
    sets = sorted(source.repo(EquipmentSetRepo).as_list, key=lambda one: one.display_order)
    return [
        {
            "name": " ".join(word.capitalize() for word in str(one.name).split("_")),
            "armour": [source.item_name(item) for item in one.armour],
            "tools": [source.item_name(item) for item in one.tools],
            "toolsRequired": one.tools_required,
            "weapons": [source.item_name(item) for item in one.weapons],
            "weaponsRequired": one.weapons_required,
            "bonus": one.bonus_value,
            "text": str(one.description).replace("_", " "),
        }
        for one in sets
    ]


def _some(count: int, choices: list[str], word: str) -> dict[str, Any] | None:
    """``1 tool of:`` a set's tools or weapons, the choices listed after it."""
    if not count or not choices:
        return None
    return {"kind": "some", "name": None, "head": f"{int(count)} {word}{'' if count == 1 else 's'}",
            "choices": [{"name": name} for name in choices]}


class SetBonuses(Subject):
    """Each set's pieces, the tools and weapons it needs, and its bonus."""

    sets = Table(
        "set_rows", key="name", caption="The Sets", notes=False,
        columns=[
            col.plain("Name", "name"),
            col.text("Bonus", "text", id="bonus", role="long", fill=col.base("bonus")),
            col.list_of("Requirements", "needs", col.choose(by=Field("kind"), kinds={
                "item": col.item(field="name"),
                "some": col.plain(field="head", after=" of: ", then=[
                    col.list_of(None, "choices", col.link(field="name"), sep=", ", before="<small>", after="</small>")]),
            }), id="requirements", sep=" , ", role="long"),
        ],
    )

    def set_rows(self) -> list[dict[str, Any]]:
        out = []
        for one in _sets(self.source):
            needs: list[dict[str, Any]] = [{"kind": "item", "name": name, "head": None, "choices": []}
                                           for name in one["armour"]]
            needs += [found for found in (_some(one["toolsRequired"], one["tools"], "tool"),
                                          _some(one["weaponsRequired"], one["weapons"], "weapon")) if found]
            out.append({"name": one["name"], "text": one["text"], "bonus": one["bonus"], "needs": needs})
        return out

    def module_keys(self) -> dict[str, Any]:
        """The keys ``Module:SetBonuses`` reads until its table is drawn from ``_tables``."""
        return {"sets": _sets(self.source)}
