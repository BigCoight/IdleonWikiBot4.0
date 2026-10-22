"""Bonus rows whose text and whose effect in the game's code disagree.

Two disagreements are judged, each from the bonus flow (`StatBonusRepo`), never
from what a page says:

- **A multiplier read as a percentage.** The text shows the row's value as a
  multiplier (``{x``), and every place any stat reads the row is a
  ``1 + v/100`` factor (``percent`` or ``percent group``). ``}x`` is the game's
  own display of ``1 + v/100`` and agrees; ``1.{x`` shows the same. A written
  multiplier (``*1.05x Jade Gain``) is left out: read as ``1 + 5/100`` it agrees,
  and the flow holds no value to tell it apart.
- **"All Stats" short of the four.** The text says all stats, and the row,
  followed through each stat's ``includes``, reaches fewer than STR, AGI, WIS
  and LUK. A row read one slot per stat (a star sign) is judged on all its
  slots together.
- **"All characters" read per character.** A talent's text says it works on
  all characters, and the flow reads it with ``GetTalentNumber``: the level of
  the character playing. A talent that does work on all characters is read
  with ``getbonus2(..., -1)``, the highest level on the account.

Two more are judged from repositories, not the flow (:func:`capped`,
:func:`scaled`):

- **A main bonus capped below its text.** A rule reads an artifact's main bonus
  through ``min`` (``SailingArtifact.main_cap``), and the most its forms' text
  multiplies the bonus to is past the cap.
- **A blessing scaled by the character.** The game multiplies a god's blessing
  by a factor between two bounds (``DivinityGod.blessing_scale_low``), which
  its text and its table's value a level do not say.

Other readings (``{%`` against an own multiplier, the stat a text names) are
left out: the stacking kind cannot tell a scaling term from a missing ``/100``.

The flow does not see what a screen writes in place of a mark, so a person
judges each row once (``overrides/names/text_effect.toml``): the screen agrees
with the code, or a page shows the disagreement. A judgement rests on the
row's text, and is stale once the text changes or the row stops disagreeing.
"""

from __future__ import annotations

import re
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass

from idleonwikibot.models.misc.stat_bonus import StatBonus
from idleonwikibot.models.world5.divinity_god import DivinityGod
from idleonwikibot.models.world5.sailing_artifact import SailingArtifact
from idleonwikibot.repos.overrides import load

MULTIPLIER = "multiplier read as a percentage"
ALL_STATS = "all stats short of the four"
ALL_CHARACTERS = "all characters, read per character"
CAPPED = "main bonus capped below its text"
SCALED = "scaled by the character"
#: The value shown as a multiplier; not ``}x`` and not ``1.{x``.
RAW_MULTIPLIER = re.compile(r"(?<!1\.)\{\s?x")
PERCENT_KINDS = frozenset({"percent", "percent group"})
SAYS_ALL_STATS = re.compile(r"\ball stats?\b", re.IGNORECASE)
#: The stats "All Stats" names, as `stat_names.toml` names them.
FOUR = ("STR", "AGI", "WIS", "LUK")
SAYS_ALL_CHARACTERS = re.compile(r"\bworks? on all char(?:acter)?s\b", re.IGNORECASE)
#: The flow's term for a talent read at the playing character's own level.
OWN_TALENT = "GetTalentNumber("
#: How an artifact form's text says it multiplies the main bonus; form ``n`` (Ancient is 2) multiplies by ``n``.
MULTIPLIES = "The artifact's main bonus is"
FORMS = ("ancient", "eldritch", "sovereign", "omnipotent", "transcendent", "verisimilitude")


@dataclass(frozen=True, slots=True)
class Mismatch:
    """One row whose text and effect disagree."""

    kind: str
    repository: str
    key: str
    name: str
    text: str
    #: The stats that read the row, by name, in order.
    stats: tuple[str, ...]
    #: For ``ALL_STATS``: which of the four it reaches.
    reaches: tuple[str, ...] = ()
    #: For ``CAPPED``: the cap. For ``SCALED``: the value a level, and the factor's bounds.
    values: tuple[float, ...] = ()

    def render(self) -> str:
        if self.kind == ALL_STATS:
            where = f"reaches {', '.join(self.reaches) or 'none of them'}"
        elif self.kind in (CAPPED, SCALED):
            where = f"read as {', '.join(f'{one:g}' for one in self.values)}"
        else:
            where = f"read in {', '.join(self.stats)}"
        return f"{self.repository} {self.key} ({self.kind}): {self.text!r}, {where}"


def _name(stat: StatBonus) -> str:
    return stat.name or stat.id


def _reach(stats: list[StatBonus]) -> dict[str, set[str]]:
    """Each stat's id, with the ids of every stat reading it through ``includes``, itself among them."""
    named = {_name(one): one.id for one in stats}
    readers: dict[str, set[str]] = defaultdict(set)
    for one in stats:
        for held in one.includes:
            readers[named.get(held, held)].add(one.id)
    reach: dict[str, set[str]] = {}
    for one in stats:
        seen, todo = {one.id}, [one.id]
        while todo:
            for reader in readers.get(todo.pop(), ()):
                if reader not in seen:
                    seen.add(reader)
                    todo.append(reader)
        reach[one.id] = seen
    return reach


