"""One schema for every unnamed thing, and a confidence nobody has to argue with.

Six subjects ask the same question -- *what is this called?* -- of six different
kinds of thing: a numbered save slot, an entry of a ragged section, a rule's
input letter, an asset family, a dispatch key, a table nothing reads. Until this
module each carried its own answer in its own shape, so "how much of the game is
named" could not be asked at all.

**Every row gets a verdict; not every row gets a name.** ``unreachable`` is a
real answer and the most common one, and it is recorded with the routes that
were run and found nothing, so the next round does not run them again and a
reader can see the ceiling rather than a silence.

**Confidence is derived, never assigned.** It is a function of which routes
reached the row and whether they are independent of each other, and it is
written down here in one place because a number nobody can define is a plausible
name with a decimal point on it -- worse than the name, because it looks
objective.

The bands, and what each means:

===== ======================================================================
0.9   A strong route names it, and a second independent route reached the row
      and did not contradict. Where both routes name it they share a word of
      four letters or more; **usually only one of them names it at all.**
0.7   One strong route, and nothing else reaching the row either way.
0.4   Two routes reach it and share no word. Ranked *low*, not adjudicated:
      a disagreement is a finding, and neither side is quietly preferred.
0.2   One weak route. It names the *system* the thing belongs to and not the
      thing, so a row here carries no name at all -- what it carries is
      somewhere to start.
===== ======================================================================

**0.9 is not two names agreeing, and reading it that way overstates it.** A
route that reaches the row and has nothing to call it corroborates -- that is
deliberate, and :func:`judge` says why -- but the two are not worth the same and
the band cannot tell them apart. Measured on 1.20d, **762 of the 763 rows at 0.9
had exactly one route that produced a name**; the corroboration was a save whose
length cleared the table, or a write shape. So the reviewer's question at 0.9 is
*what did the second route actually see*, which is why every route's evidence is
carried to the queue rather than a score alone.

A size or shape coincidence is not a route and scores nothing. 127 asset
families match some table's row count exactly and nearly all of it meant
nothing; a slot written only with the literal 10 says a ten went in and nothing
about what a ten means there.

**Only ``confirmed`` binds.** Nothing here promotes anything: a person does
that, one row at a time, and until they do the deciphered logic goes on saying
``save.OptionsListAccount[369]``, which admits it is unidentified.
"""

from __future__ import annotations

import re
from collections.abc import Iterable, Sequence
from dataclasses import dataclass, field
from enum import StrEnum

#: Two independent routes agree.
AGREED = 0.9

#: One strong route, nothing against it.
STRONG = 0.7

#: Two routes reach it and read it differently.
CONTESTED = 0.4

#: One weak route, which names a subject rather than a thing.
WEAK = 0.2

#: What each band means, in the words a reader needs beside the number. Kept
#: here rather than beside each thing that prints it: the report and the review
#: page had a copy each, they had already drifted apart in wording, and a band
#: described two ways is a band nobody can quote.
#:
#: **0.9 does not say "two names agree"**, because on 1.20d only one row of 763
#: had two routes that both produced a name. What it says is what actually
#: happened, and the reviewer reads the routes' own evidence for the rest.
BAND_MEANING: dict[float, str] = {
    AGREED: "a strong route, and a second that reached the row and did not "
    "contradict it -- usually without naming it",
    STRONG: "one strong route, and nothing else reaching the row",
    CONTESTED: "two routes, and they read it differently",
    WEAK: "one weak route -- a system, not a name",
}

#: Words this short carry no signal -- "the", "own", "max" match each other's
#: names by accident, and a word test that fires on them agrees with everything.
WORD_LENGTH = 4

#: Words long enough to pass :data:`WORD_LENGTH` and still say nothing about
#: what a thing holds. Without these, `BugInfo` and `RefineryInfo` agree on
#: being information.
EMPTY_WORDS = frozenset({"info", "list", "data", "stuff", "bonus"})


