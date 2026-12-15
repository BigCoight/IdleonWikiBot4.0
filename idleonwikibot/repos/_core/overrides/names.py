"""Readers of ``names/``: asset families, item routes, logic inputs, code grants and filler item names."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from functools import lru_cache

from idleonwikibot.models.overrides.names.filler_item_names import FillerItemNamesFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos._core.overrides.loader import CONFIRMED, VERDICTS, load


@dataclass(frozen=True, slots=True)
class FamilyBinding:
    """Which table an asset family's trailing number counts through.

    ``SumUpgIc7.png`` is the eighth summoning upgrade's icon, so the family
    ``SumUpgIc`` binds to ``SummoningUpgradeRepo`` at offset 0. Every binding
    carries the evidence it rests on, because the alternative -- a plausible
    guess indistinguishable from a checked fact -- is how wrong names reach the
    wiki.
    """

    prefix: str
    repo: str
    #: Index of the first member. ``Statue1`` is the first statue, so offset 1.
    offset: int
    #: Why this binding is believed: ``code``, ``count``, ``wiki``.
    evidence: str
    #: How to turn the index into the repository's own key, when position is not
    #: the right way in. ``2CardsA7.png`` is the card keyed ``A7``, so the card
    #: families bind with ``key = "A{index}"``. Empty means index by position.
    key: str = ""
    #: `confirmed` by default: writing a binding down is a person's act. A
    #: `rejected` one keeps the repository that was turned down, so the next
    #: round does not offer the same binding again, and it does not name a
    #: single picture.
    verdict: str = CONFIRMED
    note: str = ""
    #: How sure the route that proposed this binding was, on `naming.verdicts`'
    #: scale. ``0.0`` on an entry a person typed, for the reason
    #: :class:`SaveIndex` gives.
    confidence: float = 0.0

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED


@lru_cache(maxsize=1)
def asset_families() -> dict[str, FamilyBinding]:
    """Asset-family bindings, keyed by prefix.

    Raises:
        ValueError: If a binding is missing a field or names a duplicate prefix.
            A half-written binding would name assets after the wrong rows.
    """
    bindings: dict[str, FamilyBinding] = {}
    for entry in load("asset_families").get("family", []):
        try:
            binding = FamilyBinding(
                prefix=str(entry["prefix"]),
                repo=str(entry["repo"]),
                offset=int(entry.get("offset", 0)),
                key=str(entry.get("key", "")),
                evidence=str(entry["evidence"]),
                verdict=str(entry.get("verdict", CONFIRMED)),
                note=str(entry.get("note", "")),
                confidence=float(entry.get("confidence", 0.0)),
            )
        except KeyError as missing:
            raise ValueError(
                f"An asset family binding has no {missing} field: {entry}"
            ) from None
        if binding.verdict not in VERDICTS:
            raise ValueError(
                f"The {binding.prefix!r} binding has verdict "
                f"{binding.verdict!r}, not one of {'/'.join(VERDICTS)}."
            )
        if binding.prefix in bindings:
            raise ValueError(f"Two bindings for the asset family {binding.prefix!r}.")
        bindings[binding.prefix] = binding
    return bindings


@lru_cache(maxsize=1)
def bound_asset_families() -> dict[str, FamilyBinding]:
    """The bindings that actually name pictures -- the confirmed ones.

    `asset_families` is every entry in the file, rejections included, because
    the review queue needs to see what was turned down. Anything that *names*
    a picture reads this instead.
    """
    return {
        prefix: binding
        for prefix, binding in asset_families().items()
        if binding.is_confirmed
    }


class RouteVerdict(StrEnum):
    """What a repository's item ids are saying about the item."""

    #: The row hands the item to a player.
    Source = "Source"
    #: The row spends the item.
    Use = "Use"
    #: Both, in different fields -- a recipe makes one item and eats five.
    SourceAndUse = "SourceAndUse"
    #: The row refers to the item for some other reason: it has a picture, a
    #: slab position, a set, or a name that happens to spell an item id.
    Mention = "Mention"

    @property
    def sources(self) -> bool:
        """Whether a repository with this verdict may contribute a source."""
        return self in (RouteVerdict.Source, RouteVerdict.SourceAndUse)

    @property
    def uses(self) -> bool:
        """Whether a repository with this verdict may contribute a use."""
        return self in (RouteVerdict.Use, RouteVerdict.SourceAndUse)


@dataclass(frozen=True, slots=True)
class ItemRoute:
    """What one repository's item ids mean, and which field carries them."""

    repository: str
    verdict: RouteVerdict
    #: The field or fields the item id is read from, so a reason can be checked
    #: against a row rather than argued about.
    fields: str
    #: Items the sweep counted when the entry was written.
    sample: int
    reason: str


@lru_cache(maxsize=1)
def item_routes() -> dict[str, ItemRoute]:
    """What each repository's item ids mean, keyed by repository class name.

    `ItemSourceRepo` may only take a route from a repository whose verdict
    ``sources``, and `ItemUsageRepo` only from one whose verdict ``uses``. A
    repository that references an item and is absent from this map is
    unclassified, and the report refuses it rather than treating it as harmless
    -- **a reference is not a source**, and the commonest way to get that wrong
    is to sweep every repository for item ids and believe the total.

    Raises:
        ValueError: If an entry is missing a field, or names a verdict that is
            not one of the four. A half-written entry would let a repository
            through the guard without anyone having decided about it.
    """
    routes: dict[str, ItemRoute] = {}
    for entry in load("item_routes").get("route", []):
        try:
            verdict = RouteVerdict(str(entry["verdict"]))
        except KeyError:
            raise ValueError(f"An item-route entry has no verdict: {entry}") from None
        except ValueError:
            raise ValueError(
                f"{entry.get('repository')!r} has verdict {entry['verdict']!r}, "
                f"which is not one of {', '.join(one.value for one in RouteVerdict)}"
            ) from None
        try:
            route = ItemRoute(
                repository=str(entry["repository"]),
                verdict=verdict,
                fields=str(entry["fields"]),
                sample=int(entry["sample"]),
                reason=str(entry["reason"]),
            )
        except KeyError as missing:
            raise ValueError(
                f"An item-route entry has no {missing} field: {entry}"
            ) from None
        if not route.reason.strip():
            raise ValueError(f"{route.repository!r} states no reason for its verdict")
        routes[route.repository] = route
    return routes


