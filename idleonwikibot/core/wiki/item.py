"""One item's page: its infobox, where it comes from, and how it is made.

**The infobox is chosen by what kind of item it is**, and so are its parameters:
a card and a stamp are not items with extra fields, they are their own templates.
Twenty-odd kinds, each adding to what the kinds above it already say, which is
the shape these models already have -- so the parameters are read off the model
a
kind actually is rather than looked up in a table of names.

Below the box come the two answers to *where do I get one*: the monsters that
drop it, and the recipe that crafts it. Both are written by the wiki's own
templates, and a page can carry either, both, or neither.
"""

from __future__ import annotations

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.prose import for_item
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.template import Parameter
from idleonwikibot.core.wiki.values import number
from idleonwikibot.models.common.scaling import Scaling
from idleonwikibot.models.enums.source_kind import SourceKind
from idleonwikibot.models.item.item import Item
from idleonwikibot.models.item.specific.base_item import BaseItem
from idleonwikibot.models.item.specific.bonus_item import BonusItem
from idleonwikibot.models.item.specific.card_item import CardItem
from idleonwikibot.models.item.specific.carry_bag_item import CarryBagItem
from idleonwikibot.models.item.specific.chest_item import ChestItem
from idleonwikibot.models.item.specific.desc_item import DescItem
from idleonwikibot.models.item.specific.fishing_toolkit_item import FishingToolkitItem
from idleonwikibot.models.item.specific.inv_bag_item import InvBagItem
from idleonwikibot.models.item.specific.obol_item import ObolItem
from idleonwikibot.models.item.specific.skull_item import SkullItem
from idleonwikibot.models.item.specific.stamp_item import StampItem
from idleonwikibot.models.item.specific.stat_item import StatItem
from idleonwikibot.models.item.specific.stone_item import StoneItem
from idleonwikibot.models.item.specific.tool_item import ToolItem
from idleonwikibot.models.item.specific.weapon_item import WeaponItem
from idleonwikibot.repos.enemy.enemy_repo import EnemyRepo
from idleonwikibot.repos.item.anvil_production_repo import AnvilProductionRepo
from idleonwikibot.repos.item.det_drops_repo import DetDropsRepo
from idleonwikibot.repos.item.item_repo import ItemRepo
from idleonwikibot.repos.item.item_source_repo import ItemSourceRepo
from idleonwikibot.repos.item.specific_item_repo import SpecificItemRepo

#: Which template opens the page, for the kinds that are not an item box.
HEADS: dict[str, str] = {
    "dCard": "InfoCard",
    "aStamp": "InfoStamp",
    "dFishToolkit": "Fishingaccessory",
}

#: How a skill's drop is written, by the kind of thing it is gathered from. A
#: monster is a page; an ore is a line on the skill's page, so the link carries
#: the skill and the thing both.
GATHERED: dict[str, str] = {
    "Ore": "Mining",
    "Tree": "Choppin",
    "Fish": "Fishing",
    "Bug": "Catching",
}

#: Indentation the recipe template wants for a nested ingredient. The top level
#: is 3 rather than 0, which is the template's own margin and not a step count.
TOP_INDENT = 3
STEP_INDENT = 40


def _placeholders(text: str) -> str:
    """Text with the game's fill-in markers taken out.

    The game writes a bonus as ``+{ Base HP`` and substitutes the number where
    the brace is. The wiki's template does its own substitution, so the marker
    is removed rather than filled in here.
    """
    return text.replace("{", "").replace("}", "")


def head(item: BaseItem) -> str:
    """Which template opens this item's page."""
    return HEADS.get(str(item.type_gen), "InfoItem")


#: Where a rolled keychain's second bonus is explained. The repository marks
#: the bonus as rolled (`second_bonus_rolled`); the link is the wiki's, so it
#: is added here and never stored in the repository layer.
ROLLED_MISC_2 = "[[Keychains#Misc 2 Rolling|Misc 2 Table]]"


def misc_2_shown(misc_2: object, rolled: object) -> object:
    """An item's second bonus as the wiki shows it: the link where it is rolled."""
    return ROLLED_MISC_2 if rolled and not misc_2 else misc_2


def _stat_rows(item: StatItem) -> list[Parameter]:
    return [
        ("class", item.item_class),
        ("level", item.level_req_to_equip),
        ("weaponpower", item.weapon_power),
        ("str", item.strength),
        ("agi", item.agility),
        ("wis", item.wisdom),
        ("luck", item.luck),
        ("misc", item.misc_1),
        ("misc2", misc_2_shown(item.misc_2, getattr(item, "second_bonus_rolled", False))),
        ("upgrade", item.upgrade_slots_left),
        ("defence", item.defence),
    ]


