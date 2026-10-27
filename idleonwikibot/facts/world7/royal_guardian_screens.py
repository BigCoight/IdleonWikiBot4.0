"""What the Royal Guardian's screens hold that no section does.

Three facts, each read from the code that draws or runs a screen:

- **The Royal Statues' names and the items they take.** The statue screen
  draws the name as one
  character of a picture font, picked by the statue shown::

      e.setFont(c.getFont(734)), this._DT1 = "毒,毎,殻,…",
      e.drawString("" + this._DT1.split(",")[0|c.asNumber(this._GenINFO[187])], 176, 0)

  Each character is a picture of the name on that font's sheet; **no string in
  the bundle spells a name**. Read here: the font and the characters, in statue
  order. The statue is told apart from font 734's other picked lists by its
  index, ``this._GenINFO[187]``, which is the one the screen passes to
  ``RoyalG("StatueBon", …)``. The items are read from the ``removeitems``
  calls that spend them: a statue is restored with ``"<prefix>" + statue``,
  enchanted with one item named outright, and a normal statue's flair is
  bought with ``"<prefix>" + StatueInfo[statue][column]``, a statue's marble.
  A marble drops from monsters as ``DropSomething("<prefix>" + <expression>)``;
  the expression, of the current map, says which marble a map drops.
- **Glorification**, the Orblet Shop upgrade the shop draws and sells in a
  branch of its own (``4 == this._DRI``): the three texts the screen shows in
  place of its description, by the current map's state; the level the purchase
  sets, rather than raises; whether it sets the level before taking the price,
  which then reads the new level; and the chance a purchase glorifies the
  outpost.
- **The Command Rank's order of units**, which the Armory's info panel states
  for upgrade row 73 and nothing else names: the panel's text.

A shape not found exactly once is refused.
"""

from __future__ import annotations

from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import literal, matches, text_of, unwrapped
from idleonwikibot.core.extract.code_shapes import field
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models._core.base import Model

#: Where a screen puts the text it is about to draw.
DRAWN_TEXT = "_DT1"

#: The statue screen's index of the statue shown.
STATUE_SHOWN = "this._GenINFO[187]"

#: The statue screen's purchase event, which restores and enchants.
STATUE_EVENT = "_customEvent_RG_Stuff"

#: The list of normal statues, whose row names a flair's marble.
STATUE_LIST = "StatueInfo["

#: The Orblet Shop's index of the upgrade drawn or bought.
SHOP_ROW = "_DRI"

#: The Armory's upgrade row whose panel names the Command Rank's units.
COMMAND_RANK = 73

_TEXT_ASSIGNMENTS = (
    "((assignment_expression left: (member_expression object: (this) property: (property_identifier) @p)"
    f' right: (string) @s) (#eq? @p "{DRAWN_TEXT}"))'
)

_ROW_TESTS = (
    "((binary_expression left: (number) @n right: (member_expression object: (this)"
    f' property: (property_identifier) @p)) @test (#eq? @p "{SHOP_ROW}"))'
)


def _texts(root: Node, source: bytes) -> list[tuple[Node, str]]:
    """Every ``this._DT1 = "<text>"``, with its string node."""
    return [
        (one["s"], value)
        for one in matches(root, _TEXT_ASSIGNMENTS)
        if isinstance(value := literal(one["s"], source), str)
    ]


def read_royal_statues(root: Node, source: bytes) -> Record:
    """``{"font", "glyphs", "restore_prefix", "enchant_item", "flair_prefix", "flair_column", "marble_drop"}``.

    Raises:
        FactNotFound: If the picked list is not found once, or is not drawn
            in a font set just before it, or an item is not spent once.
    """
    found = []
    for string, value in _texts(root, source):
        drawn = string.parent.next_named_sibling if string.parent else None
        if drawn is None or ".split(\",\")[" not in text_of(drawn, source) or STATUE_SHOWN not in text_of(drawn, source):
            continue
        found.append((string, value))
    if len(found) != 1:
        raise FactNotFound(f"the statue screen's name list is found {len(found)} times, not once")
    string, value = found[0]
    font = string.parent.prev_named_sibling if string.parent else None
    fonts = matches(font, "((call_expression function: (member_expression property: (property_identifier) @f)"
                    ' arguments: (arguments (number) @n)) (#eq? @f "getFont"))') if font else []
    if len(fonts) != 1:
        raise FactNotFound("the statue names are not drawn in a font set just before them")
    shown = [
        one for one in matches(root, "((call_expression function: (member_expression property: (property_identifier) @f)"
                               ' arguments: (arguments (string) @key . (_) @which)) (#eq? @f "_customBlock_RoyalG"))')
        if literal(one["key"], source) == "StatueBon" and STATUE_SHOWN in text_of(one["which"], source)
    ]
    if not shown:
        raise FactNotFound(f"{STATUE_SHOWN} is not the statue whose bonus the screen draws")
    return {"font": int(text_of(fonts[0]["n"], source)), "glyphs": value.split(","), **_statue_items(root, source)}