@dataclass(frozen=True, slots=True)
class LogicInput:
    """What one input of one logic rule is for.

    A name belongs to one rule. `t` is the atom in ``AtomCollider.AtomBonuses``
    and something else in the next branch, so a global binding would be wrong
    hundreds of times over -- which is why the key carries the rule.
    """

    #: ``Function.Branch``, as the deciphered pages name it.
    rule: str
    #: The minified parameter, e.g. ``t``.
    input: str
    name: str
    #: `confirmed` -- checked by a person, and printed unmarked.
    #: `proposed` -- has evidence, has nobody's word for it, and is printed
    #: only under ``--with-proposals``, marked.
    verdict: str
    evidence: str
    #: How sure the route that produced the name was, on `naming.verdicts`'
    #: scale. ``0.0`` on an entry a person typed, for the reason
    #: :class:`SaveIndex` gives: a hand-written name has a person behind it and
    #: no band.
    confidence: float = 0.0

    @property
    def is_confirmed(self) -> bool:
        return self.verdict == CONFIRMED


@lru_cache(maxsize=1)
def logic_inputs() -> dict[tuple[str, str], LogicInput]:
    """Every recorded input name, keyed by rule and minified parameter.

    Raises:
        ValueError: If an entry is missing a field or carries an unknown
            verdict. Same reasoning as :func:`save_indexes`: a half-recorded
            name would either reach the logic with nobody having agreed to it,
            or sit in the file looking answered while naming nothing.
    """
    found: dict[tuple[str, str], LogicInput] = {}
    for entry in load("logic_inputs").get("input", []):
        try:
            recorded = LogicInput(
                rule=str(entry["rule"]),
                input=str(entry["input"]),
                name=str(entry["name"]),
                verdict=str(entry["verdict"]),
                evidence=str(entry["evidence"]),
                confidence=float(entry.get("confidence", 0.0)),
            )
        except KeyError as missing:
            raise ValueError(
                f"A logic-input entry has no {missing} field: {entry}"
            ) from None
        if recorded.verdict not in VERDICTS:
            raise ValueError(
                f"{recorded.rule} input {recorded.input!r} has verdict "
                f"{recorded.verdict!r}, not one of {'/'.join(VERDICTS)}."
            )
        found[(recorded.rule, recorded.input)] = recorded
    return found


@dataclass(frozen=True, slots=True)
class CodeGrantName:
    """What one handler in the game's code is, in words a player uses."""

    #: The reference exactly as ``ItemCodeGrantRepo`` records it.
    handler: str
    #: The name Stencyl's own table gives the number in the handler, at the
    #: build the entry was written on. The number is the identity and this is
    #: the evidence: a mismatch means the numbering moved and the entry can no
    #: longer be trusted, which is reported rather than carried.
    actor: str
    #: What to show. Empty is not allowed -- a handler nobody has established
    #: is left out of the file rather than given a blank name in it.
    name: str
    reason: str
    #: The `SourceKind` a grant from this handler is published as, where the
    #: handler is a place a reader can go (a shop, a skill, the dungeons).
    #: Empty for a handler that names no such place: its grants stay
    #: unpublished.
    publish_as: str = ""


@lru_cache(maxsize=1)
def code_grant_names() -> dict[str, CodeGrantName]:
    """Every handler a person has named, keyed by the handler reference.

    Raises:
        ValueError: If an entry is missing a field, names a handler twice, or
            carries an empty name. A blank name here is indistinguishable from
            a handler nobody has looked at, and the difference is the point of
            the file.
    """
    named: dict[str, CodeGrantName] = {}
    for entry in load("code_grants").get("handler", []):
        try:
            one = CodeGrantName(
                handler=str(entry["handler"]),
                actor=str(entry["actor"]),
                name=str(entry["name"]),
                reason=str(entry["reason"]),
                publish_as=str(entry.get("publish_as", "")),
            )
        except KeyError as missing:
            raise ValueError(f"A code grant entry has no {missing} field: {entry}") from None
        if not one.name.strip():
            raise ValueError(f"{one.handler} is named with an empty string")
        if one.handler in named:
            raise ValueError(f"{one.handler} is named twice")
        named[one.handler] = one
    return named



def is_filler_for(display_name: str, internal: str) -> bool:
    """Whether ``display_name`` is a filler the item table gives ``internal`` in place of its own name
    (:func:`filler_item_names`): a filler that does not truly name that id."""
    real = filler_item_names().get(display_name.strip().lower())
    return real is not None and internal not in real


def filler_item_names() -> dict[str, frozenset[str]]:
    """Each name the item table gives several items in place of their own, lowercased, and the ids it truly names.

    Raises:
        ValueError: If a name is empty or listed twice.
    """
    found: dict[str, frozenset[str]] = {}
    for entry in override_file(FillerItemNamesFile).filler:
        name = entry.name.strip().lower()
        if not name:
            raise ValueError(f"A filler item name entry has no name: {entry}")
        if name in found:
            raise ValueError(f"{name!r} is listed twice")
        found[name] = frozenset(entry.real)
    return found
