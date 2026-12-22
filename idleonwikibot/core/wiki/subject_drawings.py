"""What a changelog draws a named thing as: a wiki display template, or a pet's picture and name."""

from __future__ import annotations

from idleonwikibot.core.diff.presentation.row_style import RowStyle
from idleonwikibot.core.diff.subjects import SubjectKind
from idleonwikibot.core.wiki import template
from idleonwikibot.repos._core.names import NameSource

#: What a row's heading is drawn as, by the namespace its name is in. There is
#: one per namespace and no more: 52 ids are in both, so which to reach for is
#: read from a repository's own declaration and never guessed from a name. A
#: model's own `Meta.drawn` wins over it (a companion is keyed as a monster).
DISPLAY = {
    NameSource.ITEM: SubjectKind.Item,
    NameSource.MONSTER: SubjectKind.Monster,
}

#: The page every pet is listed on; no pet has a page of its own.
PETS = "Pets"


#: The wiki's own template for drawing what a *sentence* is about. Money is why
#: this is not the same map as :data:`DISPLAY`: a coin drop names nothing, and
#: `Coindisplay` takes the amount and draws the denominations it comes to --
#: which is what the quest pages have always written for a coin reward.
DRAWN = {
    SubjectKind.Item: "ItemDisplay",
    SubjectKind.Monster: "MonsterDisplay",
    SubjectKind.Coins: "Coindisplay",
    SubjectKind.Talent: "TalentDisplay",
    SubjectKind.Liquid: "Liquid",
    SubjectKind.Essence: "#invoke:Summoning|essence",
}


def drawing(kind: SubjectKind, name: str) -> str:
    """``name`` drawn as the thing it is: a display template, or a pet's picture and name linking Pets."""
    if kind is SubjectKind.Pet:
        return f"[[File:{name} Idle.gif|36px|link={PETS}]] [[{PETS}|{name}]]"
    return template.inline(DRAWN[kind], name)


def is_drawn(name: str) -> bool:
    """Whether a name is already drawn: a template call, or a pet's picture and link."""
    return "{{" in name or "[[" in name


def heading_kind(style: RowStyle) -> SubjectKind | None:
    """What a repository's row headings are drawn as: its model's own kind, else its keys' namespace."""
    return style.drawn or (DISPLAY.get(style.names) if style.names else None)