class Verdict(StrEnum):
    """What has been decided about one row.

    ``rejected`` is the one a review queue cannot do without: without it every
    regeneration re-proposes the name that was already declined, and the queue
    only ever grows. A rejected row keeps the name that was rejected, so the
    same suggestion is never made twice.
    """

    #: A person said so. This is the only one that binds.
    CONFIRMED = "confirmed"
    #: A route produced it, with evidence and a score. Never binds.
    PROPOSED = "proposed"
    #: A person said no. Never proposed again.
    REJECTED = "rejected"
    #: No route reaches it, and ``tried`` says which were run.
    UNREACHABLE = "unreachable"


class Strength(StrEnum):
    """How much one route's evidence is worth on its own."""

    #: The route can produce a name that means something: the game's own code
    #: with a word for the thing, or somebody who read a real save.
    STRONG = "strong"
    #: The route says which system the thing belongs to and not what it holds.
    #: `_customEvent_EmperorDed` is the developer's own word for the occasion
    #: and still does not say what slot 369 counts.
    WEAK = "weak"


@dataclass(frozen=True, slots=True)
class Route:
    """One way of reaching one row, and what it saw.

    Args:
        origin: Which route this is, in the vocabulary
            :data:`INDEPENDENT_PAIRS` uses. Never blended: where a name came
            from is part of what it is worth.
        strength: Whether the route can name the thing or only its system.
        name: What it says the thing is called, or ``None`` where the route
            reached the row and had no name to offer.
        evidence: What this route actually saw, in its own terms, quoted
            closely enough that a reader can check it.
    """

    origin: str
    strength: Strength
    name: str | None
    evidence: str
    #: Whether this route's name may stand on its own as a proposal.
    #:
    #: The write inference is the route this exists for. Measured over the
    #: corpus, it **never produces an English phrase by itself**: of 813
    #: write-derived proposals, 508 had no name at all and 67 of the 305 named
    #: were *the container the value was read from* -- ``save.UserInfo[0]``
    #: written out of ``OptionsList``, on a slot holding the username. Printing
    #: that inside a formula is a plausible wrong answer where a bare number was
    #: honest. What the route is worth is its **agreement**: it reaches a slot
    #: independently, so where a transcription says the same thing that is two
    #: routes, and where it says something else that is a finding.
    names_alone: bool = True


#: Which pairs of routes are independent of each other. Agreement between two
#: routes only raises a score when they are, and the check is a declared list
#: rather than "they are different functions" because two routes reading the
#: same evidence agree whatever their code looks like.
#:
#: ``write`` against ``idleon-efficiency`` is the pair Task 24 checked: 3.0
#: never named a save index, so nothing this project holds shares an origin with
#: that project's atlas. **A new route is not independent of anything until it
#: is checked and added here**, so it can corroborate nothing by arriving.
INDEPENDENT_PAIRS: frozenset[frozenset[str]] = frozenset(
    {
        frozenset({"write", "idleon-efficiency"}),
        frozenset({"rule", "content"}),
        frozenset({"filename", "rule"}),
        frozenset({"paired index", "saves"}),
    }
)

#: Routes deliberately **not** declared independent, and why, so the next reader
#: does not have to work out whether it was an oversight.
#:
#: ``paired index`` against ``write`` reads the same bundle, and the two claims
#: are not the same claim: the write says something goes into the slot, and the
#: pairing says which table's rows the container is indexed by. A write reaching
#: a slot corroborates that the slot is written and says nothing at all about the
#: alignment, so pairing them would lift most aligned slots to 0.9 on evidence
#: that does not bear on the question. A real save is a different matter: it was
#: written by the server, this project did not produce it, and its length either
#: fits the table or refutes it.
#: ``compared`` against ``paired index`` and against ``walked`` read the same
#: bundle and, worse, often the same expression: a run is walked by the loop
#: whose body holds the comparison, and the shipped table the container is
#: aligned to is the one the compared block indexes. Three routes agreeing there
#: is one fact counted three times. None of the three names anything either, so
#: nothing turns on it -- it is written down because the next reader will look
#: for the pair and has to find out it was refused rather than forgotten.
#: ``bonus key`` against ``topic phrase`` is the same refusal in a newer
#: subject. The phrases in ``overrides/names/bonus_topics.toml`` were written
#: by a person reading the rows the keys already reached, so a row found by both
#: is one fact counted twice and must not score as agreement.
NOT_INDEPENDENT = frozenset(
    {
        frozenset({"bonus key", "topic phrase"}),
        frozenset({"paired index", "write"}),
        frozenset({"compared", "paired index"}),
        frozenset({"compared", "walked"}),
        frozenset({"compared", "block"}),
        frozenset({"block", "walked"}),
    }
)