def _statue_items(root: Node, source: bytes) -> Record:
    """What restoring, enchanting and flairing spend, from the calls that spend it."""
    spent = spent_or_dropped(root, "_customBlock_removeitems")
    restores, flairs, enchants = [], [], []
    for one in spent:
        what = unwrapped(one["what"])
        if what.type == "binary_expression" and unwrapped(field(what, "left")).type == "string":
            prefix = literal(unwrapped(field(what, "left")), source)
            index = text_of(field(what, "right"), source)
            if STATUE_SHOWN in index:
                restores.append(prefix)
            elif STATUE_LIST in index:
                columns = matches(field(what, "right"), "(subscript_expression index: (number) @n) @s")
                outer = [c for c in columns if c["s"].parent is None or c["s"].parent.type != "subscript_expression"]
                flairs.append((prefix, int(text_of((outer or columns)[-1]["n"], source))))
        elif what.type == "string" and _within_statue_event(one["call"], source):
            enchants.append(literal(what, source))
    drops = []
    for one in spent_or_dropped(root, "_customBlock_DropSomething"):
        what = unwrapped(one["what"])
        if what.type != "binary_expression" or unwrapped(field(what, "left")).type != "string":
            continue
        if restores and literal(unwrapped(field(what, "left")), source) == restores[0]:
            drops.append(text_of(field(what, "right"), source))
    if len(set(restores)) != 1 or len(set(flairs)) != 1 or len(set(enchants)) != 1 or len(set(drops)) != 1:
        raise FactNotFound(
            f"the statues spend {len(set(restores))} restore, {len(set(enchants))} enchant"
            f" and {len(set(flairs))} flair items, not one each"
        )
    flair_prefix, flair_column = flairs[0]
    return {
        "restore_prefix": restores[0],
        "enchant_item": enchants[0],
        "flair_prefix": flair_prefix,
        "flair_column": flair_column,
        "marble_drop": drops[0],
    }


def spent_or_dropped(root: Node, block: str) -> list[dict[str, Node]]:
    """Every call of ``block`` with its first argument (``what``)."""
    return matches(root, "((call_expression function: (member_expression property: (property_identifier) @f)"
                   f' arguments: (arguments . (_) @what)) @call (#eq? @f "{block}"))')


def _within_statue_event(call: Node, source: bytes) -> bool:
    """Whether ``call`` runs in the statue screen's purchase event."""
    node: Node | None = call
    while node is not None:
        if node.type == "pair" and text_of(field(node, "key"), source) == STATUE_EVENT:
            return True
        node = node.parent
    return False


def read_orblet_glorification(root: Node, source: bytes) -> Record:
    """``{"upgrade", "texts", "level_set", "set_before_paying", "chance"}``.

    ``texts`` are ``offer`` (the map's outpost is not glorified), ``glorified``
    and ``no_outpost``, as the screen's nested test picks them.

    Raises:
        FactNotFound: If the draw or the purchase is not found once in the
            shapes above.
    """
    drawn = [
        one for one in matches(root, _ROW_TESTS)
        if (owner := one["test"].parent) is not None and owner.type == "binary_expression"
        and "HasOutpost" in text_of(owner, source) and DRAWN_TEXT in text_of(owner, source)
    ]
    if len(drawn) != 1:
        raise FactNotFound(f"Glorification's texts are drawn in {len(drawn)} places, not one")
    upgrade = int(text_of(drawn[0]["n"], source))
    owner = drawn[0]["test"].parent
    if owner is None:
        raise FactNotFound("Glorification's test stands alone")
    outer = unwrapped(field(owner, "right"))
    inner = unwrapped(field(outer, "consequence")) if outer.type == "ternary_expression" else None
    if inner is None or inner.type != "ternary_expression":
        raise FactNotFound("Glorification's texts are not a test of the outpost, then of its glory")
    texts = {
        "offer": _drawn_text(field(inner, "consequence"), source),
        "glorified": _drawn_text(field(inner, "alternative"), source),
        "no_outpost": _drawn_text(field(outer, "alternative"), source),
    }
    return {"upgrade": upgrade, "texts": texts, **_glorification_purchase(root, source, upgrade)}


