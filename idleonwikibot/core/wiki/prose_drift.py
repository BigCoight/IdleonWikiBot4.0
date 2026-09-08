"""How far the prose this project holds has drifted from the wiki's prose now.

This project's copy was scraped once, years ago, into a cache. The wiki has kept
moving, so **where the two differ the wiki's is right** -- the copy is older by
construction and there is no case where a copy of a page beats the page. That does not make the
difference uninteresting: a paragraph that changed is somebody's edit, and every
one is reported rather than quietly taken.

**The kinds are not equally worth a reader's time**, which is why they are told
apart rather than counted as one number. A hundred paragraphs that differ only
because the wiki renamed a template is one edit to the wiki and no news; one
paragraph somebody rewrote is news. Two are worth stopping on either way:
prose the wiki has and this project does not, and prose this project has and
the wiki no longer does -- taking the second means deleting somebody's
sentence.

**Blank is not one answer.** An empty note says somebody looked and had nothing
to say; a single space says nobody has written one. Two blanks that disagree
about which are reported as a difference of their own rather than folded into
"the same", because folding them claims every unwritten note had been checked.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass, field
from enum import StrEnum

from idleonwikibot.core.wiki import parse
from idleonwikibot.core.wiki.prose import UNWRITTEN
from idleonwikibot.core.wiki.scrape import Outcome, Read

#: Where a page's own paragraph is reported from, as opposed to a quest's.
INFOBOX = "notes"


class Change(StrEnum):
    """How one value on the wiki differs from the one this project holds."""

    SAME = "same"
    #: Neither side has any text, and they disagree about which blank it is.
    PRESENCE = "presence"
    #: The same words, laid out differently.
    WHITESPACE = "whitespace"
    #: The same words, inside a template the wiki has since renamed.
    TEMPLATE = "template"
    #: Somebody rewrote it.
    REWRITTEN = "rewritten"
    #: The wiki has prose here and this project has none.
    ADDED = "added"
    #: This project has prose here and the wiki no longer does.
    REMOVED = "removed"
    #: The page has no row for this quest at all, so it says nothing about it.
    NO_ROW = "no row"


@dataclass(frozen=True, slots=True)
class Difference:
    """One value the wiki and this project disagree about."""

    #: The page it is on.
    page: str
    #: ``notes`` for the page's own paragraph, or the quest's title.
    where: str
    change: Change
    #: What the wiki says. The one that is kept.
    wiki: str
    #: What this project holds.
    ours: str

    @property
    def size(self) -> int:
        """How many characters separate the two, for ranking the report."""
        return abs(len(self.wiki) - len(self.ours)) or max(
            len(self.wiki), len(self.ours)
        )


@dataclass
class Report:
    """Every page read, and every difference found across them."""

    reads: list[Read] = field(default_factory=list)
    differences: list[Difference] = field(default_factory=list)

    def outcomes(self) -> Counter[Outcome]:
        return Counter(one.outcome for one in self.reads)

    def by_change(self) -> Counter[Change]:
        """How many differences of each kind, the agreements left out."""
        return Counter(
            one.change for one in self.differences if one.change is not Change.SAME
        )

    def pages_differing(self) -> int:
        """How many pages carry at least one difference."""
        return len(
            {one.page for one in self.differences if one.change is not Change.SAME}
        )

    def largest(self, change: Change) -> Difference | None:
        """The biggest difference of one kind, for showing a sample."""
        found = [one for one in self.differences if one.change is change]
        return max(found, key=lambda one: one.size) if found else None


def classify(wiki: str, ours: str) -> Change:
    """How one value on the wiki differs from the one this project holds.

    Args:
        wiki: What the page says now.
        ours: What this project holds, as the page would render it -- so a
            quest nobody has written a note for arrives here as a single space
            and not as nothing.

    Returns:
        The most specific kind that fits. The order matters: a value that
        differs both in its template's name and in its line breaks is reported
        as the template rename, because that is the edit somebody made.
    """
    if wiki == ours:
        return Change.SAME
    if not wiki.strip() and not ours.strip():
        return Change.PRESENCE
    if not ours.strip():
        return Change.ADDED
    if not wiki.strip():
        return Change.REMOVED
    if _flat(wiki) == _flat(ours):
        return Change.WHITESPACE
    if _flat(parse.without_template_names(wiki)) == _flat(
        parse.without_template_names(ours)
    ):
        return Change.TEMPLATE
    return Change.REWRITTEN


def _flat(text: str) -> str:
    """The text with every run of whitespace collapsed to one space."""
    return " ".join(text.split())


def differences_for(read: Read, ours_notes: str, ours_quests: dict[str, str]) -> list[
    Difference
]:
    """Every difference on one page, agreements included.

    Args:
        read: What came back for the page. A page that was not read produces
            nothing: there is no difference between this project's prose and a
            page that does not exist yet.
        ours_notes: The paragraph this project holds for it.
        ours_quests: The note this project holds for each quest the game gives
            this page, by quest name, already rendered -- so a quest nobody has
            written about arrives as :data:`~idleonwikibot.core.wiki.prose.UNWRITTEN`.

    Returns:
        One entry per value compared, in page order, the agreements included so
        a caller can count both sides of the ratio.
    """
    if read.outcome is not Outcome.READ or read.prose is None:
        return []
    page = read.target.title
    wiki_notes = read.prose.notes or ""
    found = [
        Difference(page, INFOBOX, classify(wiki_notes, ours_notes), wiki_notes, ours_notes)
    ]
    for quest, mine in ours_quests.items():
        if quest not in read.prose.quests:
            found.append(Difference(page, quest, Change.NO_ROW, "", mine))
            continue
        theirs = read.prose.quests[quest]
        written = UNWRITTEN if theirs is None else theirs
        found.append(Difference(page, quest, classify(written, mine), written, mine))
    return found
