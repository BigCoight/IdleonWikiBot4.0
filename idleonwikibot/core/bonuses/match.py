"""Which topic a row's statement belongs to, and how sure that is.

Three routes reach a row, and they are not worth the same:

===== =======================================================================
key    The row carries the game's own machine name for the effect, and a topic
       lists it. The strongest thing there is: the developer wrote it down.
phrase A topic's hand-written phrase is in the row's text. Also strong, and a
       person's act rather than the game's.
word   The topic's name, word for word, is inside the row's text. Weak, and a
       queue of pairings for somebody to look at rather than an answer.
===== =======================================================================

**A weak pairing does not reach the export, whichever route found it.** A phrase
inside a `Mixed` field scores as low as a word match and for the same reason:
nobody has established that the words are in the half of the string that grants
something.

**Confidence comes from `core.naming.verdicts` and is not computed here.** A
second scoring function is a second thing to argue with, and the bands this
project already uses say exactly what is needed: two independent routes agree,
one strong route, one weak one.

**A row may belong to several topics, and that is not a contradiction.**
`+{% Accuracy and Defence` grants two bonuses and appears on two pages; the
judgement is made per (row, topic) pairing rather than per row, so two topics
reaching one row never read as two routes disagreeing about its name.
"""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.bonuses.statements import Statement
from idleonwikibot.core.bonuses.text import matchable, words
from idleonwikibot.core.naming.verdicts import (
    STRONG,
    Judgement,
    Route,
    Strength,
    judge,
)
from idleonwikibot.models.enums.bonus_route import BonusRoute
from idleonwikibot.repos.overrides import BonusShape, BonusTopic, BonusVerdict

#: Route names, in the vocabulary `core.naming.verdicts.NOT_INDEPENDENT` uses.
KEY_ROUTE = "bonus key"
PHRASE_ROUTE = "topic phrase"
WORD_ROUTE = "topic word"

#: How many words of a topic's name the word route needs before it will fire.
#: One word is *Total Damage* asking for *damage*, which is most of the export.
NAME_WORDS = 2


def _strength(statement: Statement) -> Strength:
    """How much a match inside this statement is worth.

    A `Mixed` field holds an effect and something else -- the lamp's wishes come
    after a paragraph of the genie declining them -- so a phrase found in one
    may be sitting in the half that grants nothing. That is a proposal for
    somebody to look at, not a row for the index.
    """
    if statement.verdict is BonusVerdict.Mixed:
        return Strength.WEAK
    return Strength.STRONG


@dataclass(frozen=True, slots=True)
class Grant:
    """One row put under one topic, with what reached it and how sure that is."""

    topic: str
    repository: str
    #: The row's key in its repository.
    key: str
    name: str
    #: The game's own words, verbatim, markers and all.
    text: str
    route: BonusRoute
    confidence: float
    #: The path the text came from, so a reader can go and look at the row.
    path: str

    @property
    def binds(self) -> bool:
        """Whether this pairing may reach the exported index.

        One rule, on the confidence: a weak pairing is a proposal whatever
        reached it. That covers both weak things at once -- a word match, and a
        phrase found inside a field that holds more than bonuses -- and decision
        22 governs both. A proposal in the export is a proposal that binds.
        """
        return self.confidence >= STRONG


def _key_route(statement: Statement, topic: BonusTopic) -> Route | None:
    """Whether the row's machine name is one this topic claims."""
    if statement.shape is not BonusShape.Key:
        return None
    if statement.text.strip().lower() not in topic.keys:
        return None
    return Route(
        origin=KEY_ROUTE,
        strength=Strength.STRONG,
        name=topic.name,
        evidence=f"{statement.repository}.{statement.path} = {statement.text!r}",
    )