def _kind_rows(item: BaseItem, source: Source) -> list[Parameter]:
    """The parameters this kind of item adds, in the order the page shows them.

    The chain runs from the most specific kind outwards, so a weapon's ``speed``
    lands after the statistics every equippable shares.
    """
    if isinstance(item, CardItem):
        return _card_rows(item, source)
    if isinstance(item, StampItem):
        return [
            ("bonus", _placeholders(item.bonus)),
            ("number", item.item_id),
            ("material", source.item_name(item.stamp_data.material.item)),
        ]
    if isinstance(item, FishingToolkitItem):
        return _toolkit_rows(item)

    rows: list[Parameter] = []
    if isinstance(item, StatItem):
        rows += _stat_rows(item)
    if isinstance(item, WeaponItem):
        rows += [("speed", item.speed), ("reach", item.reach)]
    if isinstance(item, ToolItem):
        rows += [
            ("skill", item.skill),
            ("skillpower", item.skill_power),
            ("speed", item.speed),
        ]
    if isinstance(item, ObolItem):
        rows += [
            ("skill", item.skill),
            ("skillpower", item.skill_power),
            ("family", item.family),
            ("rarity", item.rarity),
        ]
    if isinstance(item, SkullItem):
        rows += [("charge", item.max_charge)]
    if isinstance(item, StoneItem):
        rows += [("tier", item.tier)]
    if isinstance(item, (ChestItem, InvBagItem)):
        rows += [("internalid", item.order), ("level", item.level)]
    elif isinstance(item, CarryBagItem):
        rows += [("level", item.level)]
    if isinstance(item, DescItem):
        rows = [("description", item.description), *rows]
    if isinstance(item, BonusItem):
        rows += [("bonus", item.bonus)]
    return rows


def _drop_source(item: CardItem, source: Source) -> str:
    """The name of the source a card's chance comes from, where it is not the
    card's own monster: the name that source's row carries on the item's page."""
    if not item.drop_source:
        return ""
    from idleonwikibot.subjects.item_source import published_name

    held = source.repo(ItemSourceRepo).get(item.internal_name)
    for one in held.sources if held is not None else []:
        if item.drop_source_kind == SourceKind.Dungeon.value and one.kind == SourceKind.Dungeon:
            return published_name(source, item.internal_name, one)
        if one.kind == SourceKind.Drop and one.reference == item.drop_source:
            return published_name(source, item.internal_name, one)
    return ""


def _card_rows(item: CardItem, source: Source) -> list[Parameter]:
    data = item.card_data
    if data is None:
        return [("title", item.display_name), ("dropchance", item.drop_chance),
                ("dropsource", _drop_source(item, source))]
    return [
        ("title", item.display_name),
        ("dropchance", item.drop_chance),
        ("dropsource", _drop_source(item, source)),
        ("order", data.order),
        ("category", data.category),
        ("effect", _placeholders(str(data.effect))),
        ("bonus", data.bonus),
        ("reqtier", data.tier_requirement),
    ]


def _toolkit_rows(item: FishingToolkitItem) -> list[Parameter]:
    kit = item.fishing_toolkit
    return [
        ("description", item.description),
        ("depth1", kit.depth1),
        ("depth2", kit.depth2),
        ("depth3", kit.depth3),
        ("depth4", kit.depth4),
        ("fishingexp", kit.fishing_exp),
        ("fishingspeed", kit.fishing_speed),
        ("fishingpower", kit.fishing_power),
    ]


def infobox(item: Item, specific: BaseItem, has_card: bool, source: Source) -> str:
    """The block at the top of the page.

    ``sellprice`` comes from the recipe where the item has one: an item's own
    row and its recipe's row disagree for the craftables, and the recipe's is
    what the anvil pays.
    """
    price = item.recipe.sell_price if item.recipe else specific.sell_price
    rows: list[Parameter] = []
    if not isinstance(specific, CardItem):
        rows += [
            ("type", specific.type),
            ("hascard", "yes" if has_card else ""),
        ]
    body = template.parameters([*rows, *_kind_rows(specific, source)])
    # The three that are not the kind's own, in the order the page shows them:
    # the price, the set the display name puts it in, and the wiki's paragraph.
    body += f"|sellprice={price}\n"
    # **The game's own sets and nothing else.** The wiki grouped equipment by
    # eye before the game had sets at all, and those groupings reach 518 pages
    # the wiki itself does not put in a set.
    grouped = item.item_set.set_name if item.item_set else ""
    if grouped:
        body += f"|setname={grouped}\n"
    notes = for_item(item.internal_name)
    # Written whenever the page carries the parameter, **including when it is
    # blank**: the wiki's own pages hold an empty `notes` on 1,674 of the 1,755
    # items read, and leaving the line out differs from every one of them.
    if notes is not None:
        body += f"|notes={notes}\n"
    return "{{" + head(specific) + "\n" + body + "}}\n"


