"""One NPC as the wiki writes it: an infobox, a quest table, and the script.

The page is three blocks in a fixed order, and the order is the specification --
the templates close each other, so a reader checking this against a live page
reads it top to bottom.

**Two things about the text the game ships.** The game separates a quest's
summary from the line that introduces it with ``@``, which the wiki writes as a
line break; and a line's quest title is what joins the script to the table, so a
row carrying one is a row the quest table also holds.

**Spoken text keeps its punctuation.** 3.0 wrote these lines with every comma,
double quote and semicolon removed, and the pages on the wiki still show it --
15 of 1,525 dialogue rows carry a comma. That was its *reader* splitting the
game's rows on those characters, not anything the wiki needs: `Template:Quest`
declares ``Quest_Text`` as ``Wikitext`` and only ``Rewards`` as
``List (,) of Wikitext``, and `Template:Dialogue/row` stores nothing at all. A
comma in a line breaks nothing, and taking it out loses what the game wrote.

**The page ends without a trailing newline**, which is what the wiki's own export
does and what MediaWiki stores.
"""

from __future__ import annotations

import re

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.prose import Prose, for_npc
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.common.component import Component
from idleonwikibot.models.enums.component_kind import ComponentKind
from idleonwikibot.models.enums.exp_type import ExpType
from idleonwikibot.models.npc.dialogue import (
    DialogueLine,
    NpcCustomRequirement,
    Quest,
)
from idleonwikibot.models.npc.npc import Npc
from idleonwikibot.repos.npc.npc_repo import NpcRepo

#: What the game puts where the wiki wants a line break.
BREAK = "@"

#: What separates an NPC's spoken line from the quest summary inside it.
QUEST_MARKER = "QUEST:"

#: The line the game gives something it registers as an NPC but writes no
#: dialogue for -- a worship totem, a station, a button. A placeholder, not
#: something anybody says: 19 lines over 18 NPCs on 1.22, all identical.
FILLER = (
    "Hows it flowin' 'n goin' my guy? This pipin' hot heat out here making "
    "you and I very dry."
)

#: A run of the game's breaks, and the spaces padding it: one line break.
BREAKS = re.compile(r"\s*" + re.escape(BREAK) + r"[\s" + re.escape(BREAK) + r"]*")


def _said(text: str) -> str:
    """The game's text with its line breaks drawn, a run of them as one."""
    return BREAKS.sub("<br>", text).strip().removeprefix("<br>").removesuffix("<br>")


def spoken(npc: Npc) -> list[tuple[int, DialogueLine]]:
    """An NPC's lines with their place in its dialogue, the filler left out."""
    return [
        (position, line)
        for position, line in enumerate(npc.dialogue, start=1)
        if str(line.text) != FILLER
    ]


def _summary(text: str) -> str:
    """The quest's own words, which the game hides inside the line that offers it."""
    _, marker, after = _said(text).partition(QUEST_MARKER)
    return after if marker else _said(text)


def _number(value: float) -> str:
    """A birth weight as the page writes it, always with a decimal part.

    The joke is a weight in kg and the wiki shows two places, so a whole one
    reads ``12.0`` rather than ``12``. The one negative value is the marker for
    an NPC whose weight was never rolled, and it is passed through rather than
    hidden: it is visibly not a weight, which an omitted parameter would not be.
    """
    return str(float(value))


def component(part: Component, source: Source) -> str:
    """One reward or requirement, in the notation its kind is written in.

    Coins and experience are not items and do not get an item's template; a
    recipe and a talent book name a slot rather than a thing, and are resolved
    through the anvil and the talent list.
    """
    if part.kind is ComponentKind.Coin:
        return template.inline("Coindisplay", part.quantity)
    if part.kind is ComponentKind.Experience:
        track = ExpType(int(part.item.removeprefix("Experience") or 0))
        return f"{part.quantity} {track.name} Experience"
    if part.kind is ComponentKind.Recipe:
        tab = int(part.item.removeprefix("SmithingRecipes") or 0)
        return f"{source.recipe_at(tab, int(part.quantity) + 1)} Recipe"
    if part.kind is ComponentKind.Talent:
        return template.inline("Talentbook", source.talent_at(_talent_index(part)))
    count = "" if part.quantity < 0 else f"{part.quantity}x"
    return count + template.inline("ItemDisplay", source.item_name(part.item))


