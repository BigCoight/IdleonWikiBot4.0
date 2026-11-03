"""A drop, as one row of a drop table.

Six kinds of drop, and each is a different template, because the wiki shows them
differently: an item has a name and a quantity, a card has only a chance, a
recipe names an anvil slot, a talent book packs its talent's number into the
quantity, and a sub-table is a reference to another page rather than a thing.

**A drop that is attached to a quest carries where the quest is**, which is what
lets a reader see why a 50% drop never appears until they have spoken to
somebody.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models._core.drop_kind import DropKind
from idleonwikibot.models.enemies.drop import Drop
from idleonwikibot.models.enemies.drop import talent_index as talent_index
from idleonwikibot.models.enemies.enemy_entry import DropEntry
from idleonwikibot.models.enemies.numbers import positional as number

#: Kinds whose row may carry the table it belongs to. A sub-table reference is
#: the exception: it names another table, and saying which table names it would
#: be recording the link twice.
TAKES_TABLE = frozenset(
    {
        DropKind.Item,
        DropKind.Card,
        DropKind.Talent,
        DropKind.Recipe,
        DropKind.Coin,
    }
)


def row(drop: Drop, source: Source, table: str = "", kind: str = "") -> str:
    """One drop row, in the template its kind is written with.

    Args:
        drop: The drop.
        source: The repositories names are resolved against.
        table: The drop table this row belongs to, where the row records it.
        kind: ``Rare`` or ``Mega``, which is what the table's own name says.
    """
    body = _body(drop, source)
    extra = ""
    if drop.kind in TAKES_TABLE and table:
        extra = f"|tablename={table}|tabletype={kind}"
    return body + _quest(drop, source) + extra + "}}\n"


def _body(drop: Drop, source: Source) -> str:
    chance = number(drop.chance)
    if drop.kind is DropKind.SubTable:
        return f"{{{{DropTable/append|{drop.item}|{chance}|{number(drop.quantity)}"
    if drop.kind is DropKind.Card:
        return f"{{{{DropTable/card|{chance}"
    if drop.kind is DropKind.Coin:
        return f"{{{{DropTable/coin|{number(drop.quantity)}|{chance}"
    if drop.kind is DropKind.Talent:
        talent = source.talent_at(talent_index(int(drop.quantity)))
        return f"{{{{DropTable/talent|{talent}|{chance}"
    if drop.kind is DropKind.Recipe:
        tab = int(drop.item.removeprefix("SmithingRecipes") or 0)
        item = source.recipe_at(tab, int(drop.quantity))
        return f"{{{{DropTable/recipe|{tab}|{item}|{chance}"
    return (
        f"{{{{DropTable|{source.item_name(drop.item)}|{chance}"
        f"|{number(drop.quantity)}"
    )


def _quest(drop: Drop, source: Source) -> str:
    """Where the quest that gates this drop is, for a drop that has one.

    A quest the NPC pages know becomes a link to the section that offers it; a
    condition the engine wrote instead of a quest name is passed through as it
    stands, rather than linked to a page that may not exist.
    """
    if not drop.quest_link:
        return ""
    found = source.quest(drop.quest_link)
    if found is None:
        return f"|special={drop.quest_link}"
    npc, title = found
    return f"|special=([[{npc}#{title}|{npc}]])"


def table_page(name: str, drops: list[Drop], source: Source) -> str:
    """One rare drop table's page: the query that lists its sources, then rows.

    The query is wikitext the wiki runs, not something this project computes:
    it asks the wiki's own tables which monsters name this one, so the page
    stays right as monsters are added without anything being rewritten.
    """
    kind = "Mega" if name.startswith("Super") else "Rare"
    intro = "Mega Rare" if kind == "Mega" else "Rare"
    header = (
        "__NOCACHE__\n"
        "{{#cargo_query:tables=DropTables\n"
        ' |fields=CONCAT("[[", DropSourceEntity, "]]")=DropSourceEntity\n'
        ' |where=TableName HOLDS "{{PAGENAME}}" AND DropSourceEntity NOT LIKE'
        ' "{{PAGENAME}}"\n'
        " |group by=DropTables.DropSourceEntity\n"
        " |order by=`DropSourceEntity` ASC\n"
        " |default=\n"
        f" |intro=This is a {intro} Droptable for:\n"
        " |outro=To see monster specific droprates, visit the specified source page.\n"
        " |limit=100\n"
        " |offset=0\n"
        " |format=ul\n"
        " |columns=1\n"
        "}}\n"
    )
    rows = [
        row(one, source, table=name, kind=kind)
        for one in drops
        if one.kind is not DropKind.Coin
    ]
    return header + template.inline("DropTable/head") + "\n" + "".join(rows)


def drop_name(source: Source, drop: DropEntry) -> str | None:
    """A drop's name as the page writes it: an item's or a card's by the wiki's naming, a talent book's talent's or a
    recipe's item's as the game names it; none for coins or a shared table."""
    return source.item_name(drop.item) if drop.item is not None else drop.named


def drop_gate(source: Source, drop: DropEntry) -> dict[str, str] | None:
    """What a drop waits on: the NPC and quest that offer it (else the game's words for it), and its condition."""
    gate: dict[str, str] = {}
    if drop.quest_link:
        found = source.quest(drop.quest_link)
        gate = {"text": drop.quest_link} if found is None else {"npc": found[0], "quest": found[1]}
    if drop.condition:
        gate["condition"] = drop.condition
    return gate or None
