"""Readers of ``names/bonus_fields.toml``: what each bonus field of a repository is."""

from __future__ import annotations

from dataclasses import dataclass, replace
from enum import StrEnum
from functools import lru_cache
from typing import Any

from idleonwikibot.repos._core.overrides.loader import load


class BonusVerdict(StrEnum):
    """What one text field of a repository is saying."""

    #: The field states what the row grants.
    Effect = "Effect"
    #: The same effect in a shorter wording, for a cramped place on screen.
    Label = "Label"
    #: What the row asks of the player, rather than what it gives.
    Requirement = "Requirement"
    #: An item or a currency handed over, and not a standing bonus.
    Reward = "Reward"
    #: No effect is stated here. A joke, a location hint, engine metadata.
    Flavour = "Flavour"
    #: More than one kind of thing in one field.
    Mixed = "Mixed"
    #: The rest of another field's sentence.
    Continuation = "Continuation"


class BonusShape(StrEnum):
    """What form a field states its effect in."""

    #: A sentence for a player -- ``+{% Total Damage``.
    Prose = "prose"
    #: The statistic's name and nothing else -- ``Base Damage``. The number is
    #: in the row's own columns, so a reader needs both.
    Stat = "stat"
    #: The game's own machine name -- ``PetDmg``. Never shown to a player, and
    #: the only evidence in this project that two differently worded bonuses
    #: are the same bonus.
    Key = "key"
    #: Not a statement of an effect in any of the three forms above -- an item
    #: id, a letter, the game's own filler.
    NoText = "none"


@dataclass(frozen=True, slots=True)
class BonusField:
    """One repository field, and what it is saying about the row."""

    repository: str
    #: The field path within one row, ``[]`` marking a list. The unit is the
    #: pair and never the repository: `SpecificItemRepo` has ``effect`` at four
    #: paths and it means three different things across them.
    path: str
    verdict: BonusVerdict
    shape: BonusShape
    #: Non-empty strings at that path when the entry was written.
    rows: int
    #: Of those, how many carried a substitution marker.
    marked: int
    reason: str

    @property
    def states_effect(self) -> bool:
        """Whether the whole field is a statement of what the row grants."""
        return self.verdict is BonusVerdict.Effect

    @property
    def readable(self) -> bool:
        """Whether a bonus index may read this field at all.

        ``Mixed`` is included and ``Effect`` is not the same as it: a mixed
        field does state effects, on some of its rows or in half of each string,
        so refusing it outright loses real bonuses -- the lamp's wishes and the
        big fish's are both written after a line of flavour and an ``@``. What
        it costs is certainty, and the matcher pays that by treating anything
        found in one as weak.
        """
        return self.verdict in (BonusVerdict.Effect, BonusVerdict.Mixed)


@lru_cache(maxsize=1)
def bonus_fields() -> dict[tuple[str, str], BonusField]:
    """Which field of each repository holds the effect, keyed by repository and path.

    A field that carries text and has no entry is unclassified, and the bonus
    report refuses it rather than reading it: **the obvious field is often
    flavour** -- a meal's ``description`` is a joke about the food and its
    effect is in ``bonusText`` -- and the commonest way to publish nonsense here
    is to sweep every ``description`` in the export and believe the total.

    Raises:
        ValueError: If an entry is missing a field, or names a verdict or a
            shape that is not one of the declared ones. A half-written entry
            would let a field through the guard without anyone having read it.
    """
    found: dict[tuple[str, str], BonusField] = {}
    for entry in load("bonus_fields").get("field", []):
        field = _bonus_field(entry)
        found[field.repository, field.path] = field
    from idleonwikibot.repos._core.combined_captures import combined_repositories

    # A combined repository's fields are its sources', judged once there.
    for combined in combined_repositories():
        sources = {source.__name__ for source in combined.sources()}
        for (repository, path), field in list(found.items()):
            if repository in sources:
                found.setdefault((combined.__name__, path), replace(field, repository=combined.__name__))
    return found


def _bonus_field(entry: dict[str, Any]) -> BonusField:
    """One entry of ``bonus_fields.toml``, checked."""
    try:
        verdict = BonusVerdict(str(entry["verdict"]))
        shape = BonusShape(str(entry["shape"]))
    except KeyError as missing:
        raise ValueError(f"A bonus-field entry has no {missing} field: {entry}") from None
    except ValueError:
        raise ValueError(
            f"{entry.get('repository')}.{entry.get('path')} has verdict "
            f"{entry.get('verdict')!r} and shape {entry.get('shape')!r}; the "
            f"verdicts are {', '.join(one.value for one in BonusVerdict)} and the "
            f"shapes are {', '.join(one.value for one in BonusShape)}"
        ) from None
    try:
        field = BonusField(
            repository=str(entry["repository"]),
            path=str(entry["path"]),
            verdict=verdict,
            shape=shape,
            rows=int(entry["rows"]),
            marked=int(entry["marked"]),
            reason=str(entry["reason"]),
        )
    except KeyError as missing:
        raise ValueError(f"A bonus-field entry has no {missing} field: {entry}") from None
    if not field.reason.strip():
        raise ValueError(f"{field.repository}.{field.path} states no reason")
    return field