def _drawn_text(node: Node | None, source: bytes) -> str:
    strings = [value for one, value in _texts(node, source)] if node is not None else []
    if len(strings) != 1:
        raise FactNotFound("a Glorification text arm does not set one text")
    return strings[0]


def _glorification_purchase(root: Node, source: bytes, upgrade: int) -> Record:
    """The purchase: ``N == this._DRI ? (… RoyalG[23][…] = 1, removeitems("Orblet", …), p > c.randomFloat() && …)``."""
    bought = []
    for one in matches(root, _ROW_TESTS):
        owner = one["test"].parent
        while owner is not None and owner.type == "parenthesized_expression":
            owner = owner.parent
        if owner is None or owner.type != "ternary_expression" or int(text_of(one["n"], source)) != upgrade:
            continue
        then = field(owner, "consequence")
        if then is not None and 'getGameAttribute("RoyalG")[23]' in text_of(then, source):
            bought.append(then)
    if len(bought) != 1:
        raise FactNotFound(f"Glorification is bought in {len(bought)} places, not one")
    then = bought[0]
    levels = [
        one for one in matches(then, "(assignment_expression left: (subscript_expression object: (_) @o) right: (number) @v)")
        if text_of(one["o"], source).endswith('getGameAttribute("RoyalG")[23]')
    ]
    pays = [
        one for one in matches(then, "((call_expression function: (member_expression property: (property_identifier) @f)"
                               ' arguments: (arguments (string) @what)) (#eq? @f "_customBlock_removeitems"))')
        if literal(one["what"], source) == "Orblet"
    ]
    chances = matches(then, "((binary_expression left: (number) @p operator: \">\" right: (call_expression"
                      ' function: (member_expression property: (property_identifier) @f))) (#eq? @f "randomFloat"))')
    if len(levels) != 1 or len(pays) != 1 or len(chances) != 1:
        raise FactNotFound("Glorification's purchase does not set one level, take one price and roll once")
    return {
        "level_set": float(text_of(levels[0]["v"], source)),
        "set_before_paying": levels[0]["v"].start_byte < pays[0]["what"].start_byte,
        "chance": float(text_of(chances[0]["p"], source)),
    }


def read_command_rank_order(root: Node, source: bytes) -> Record:
    """``{"upgrade": 73, "text": "Each_rank_adds_…"}``, the Armory panel's text for that row.

    Raises:
        FactNotFound: If the panel has no single text for the row.
    """
    found = []
    for string, value in _texts(root, source):
        owner = string.parent.parent if string.parent else None
        while owner is not None and owner.type == "parenthesized_expression":
            owner = owner.parent
        if owner is None or owner.type != "ternary_expression":
            continue
        test = text_of(field(owner, "condition"), source)
        if test.startswith(f"{COMMAND_RANK}==") and "Research[43]" in test:
            found.append(value)
    if len(found) != 1:
        raise FactNotFound(f"the Armory panel has {len(found)} texts for row {COMMAND_RANK}, not one")
    return {"upgrade": COMMAND_RANK, "text": found[0]}


class RoyalStatuesRecord(Model):
    """The ``royal_statues`` record."""

    font: int
    glyphs: list[str]
    restore_prefix: str
    enchant_item: str
    flair_prefix: str
    flair_column: int
    marble_drop: str


ROYAL_STATUES = Fact(
    name="royal_statues",
    at=WHOLE_FILE,
    about="the Royal Statues' name pictures and the items statues and flairs spend",
    read=read_royal_statues,
    gives=RoyalStatuesRecord,
)

class Texts(Model):
    """``OrbletGlorificationRecord.texts``."""

    offer: str
    glorified: str
    no_outpost: str


class OrbletGlorificationRecord(Model):
    """The ``orblet_glorification`` record."""

    upgrade: int
    texts: Texts
    level_set: float
    set_before_paying: bool
    chance: float


ORBLET_GLORIFICATION = Fact(
    name="orblet_glorification",
    at=WHOLE_FILE,
    about="Glorification's texts, the level its purchase sets, and its chance to glorify",
    read=read_orblet_glorification,
    gives=OrbletGlorificationRecord,
)

class CommandRankOrderRecord(Model):
    """The ``command_rank_order`` record."""

    upgrade: int
    text: str


COMMAND_RANK_ORDER = Fact(
    name="command_rank_order",
    at=WHOLE_FILE,
    about="the Royal Armory panel's text naming the order of the Command Rank's units",
    read=read_command_rank_order,
    gives=CommandRankOrderRecord,
)
