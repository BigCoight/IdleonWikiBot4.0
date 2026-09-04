"""What a changed value is *about*, and how to say it in one sentence.

A drop taken apart is four lines -- item, chance, quantity, kind -- and every one
of them is a fragment of the same sentence. Said whole it is
``1100000x Coins (0.5)``, which is what the game does rather than what the
export stores.

**The reading is not the shape.** All six kinds of drop are the same four
columns, and the columns mean different things in each: a recipe's quantity is
an index into an anvil tab, a talent book's packs the talent's own number, and a
sub-table's item is a table rather than a thing. Reading any of them as a count
gives a plausible wrong number, which is why the sentence switches on ``kind``
rather than formatting the columns.

**A name is resolved, never guessed.** :class:`Names` is what the differ is
handed to turn `CardsZ27` into `Glowfish Card`; where nothing holds the id the
id itself is written, because that is a real reference a reader can look up and
it is visibly unresolved, which an invented name would not be.

Nothing here writes wikitext. A sentence is the same sentence in the terminal,
the markdown, the app and on a page; what differs is that a page draws the
subject with the wiki's own template, and :attr:`Subject.name` is what it needs
to do that.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Protocol

from pydantic import ValidationError

from idleonwikibot.core.wiki.values import number
from idleonwikibot.models.enemy.drop import Drop
from idleonwikibot.models.enums.drop_kind import DropKind
from idleonwikibot.repos.names import NameSource

#: What the game calls money in a drop table, and what a reader calls it.
COINS = "Coins"


class Names(Protocol):
    """The joins a sentence needs, as much of them as it needs.

    A protocol rather than an import: `core.wiki.source.Source` satisfies it
    already and this package does not depend on that one. A caller with no
    repositories to hand passes :data:`UNRESOLVED` and every name comes back as
    the id it went in as.
    """

    def item_name(self, internal: str) -> str: ...

    def recipe_at(self, tab: int, position: int) -> str: ...

    def talent_at(self, index: int) -> str: ...


class _Unresolved:
    """Every name as the id it came in as, for a build with nothing to ask."""

    def item_name(self, internal: str) -> str:
        return internal

    def recipe_at(self, tab: int, position: int) -> str:
        return f"SmithingRecipes{tab} {position}"

    def talent_at(self, index: int) -> str:
        return f"TalentBook {index}"


#: What a changelog uses where the build being compared has no sections to build
#: repositories from. An archived capture need not have them, and a changelog
#: that refuses to render is worse than one whose names are ids.
UNRESOLVED: Names = _Unresolved()


@dataclass(frozen=True, slots=True)
class Subject:
    """One line's sentence, and the thing the sentence is about.

    ``name`` is carried apart from ``said`` so a renderer that can draw the
    subject -- a wiki page, with `{{ItemDisplay}}` -- can put the drawing where
    the name sits without parsing the sentence back apart. A renderer that
    cannot writes ``said`` and loses nothing.
    """

    said: str
    #: The subject's display name, exactly as it appears inside ``said``. Empty
    #: where the sentence is about nothing that has a page -- a coin, a talent
    #: book slot nobody has named.
    name: str = ""
    #: Which of the game's namespaces :attr:`name` is in, where it is in one.
    names: NameSource | None = None


def _talent_index(quantity: int) -> int:
    """Which talent a talent book drop grants.

    The game packs the number into the quantity: the first digit says how many
    digits after it are the index itself.
    """
    packed = str(quantity)
    width = int(packed[0]) if packed[:1].isdigit() else 0
    return int(packed[1 : width + 1] or 0)


def _quantity(drop: Drop) -> str:
    """``1100000x `` where a drop gives many, and nothing where it gives one."""
    return f"{number(drop.quantity)}x " if float(drop.quantity) != 1 else ""


def drop_said(drop: Drop, names: Names) -> Subject:
    """One drop as a sentence, by what its columns mean for its own kind."""
    chance = f" ({number(drop.chance)})"
    if drop.kind is DropKind.Coin:
        return Subject(said=f"{_quantity(drop)}{COINS}{chance}")
    if drop.kind is DropKind.SubTable:
        return Subject(said=f"{drop.item}{chance}")
    if drop.kind is DropKind.Talent:
        talent = names.talent_at(_talent_index(int(drop.quantity)))
        return Subject(said=f"{talent}{chance}")
    if drop.kind is DropKind.Recipe:
        tab = int(drop.item.removeprefix("SmithingRecipes") or 0)
        made = names.recipe_at(tab, int(drop.quantity))
        return Subject(
            said=f"{made} Recipe{chance}", name=made, names=NameSource.ITEM
        )
    shown = names.item_name(drop.item)
    return Subject(
        said=f"{_quantity(drop)}{shown}{chance}",
        name=shown,
        names=NameSource.ITEM,
    )


#: Which models say themselves in one sentence, and how. A model is here only
#: where the sentence carries **everything the fields carry** -- `Source.render`
#: is a one-line summary that drops the chance and the quantity, and a changelog
#: using it would hide two fields with no declaration and no count.
SAID: dict[type[Any], Callable[[Any, Names], Subject]] = {Drop: drop_said}


def said_of(model: type[Any] | None, value: Any, names: Names) -> Subject | None:
    """One value's sentence, or None where its model has not got one.

    Built without validation refusing the value outright: the dict came from an
    archived export whose model may since have gained a field or changed a type,
    and a value that cannot be rebuilt is written the ordinary way -- as its
    fields, which is longer rather than wrong.
    """
    if model is None or not isinstance(value, dict):
        return None
    make = SAID.get(model)
    if make is None:
        return None
    try:
        return make(model.model_validate(value), names)
    except ValidationError:
        return None