#: Words, splitting camel case as well as punctuation. ``MoneyBANK`` has to come
#: apart into ``money`` and ``bank`` or it never matches "Most money held in
#: storage", and the two get reported as contradicting each other when they are
#: the same answer twice.
_WORD = re.compile(r"[A-Z]+(?![a-z])|[A-Z][a-z]+|[a-z]+|\d+")


def words(text: str) -> set[str]:
    """The words of a name worth comparing against another name's."""
    return {
        part.lower()
        for part in _WORD.findall(text)
        if len(part) >= WORD_LENGTH and part.lower() not in EMPTY_WORDS
    }


def agree(left: str, right: str) -> bool:
    """Whether two names say the same thing, on the weakest test worth having.

    Sharing one word of four letters is a deliberately low bar. Most of what a
    stricter test would raise turns out compatible -- the container a value came
    from is often the system a slot belongs to rather than its meaning -- and a
    test that raises everything gets ignored, which is worse than one that
    raises little.
    """
    return bool(words(left) & words(right))


def independent(left: str, right: str) -> bool:
    """Whether two routes' agreement is worth anything."""
    return frozenset({left, right}) in INDEPENDENT_PAIRS


@dataclass(frozen=True, slots=True)
class Judgement:
    """What the routes add up to: a verdict, a score, and where the name is from."""

    verdict: Verdict
    confidence: float
    #: The single route the name came from. Never blended -- a name transcribed
    #: from another project is a different kind of claim from one read off the
    #: game's own code, and averaging them loses exactly that.
    source: str
    name: str | None
    #: Set where two independent routes reached the row and read it differently.
    #: Reported, not resolved.
    contested: bool = False


def judge(routes: Sequence[Route]) -> Judgement:
    """Weigh one row's routes into a verdict and a score.

    Args:
        routes: Every route that reached this row, in any order. A route that
            ran and found nothing is not in here -- it belongs in ``tried``.

    Returns:
        The judgement. ``UNREACHABLE`` where no route offers a name and none is
        even weakly evidenced; ``PROPOSED`` otherwise. Never ``CONFIRMED``:
        promoting a row is a person's act and no function here does it.
    """
    strong = [route for route in routes if route.strength is Strength.STRONG]

    # Pairs are formed on *reaching* the row, not on naming it. A route that
    # reaches a slot independently and has no name to offer -- the game
    # stepping a counter up from its own contents -- still corroborates: it got
    # there another way and it contradicts nothing. Demoting to CONTESTED needs
    # both sides to have said something and the two to share no word.
    #
    # Every pair is looked at before deciding, so one that disagrees cannot
    # outrank one that agrees just by coming first.
    pairs = [
        (first, second)
        for index, first in enumerate(strong)
        for second in strong[index + 1 :]
        if independent(first.origin, second.origin)
    ]
    contested: tuple[Route, Route] | None = None
    for first, second in pairs:
        speaker = first if first.names_alone else second
        if not (first.name and second.name) or agree(first.name, second.name):
            return Judgement(Verdict.PROPOSED, AGREED, speaker.origin, speaker.name)
        contested = contested or (first, second)
    if contested is not None:
        first, second = contested
        speaker = first if first.names_alone else second
        return Judgement(
            Verdict.PROPOSED, CONTESTED, speaker.origin, speaker.name, contested=True
        )

    # A route that may not name on its own is worth nothing without a second
    # one beside it. `save.NodeX[9]` written out of `SceneEvents_n` is not a
    # slot called SceneEvents_n, and nothing below may treat it as one.
    speaking = [route for route in routes if route.names_alone]
    for wanted, confidence in ((Strength.STRONG, STRONG), (Strength.WEAK, WEAK)):
        for route in speaking:
            if route.strength is wanted and route.name:
                return Judgement(
                    Verdict.PROPOSED, confidence, route.origin, route.name
                )

    if speaking:
        # Evidence and no name in it: a route that says which system the thing
        # belongs to. A proposal nobody can accept, and somewhere to start.
        return Judgement(Verdict.PROPOSED, WEAK, speaking[0].origin, None)

    return Judgement(Verdict.UNREACHABLE, 0.0, "", None)