def _talent_index(part: Component) -> int:
    """Which talent a talent book grants.

    The game packs three numbers into the quantity: how many digits the talent's
    own number takes, that number, and how many levels it grants. Read in that
    order rather than by fixed width, because the talent number has outgrown
    three digits once already.
    """
    packed = str(part.quantity)
    width = int(packed[0]) if packed[:1].isdigit() else 0
    return int(packed[1 : width + 1] or 0)


#: The sign for each comparison word a `Custom` quest's condition carries. The
#: game checks `GreaterEqual` as `QuestStatus >= target` and `LesserEqual` as
#: `<=`; any other word fails the check.
COMPARISONS = {"GreaterEqual": "≥", "LesserEqual": "≤"}


def _condition(one: NpcCustomRequirement, source: Source) -> str:
    """One condition, with the comparison the game makes.

    A word the game does not check is reported and written as it stands, so it
    shows on the page rather than passing as a sign.
    """
    sign = COMPARISONS.get(one.comparison)
    if sign is None:
        source.version.problem(
            f"Quest condition {one.description!r} compares with "
            f"{one.comparison!r}, which is not one the game checks"
        )
        sign = one.comparison
    return f"{one.description} {sign} {one.target}"


def _gate(quest: Quest) -> list[str]:
    """The level the NPC asks for before offering the quest, as its line words it (``Fishing Lv. 35``)."""
    if quest.level_requirement is None or quest.level_type is None:
        return []
    return [f"{ExpType(int(quest.level_type)).name} Lv. {quest.level_requirement}"]


def _requirements(quest: Quest, source: Source) -> str:
    """What the quest asks for: the level it needs, then items or conditions, never both."""
    if quest.item_requirements:
        return ", ".join(_gate(quest) + [component(one, source) for one in quest.item_requirements])
    return ", ".join(_gate(quest) + [_condition(one, source) for one in quest.custom_requirements])


def quest_row(quest: Quest, prose: Prose, source: Source) -> str:
    """One row of the quest table."""
    return template.block(
        "Quest",
        [
            ("text", _summary(str(quest.text))),
            ("difficulty", quest.difficulty),
            ("requirements", _requirements(quest, source)),
            ("consumed", "Yes" if quest.consume_items else "No"),
            ("rewards", ", ".join(component(one, source) for one in quest.rewards)),
            ("notes", prose.quest_note(str(quest.name))),
        ],
        # Every one of them, empty or not: the template lays the row out
        # around them and an absent parameter shifts what follows.
        lead=("name", quest.name),
        always=("text", "difficulty", "requirements", "consumed", "rewards", "notes"),
    )


def dialogue_row(line: DialogueLine) -> str:
    """One line of the script, carrying its quest title where it offers one."""
    said = f"text={_said(str(line.text))}"
    if not line.name:
        return template.inline("dialogue/row", said) + "\n"
    return template.inline("dialogue/row", said, f"quest={line.name}") + "\n"


def infobox(npc: Npc, prose: Prose) -> str:
    """The block at the top of the page.

    ``noquest`` is counted here rather than carried: it is how many quests the
    NPC has, and counting it is the only way it stays true across a patch.
    """
    head = npc.head
    return template.block(
        "npc",
        [
            ("world", head.world if head else ""),
            ("location", head.location if head else ""),
            ("noquest", len(npc.quests)),
            ("npcType", head.kind if head else ""),
            ("birthweight", _number(head.birth_weight) if head else ""),
            ("starsign", head.star_sign if head else ""),
            ("mmm", head.mothers_maiden_name if head else ""),
            ("notes", prose.notes or ""),
        ],
        # Written where the page carries the parameter even when it is blank,
        # and left out where the page has no such parameter at all.
        always=("notes",) if prose.notes is not None else (),
    )


def page(npc: Npc, source: Source) -> str:
    """The whole page for one NPC."""
    prose = for_npc(str(npc.name))
    quests = template.table(
        "{{Quest/head}}\n", [quest_row(one, prose, source) for one in npc.quests]
    )
    script = template.table(
        "{{dialogue/head}}\n", [dialogue_row(one) for _, one in spoken(npc)]
    )
    return (infobox(npc, prose) + quests + script).rstrip("\n")


def pages(source: Source) -> list[tuple[str, str]]:
    """Every NPC's page, by the title the wiki files it under."""
    return [
        (for_npc(str(npc.name)).title, page(npc, source))
        for _key, npc in source.repo(NpcRepo).items()
    ]