def _phrase_route(statement: Statement, topic: BonusTopic) -> Route | None:
    """Whether one of the topic's phrases is in the row's text."""
    if statement.shape is BonusShape.Key:
        return None
    haystack = matchable(statement.text)
    hit = next((phrase for phrase in topic.phrases if phrase in haystack), None)
    if hit is None:
        return None
    return Route(
        origin=PHRASE_ROUTE,
        strength=_strength(statement),
        name=topic.name,
        evidence=f"{hit!r} in {statement.text!r}",
    )


def _word_route(statement: Statement, topic: BonusTopic) -> Route | None:
    """Whether the topic's name is spelled out, word for word, in the row."""
    if statement.shape is BonusShape.Key:
        return None
    wanted = words(topic.name)
    if len(wanted) < NAME_WORDS or not wanted <= words(statement.text):
        return None
    return Route(
        origin=WORD_ROUTE,
        strength=Strength.WEAK,
        name=topic.name,
        evidence=f"{' '.join(sorted(wanted))} in {statement.text!r}",
    )


def _routes(statement: Statement, topic: BonusTopic) -> list[Route]:
    """Every route that reaches this pairing, strongest kind first."""
    return [
        route
        for route in (
            _key_route(statement, topic),
            _phrase_route(statement, topic),
            _word_route(statement, topic),
        )
        if route is not None
    ]


def _best(routes: list[Route]) -> BonusRoute:
    """Which route to record, where more than one reached the pairing."""
    origins = {route.origin for route in routes}
    if KEY_ROUTE in origins:
        return BonusRoute.Key
    if PHRASE_ROUTE in origins:
        return BonusRoute.Phrase
    return BonusRoute.Word


@dataclass
class _Pairing:
    """Everything that reached one (row, topic) pairing, before it is judged."""

    routes: list[Route]
    shown: Statement


def grants(
    statements: list[Statement], topics: tuple[BonusTopic, ...]
) -> list[Grant]:
    """Every (row, topic) pairing any route reaches.

    Args:
        statements: What the rows say, from `statements.gather`.
        topics: The hand-written vocabulary.

    Returns:
        One grant per pairing. A meal reached by its `bonusKey` and by its
        `bonusText` is **one** grant carrying both routes, not two grants that
        look like corroboration; and the text it carries is the prose one, since
        a page printing `PetDmg` at a reader has told them nothing.
    """
    prose = _prose(statements)
    found: dict[tuple[str, str, str], _Pairing] = {}
    for statement in statements:
        for topic in topics:
            routes = _routes(statement, topic)
            if not routes:
                continue
            pair = (topic.id, statement.repository, statement.key)
            standing = found.get(pair)
            if standing is None:
                found[pair] = _Pairing(routes, statement)
                continue
            standing.routes += routes
            if standing.shown.shape is BonusShape.Key:
                standing.shown = statement
    return sorted(
        (_grant(topic, pair, prose) for (topic, _, _), pair in found.items()),
        key=lambda one: (one.topic, one.repository, one.key),
    )


def _prose(statements: list[Statement]) -> dict[tuple[str, str], Statement]:
    """Each row's own bonus line, for rows that have one.

    A row can be reached by its machine name alone -- the vial keyed `PetDmg`
    whose description never says so -- and a page printing `PetDmg` at a reader
    has told them nothing. This is what it prints instead.
    """
    found: dict[tuple[str, str], Statement] = {}
    for statement in statements:
        if statement.shape is not BonusShape.Key:
            found.setdefault((statement.repository, statement.key), statement)
    return found


def _grant(
    topic: str, pair: _Pairing, prose: dict[tuple[str, str], Statement]
) -> Grant:
    """One pairing, judged, and shown in the row's own words where it has any."""
    shown = pair.shown
    if shown.shape is BonusShape.Key:
        shown = prose.get((shown.repository, shown.key), shown)
    verdict: Judgement = judge(pair.routes)
    return Grant(
        topic=topic,
        repository=shown.repository,
        key=shown.key,
        name=shown.name,
        text=shown.text,
        route=_best(pair.routes),
        confidence=verdict.confidence,
        path=shown.path,
    )