@dataclass(frozen=True, slots=True)
class Row:
    """One unnamed thing, its verdict, and everything that was tried on it.

    Args:
        subject: Which backlog this belongs to, e.g. ``"save slot"``. The word
            a person would use, because it is printed.
        key: What the thing is called in the game's own terms --
            ``save.Holes[1]``, ``HolesInfo[42]``, ``Sailing.BoatSpeed:t``.
            Unique within a subject, and stable across runs so a rejection
            written against it still matches next time.
        impact: **How many things this one name would name.** For a save slot,
            a section index or a rule input that is how many rules of the
            deciphered corpus read it; for an asset family it is how many
            pictures the binding would name; for a dispatch function, how many
            branches it holds. The unit differs because the artefacts differ and
            the question does not: this is the half of the review ordering that
            says how much a name would change, and the other half is how unsure
            it is.
    """

    subject: str
    key: str
    name: str | None
    verdict: Verdict
    confidence: float
    source: str
    routes: tuple[Route, ...] = ()
    #: Routes that were run against this row and found nothing. The record that
    #: makes ``unreachable`` a measurement rather than a shrug, and stops the
    #: next round running them again.
    tried: tuple[str, ...] = ()
    impact: int = 0
    contested: bool = False
    note: str = ""

    @property
    def evidence(self) -> str:
        """What the routes saw, joined for a reader, longest claim first."""
        return " · ".join(route.evidence for route in self.routes if route.evidence)

    @property
    def is_confirmed(self) -> bool:
        return self.verdict is Verdict.CONFIRMED

    @property
    def score(self) -> float:
        """Where this sits in the review queue: impact times uncertainty.

        ``impact + 1`` rather than ``impact``, and the plus one is doing real
        work. Measured on 1.20c: **98 of the 191 proposals the save atlas holds
        are read by the deciphered corpus zero times**, so multiplying by the
        bare count sends a third of the queue to the bottom at score nought and
        orders it by nothing at all. With the plus one a row nothing reads still
        ranks by how unsure it is, which is the only thing left to rank it by.

        A slot's impact is **corpus** reads and not bundle reads, deliberately.
        The bundle's most-read slots are `PlayerMoveMaps[0]` at 1,989 reads and
        `PixelHelperActor[0]` at 1,484 -- engine plumbing, drawn on screen and
        never printed on a page. What a name changes is what the pages say.
        """
        return (self.impact + 1) * (1.0 - self.confidence)


@dataclass
class Tally:
    """The verdict split for one subject, in numbers that add up."""

    subject: str
    confirmed: int = 0
    proposed: int = 0
    rejected: int = 0
    unreachable: int = 0
    #: Of the proposals, how many sit in each band. The denominator a reader
    #: needs before trusting a coverage figure.
    bands: dict[float, int] = field(default_factory=dict)

    @property
    def total(self) -> int:
        return self.confirmed + self.proposed + self.rejected + self.unreachable

    def add(self, row: Row) -> None:
        if row.verdict is Verdict.CONFIRMED:
            self.confirmed += 1
        elif row.verdict is Verdict.REJECTED:
            self.rejected += 1
        elif row.verdict is Verdict.UNREACHABLE:
            self.unreachable += 1
        else:
            self.proposed += 1
            self.bands[row.confidence] = self.bands.get(row.confidence, 0) + 1


def tally(subject: str, rows: Iterable[Row]) -> Tally:
    """Count one subject's rows by verdict."""
    counted = Tally(subject)
    for row in rows:
        counted.add(row)
    return counted
