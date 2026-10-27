"""Statue."""

from __future__ import annotations

from typing import Annotated, Any

from pydantic import BeforeValidator

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.columns import column
from idleonwikibot.models._core.types import Count, Numeric, TitleText, despace, titlecase

#: Characters the game puts in front of a statue's effect as display markers.
#: ``%`` says the bonus is a percentage and ``@`` marks where the value goes.
EFFECT_MARKERS = frozenset("%@")


def _marked_title(value: Any) -> Any:
    """Title-case a statue's effect without letting its markers absorb it.

    ``capwords`` capitalises the first *character* of each word, so
    ``@base_damage`` came out as ``@base Damage`` -- the ``@`` took the
    capitalisation and the word it is stuck to stays lowercase, on all 32
    statues.

    Fixing :func:`titlecase` itself was rejected: capitalising the first letter
    instead would turn ``4th Anniversary`` into ``4Th Anniversary`` in 324 other
    exported strings. The markers are a statue quirk, so they are handled here.
    """
    if not isinstance(value, str):
        return value
    text = despace(value)
    length = 0
    while length < len(text) and text[length] in EFFECT_MARKERS:
        length += 1
    return text[:length] + titlecase(text[length:])


#: A statue effect: its display markers, then title-cased words.
MarkedEffect = Annotated[str, BeforeValidator(_marked_title)]


class StatueData(Model):
    """One row of the game's StatueInfo data."""

    name: TitleText = column(0)
    effect: MarkedEffect = column(1)
    dk: Count = column(2)
    bonus: Numeric = column(3)
    #: Which marble a Statue Flair on it costs: the flair is bought with
    #: ``RGshard<n>``, ``n`` this column (``RoyalG("SF_weOwn")`` and the flair's
    #: purchase both read it). Builds before 1.20 have no such column.
    flair_marble: Count | None = column(4, late=True, default=None)

    class Meta:
        # Not declared: the width is the four columns every build has, which
        # `expected_width` reads off the columns that are not `late`.
        # Keyed by the statue's number, and the game gives it a name.
        title = "name"
