"""PetMartOffer, PetMartPoolEntry, PetMartStat, PetMartDiscount, PetMartScreen, PetMartRecord."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class PetMartOffer(Model):
    """One companion a counter (``mart``: ``Pet Mart`` or ``Pet Mart+``) offered on one recorded shop day: its
    slot that day from 1, its name, its price and full price in pet crystals, the full price again as ``was``
    where the price is below it, the percent off the screen badges (None where it shows no badge), the day's
    US Pacific date, and whether the day is the newest recorded."""

    mart: str
    day: Count
    slot: int
    name: str
    price: Count
    base: Count
    was: Count | None
    discount: int | None
    date: str | None
    latest: bool

    class Meta:
        hide = ("slot",)


class PetMartPoolEntry(Model):
    """One companion a counter has offered: its newest full price, the day it was first offered (US Pacific)
    and the first recorded day of either counter (``since``)."""

    mart: str
    name: str
    base: Count
    first: str | None
    since: str | None


class PetMartStat(Model):
    """How often a counter offered one companion over the ``days`` recorded: the days it was seen and their
    share, how many of them it was badged and the deepest badge, the last day it was seen (US Pacific), and
    the mean (unrounded) and longest gap between two appearances with every day between them recorded."""

    mart: str
    name: str
    base: Count
    seen: int
    share: float
    discounted: int
    deepest: int | None
    last: str | None
    mean_gap: float | None
    longest_gap: int | None
    days: int


class PetMartDiscount(Model):
    """How many of a counter's offers wore one of the screen's badges, and their share of its offers (None
    where none did)."""

    mart: str
    discount: int
    times: int
    share: float | None


class PetMartScreen(Model):
    """The newest recorded shop day and its US Pacific date, the percents off the screen badges, its slots,
    and the companions a player owns before Pet Mart+ opens."""

    day: Count | None
    date: str | None
    badges: list[int]
    slots: int | None
    least_companions: int | None


class PetMartRecord(Model):
    """How many shop days were recorded, and the first's and the last's US Pacific date."""

    days: int
    first_date: str | None
    last_date: str | None