def sources(item: Item, source: Source) -> str:
    """Every monster that drops this item, as the wiki's own table."""
    found = source.repo(DetDropsRepo).get(item.internal_name)
    if found is None or not found.sources:
        return ""
    rows = [
        template.inline(
            "detdrops",
            f"[[{_dropped_by(one.source, source)}]]",
            number(one.chance),
            number(one.quantity),
        )
        + "\n"
        for one in found.sources
    ]
    return template.table("{{detdrops/head}}\n", rows)


def _dropped_by(internal: str, source: Source) -> str:
    """How the thing that drops this item is written as a link.

    A monster has a page of its own. Ore, wood, fish and bugs do not: they are
    gathered, and the wiki lists them on the skill's page, so the link names the
    skill and the resource both.
    """
    monster = source.repo(EnemyRepo).get(internal)
    if monster is None or monster.details is None:
        return source.enemy_name(internal)
    # Through `enemy_name` rather than off the model, so a colosseum chest is
    # linked by the name the wiki files it under. These links sit on pages that
    # have nothing else to do with chests, so the wrong name is a red link in
    # the middle of an otherwise correct table.
    name = source.enemy_name(internal)
    skill = GATHERED.get(str(monster.details.type))
    return f"{skill}#Drops|{skill} {name}" if skill else name


def production(item: Item, source: Source) -> str:
    """The production line's slot, for the fourteen items it makes."""
    found = source.repo(AnvilProductionRepo).get(item.internal_name)
    if found is None:
        return ""
    return template.block(
        "ProductionSlot",
        [
            ("lvlreq", found.level_requirement),
            ("num", found.slot),
            ("expcraft", found.exp),
            ("time", found.time),
        ],
    )


def recipe(item: Item, source: Source) -> str:
    """The full recipe, ingredients of ingredients included."""
    if item.recipe is None or item.recipe.detailed_recipe is None:
        return ""
    detailed = item.recipe.detailed_recipe
    out = "{{detrecipe/tab\n|reci=\n"
    for step in detailed.steps:
        indent = TOP_INDENT if step.indent == 0 else step.indent * STEP_INDENT
        out += template.inline(
            "detrecipe", indent, source.item_name(step.item), step.quantity
        )
        out += "\n"
    out += "|tot=\n"
    for total in detailed.totals:
        out += template.inline(
            "detrecipe/totals", source.item_name(total.item), total.quantity
        )
        out += "\n"
    return out + "}}\n"


def stamp_data(specific: BaseItem, source: Source) -> str:
    """The stamp's own upgrade curve, which its page carries below everything.

    Written for the wiki's calculator rather than for a reader, which is why it
    is one long call with the game's own column numbers on it: `i4` and `i6`
    through `i12` are what the wiki's own template takes, and they stay that way
    whatever `StampData` calls its fields. **The parameter names are the wiki's
    interface, not a report of what this project knows** -- renaming one here
    breaks every stamp page's calculator and tells the reader nothing.
    """
    if not isinstance(specific, StampItem):
        return ""
    data = specific.stamp_data
    # The three the curve holds, written as the template has always taken them:
    # `ftype`, `x1` and `x2`, unnamed and side by side.
    curve = data.scaling or Scaling()
    return template.inline(
        "stampdata",
        f"stype={data.effect}",
        f"ftype={curve.func}",
        f"x1={number(curve.x1 or 0)}",
        f"x2={number(curve.x2 or 0)}",
        f"i4={number(data.upgrade_interval)}",
        f"material={source.item_name(data.material.item)}",
        f"i6={number(data.material_cost_base)}",
        f"i7={number(data.material_cost_growth)}",
        f"i8={number(data.coin_cost_base)}",
        f"i9={number(data.coin_cost_growth)}",
        f"i10={number(data.overlevel_skill)}",
        f"i11={data.upgrade_text}",
        f"i12={number(data.material_text_offset)}",
    ) + "\n"


def page(item: Item, specific: BaseItem, source: Source) -> str:
    """The whole page for one item."""
    out = infobox(item, specific, source.has_card(item.internal_name), source)
    out += sources(item, source)
    out += production(item, source)
    out += recipe(item, source)
    out += stamp_data(specific, source)
    # Kept, unlike the NPC and monster pages, because that is how the wiki's own
    # export ends an item page and the difference is not this project's to
    # normalise.
    return out


def pages(source: Source) -> list[tuple[str, str]]:
    """Every item's page, by the name the wiki files it under."""
    specifics = source.repo(SpecificItemRepo)
    written: list[tuple[str, str]] = []
    for _key, item in source.repo(ItemRepo).items():
        specific = specifics.get(item.internal_name)
        if specific is None:
            continue
        # The specific item's name, not the aggregate's: a card's row in the
        # game carries no display name at all, and the name a reader knows it
        # by -- `Green Mushroom Card` -- is built when the card is read.
        title = str(specific.display_name or item.display_name or item.internal_name)
        written.append((title, page(item, specific, source)))
    return written
