"""What a cost, a reward or a quest's condition is about, as one sentence (:mod:`core.diff.subjects`)."""

from __future__ import annotations

from idleonwikibot.core.diff.subject import COINS, Names, Subject, SubjectKind
from idleonwikibot.core.wiki.values import reading
from idleonwikibot.models._core.common.component import Component
from idleonwikibot.models._core.component_kind import ComponentKind
from idleonwikibot.models.enemies.numbers import positional
from idleonwikibot.models.npcs.dialogue import NpcCustomRequirement
from idleonwikibot.models.npcs.exp_type import ExpType

#: The kinds a renderer draws by their number: a liquid, an essence.
DRAWN_KINDS = {ComponentKind.Liquid: SubjectKind.Liquid, ComponentKind.Summon: SubjectKind.Essence}


def component_said(part: Component, names: Names) -> Subject:
    """One ingredient or reward as a sentence, the way a drop is one: ``10000x Copper Ore``, ``30x Coins``,
    ``20x Class Experience``.

    An item is drawn, coins by their amount, and a liquid and an essence by their number
    (:data:`DRAWN_KINDS`). The other kinds are an index into a table of their own (``Spice 2``, ``Meal 14``)
    with nothing on the wiki filed under that number, so the sentence says what the game says.

    A negative quantity is the game's way of saying "this, and the amount is somewhere else", so no count
    is written for one.
    """
    amount = "" if part.quantity < 0 else f"{reading(part.quantity)}x "
    if part.kind is ComponentKind.Item:
        shown = names.item_name(part.item)
        return Subject(said=f"{amount}{shown}", shown=shown, kind=SubjectKind.Item)
    if amount and part.kind is ComponentKind.Coin:
        said = f"{amount}{COINS}"
        return Subject(said=said, shown=said, argument=positional(part.quantity), kind=SubjectKind.Coins)
    track = part.item.removeprefix(ComponentKind.Experience)
    if amount and part.kind is ComponentKind.Experience and track.isdigit() and int(track) in set(ExpType):
        return Subject(said=f"{amount}{ExpType(int(track)).name} Experience")
    reference = f"{part.kind} {part.item}".rstrip()
    drawn = DRAWN_KINDS.get(part.kind)
    if drawn is not None and part.item:
        return Subject(said=f"{amount}{reference}", shown=reference, argument=part.item, kind=drawn)
    return Subject(said=f"{amount}{reference}")


#: How a condition's comparison reads; one the game adds is written as it names it.
COMPARED = {"GreaterEqual": "≥", "Greater": ">", "LessEqual": "≤", "Less": "<", "Equal": "="}


def custom_requirement_said(need: NpcCustomRequirement, names: Names) -> Subject:
    """A quest's condition as one sentence, so a change reads whole: ``Kill Frogs ≥ 25, counted from 0``."""
    compared = COMPARED.get(need.comparison, need.comparison)
    return Subject(said=f"{need.description} {compared} {need.target}, counted from {need.start}")