def mismatches(stats: Iterable[StatBonus]) -> list[Mismatch]:
    """Every row of the stats' grants whose text and effect disagree, by repository and key."""
    listed = list(stats)
    by_row: dict[tuple[str, str], list[tuple[StatBonus, int]]] = defaultdict(list)
    for stat in listed:
        for at, grant in enumerate(stat.grants):
            by_row[(grant.repository, grant.key)].append((stat, at))
    reach = _reach(listed)
    four = {one.id: _name(one) for one in listed if _name(one) in FOUR}
    found: list[Mismatch] = []
    for (repository, key), uses in sorted(by_row.items()):
        grants = [stat.grants[at] for stat, at in uses]
        text = next((one.text for one in grants if one.text), "")
        if not text:
            continue
        names = tuple(dict.fromkeys(_name(stat) for stat, _ in uses))
        row = (repository, key, grants[0].name, text, names)
        kinds = {kind for one in grants for kind in one.stacks}
        if RAW_MULTIPLIER.search(text) and kinds and kinds <= PERCENT_KINDS:
            found.append(Mismatch(MULTIPLIER, *row))
        if SAYS_ALL_STATS.search(text):
            reached = set().union(*(reach[stat.id] for stat, _ in uses)) & set(four)
            if len(reached) < len(FOUR):
                found.append(Mismatch(ALL_STATS, *row, reaches=tuple(four[one] for one in sorted(reached))))
        if SAYS_ALL_CHARACTERS.search(text) and all(one.term.startswith(OWN_TALENT) for one in grants):
            found.append(Mismatch(ALL_CHARACTERS, *row))
    return found


def claimed_multiplier(artifact: SailingArtifact) -> int:
    """The most any of the artifact's forms says it multiplies the main bonus by; 1 where none does."""
    said = [at for at, form in enumerate(FORMS, start=2)
            if str(getattr(artifact, f"{form}_bonus") or "").startswith(MULTIPLIES)]
    return max(said, default=1)


def capped(artifacts: Iterable[SailingArtifact]) -> list[Mismatch]:
    """Every artifact a rule caps below the most its forms' text multiplies the main bonus to."""
    return [
        Mismatch(CAPPED, "SailingArtifactRepo", str(one.name), str(one.name), str(one.bonus), (),
                 values=(float(one.main_cap),))
        for one in artifacts
        if one.main_cap is not None and float(one.qty_bonus) * claimed_multiplier(one) > float(one.main_cap)
    ]


def scaled(gods: Iterable[DivinityGod]) -> list[Mismatch]:
    """Every god whose blessing the game scales by a factor its text does not say."""
    return [
        Mismatch(SCALED, "DivinityGodRepo", str(one.name), str(one.name), str(one.blessing_bonus), (),
                 values=(float(one.blessing_per_level), float(one.blessing_scale_low), float(one.blessing_scale_high)))
        for one in gods
        if one.blessing_scale_low is not None and one.blessing_scale_high is not None
    ]


#: What a judged row can be.
KINDS = ("agrees", "shown")


@dataclass(frozen=True, slots=True)
class Judgement:
    """A person's verdict on one reported row, resting on its text."""

    repository: str
    key: str
    text: str
    kind: str
    why: str
    #: Where a ``shown`` row's note is drawn.
    page: str = ""

    def covers(self, found: Mismatch) -> bool:
        return (found.repository, found.key, found.text) == (self.repository, self.key, self.text)


def judgements() -> list[Judgement]:
    """Every verdict the override file holds.

    Raises:
        ValueError: If an entry has an unknown kind, no reason, or is ``shown`` with no page.
    """
    found = []
    for one in load("text_effect").get("row", []):
        judged = Judgement(str(one["repository"]), str(one["key"]), str(one["text"]), str(one["kind"]),
                           str(one.get("why", "")), str(one.get("page", "")))
        if judged.kind not in KINDS or not judged.why or (judged.kind == "shown") != bool(judged.page):
            raise ValueError(f"text_effect: {judged.repository} {judged.key} needs a kind of {', '.join(KINDS)}, "
                             "a reason, and a page exactly when shown")
        found.append(judged)
    return found


@dataclass(frozen=True, slots=True)
class Review:
    """One build's reported rows, sorted by whether a person has judged them."""

    #: The rows no one has judged.
    open: list[Mismatch]
    judged: list[tuple[Mismatch, Judgement]]
    #: The verdicts that cover no reported row: the text changed, or the row agrees now.
    stale: list[Judgement]


def review(stats: Iterable[StatBonus], others: Iterable[Mismatch] = ()) -> Review:
    """:func:`mismatches`, and ``others`` (:func:`capped`, :func:`scaled`), with each row a verdict covers set apart."""
    found = mismatches(stats) + list(others)
    verdicts = judgements()
    judged = [(one, verdict) for one in found for verdict in verdicts if verdict.covers(one)]
    held = {id(verdict) for _, verdict in judged}
    covered = {id(one) for one, _ in judged}
    return Review([one for one in found if id(one) not in covered], judged,
                  [one for one in verdicts if id(one) not in held])
