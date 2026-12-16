"""FriendBonusOffer."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class FriendBonusOffer(Model):
    """One bonus the friend screen has held, with the builds and days it was offered.

    ``published`` and ``first`` are the day and label of the first build that offered it, ``until`` and
    ``until_build`` of the first that no longer did (None while it is offered). ``server`` says the server's
    list chose it; ``server_read`` is the day the list was last read, ``in_server_list`` whether that read
    held it, and ``last_listed`` and ``unlisted_since`` the last read that held it and the first after it
    that did not, where the newest build reads the list. ``most`` is its worth at the curve's level cap and
    ``formula`` its worth by level (:meth:`FriendCurve.formula`), both on the newest curve.
    """

    index: int
    name: str
    text: str
    base: float
    most: float
    published: str | None
    first: str
    until: str | None
    until_build: str | None
    server: bool
    server_read: str | None
    in_server_list: bool | None
    last_listed: str | None
    unlisted_since: str | None
    formula: str

    class Meta:
        hide = ("index", "server_read")
