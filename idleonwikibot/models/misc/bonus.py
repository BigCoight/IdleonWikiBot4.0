"""What improves one number, and everything in the game that improves it."""

from __future__ import annotations

from idleonwikibot.models.base import Model
from idleonwikibot.models.enums.bonus_route import BonusRoute


class BonusGrant(Model):
    """One row of one repository that grants this bonus.

    ``text`` is the game's own words with its substitution markers still in it.
    **It is never rewritten**: the bonus is a layer over the row and a reader
    has to be able to check the claim against the table it came from, which they
    cannot do against a paraphrase. Filling the markers in is the consumer's
    job, and needs the row's own columns and the player's level.

    ``repository`` is the system the row belongs to, and is what a reader sees
    as the row's category -- Cooking for a meal, Alchemy for a bubble. It is the
    repository's class name rather than a friendly label because that is the
    thing a reader can go and look in.
    """

    #: Which repository the row is in, and so which of the game's systems it is.
    repository: str
    #: The row's key within that repository.
    key: str
    #: What a player sees the row called.
    name: str
    #: The field path the text was read from, so the claim can be checked.
    path: str
    text: str
    route: BonusRoute
    #: How sure the pairing is, in `core.naming.verdicts`' own bands. 0.7 is one
    #: strong route; 0.2 is a match inside a field that holds more than bonuses.
    confidence: float = 0.0

    class Meta:
        leaf = True
        match_on = "key"
        #: Keyed by the row's key within its own repository, which is what makes
        #: a grant addressable, and named by what a player calls the row. A
        #: changelog headed `Grants [33]` put `Chippy` underneath it as a field;
        #: headed `Chippy` it says what the grant is before anything else.
        title = "name"
        #: How this project decided a row states this bonus: which field it
        #: was read out of, the game's own key for it, whether a machine key or
        #: a written phrase reached it, and how far that is trusted. Every one
        #: of them is a claim about our matching rather than about the game.
        hide = ("repository", "key", "path", "route", "confidence")
        #: **A name alone does not say which `Green Mushroom` this is** -- the
        #: monster, the card, or a companion named after one. Where the row
        #: lives is the answer, so it is written beside the name rather than as
        #: a line of its own: `Chippy (Companion)`, `Fire Hardhat (Upgrade)`.
        qualify = "repository"

    def render(self) -> str:
        return f"{self.name} ({self.repository}): {self.text}"


class Bonus(Model):
    """One thing a player wants more of, and every row that gives it.

    The grouping is a person's, written in
    ``overrides/names/bonus_topics.toml``. Nothing in the game says a meal's
    `+{% Mob Fighting Damage` and a star sign's `+30% Mob DMG` are the same
    bonus, and this model is where somebody has said so.

    ``keys`` is the game's own machine name for the effect, where it has one.
    Three repositories carry such a name and they do not share a vocabulary, so
    a key is evidence about its own rows and about nobody else's.
    """

    id: str
    name: str
    #: Which of the game's systems the bonus belongs to, for ordering a page.
    group: str
    keys: list[str] = []
    grants: list[BonusGrant] = []

    class Meta:
        match_on = "id"
        #: Keyed by the stable id a page is addressed under and named by what a
        #: player calls it: `total-damage` is the address, `Total Damage` is the
        #: bonus.
        title = "name"
        #: **The bonus is the section.** A row here is one bonus and everything
        #: that grants it, so a page listing `Total Damage` and `Base Damage`
        #: under one heading saying `Bonus` has grouped nothing. Grouping by
        #: `group` -- Combat, Alchemy -- was the other candidate and says less: a
        #: reader looking at a patch note wants the bonus that moved, not the
        #: system it belongs to.
        kind = "name"

    def render(self) -> str:
        return f"{self.name}: {len(self.grants)} grants"
