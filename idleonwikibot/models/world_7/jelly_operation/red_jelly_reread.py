"""How the Red Jellyfish re-reads the Spelunking pages it keeps."""

from __future__ import annotations

import math

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, Numeric


class RedJellyReread(Model):
    """What using the Red Jellyfish does with each chapter's page total.

    Each chapter with pages kept is re-read ``min(ceil(multiplier / divisor +
    random(0, spread)), most)`` times, ``multiplier`` being the jellyfish's
    re-reading multiplier from the days it has kept. A re-read tries the
    chapter's bonuses from the last: the bonus at try ``n`` (from 0) is raised
    with chance ``min(cap, (n + offset) / over)`` provided the chapter's total
    reaches its page requirement (the first bonus asks for none), and the first
    raised bonus stops the re-read.

    The jellyfish keeps one day more each day it is out (``Menagerie[0][days]``, while the
    side jelly ``jelly`` is out); the multiplier is ``floor(max(1, days^power))``; using it
    needs a day kept and starts the days again at 0. A try compares the chapter's page total with
    the bonus's page requirement, the ``column`` of the chapter's row.
    """

    divisor: Numeric
    spread: Numeric
    most: Count
    cap: Numeric
    offset: Numeric
    over: Numeric
    column: Count
    power: Numeric
    jelly: Count
    days: Count

    def rereads(self, multiplier: float) -> tuple[int, int]:
        """The fewest and the most re-reads a chapter gets at ``multiplier``."""
        base = multiplier / float(self.divisor)
        return (min(math.ceil(base), int(self.most)), min(math.ceil(base + float(self.spread)), int(self.most)))

    def try_chance(self, attempt: int) -> float:
        """The chance the bonus tried ``attempt``th (from 0) is raised, before its page requirement."""
        return min(float(self.cap), (attempt + float(self.offset)) / float(self.over))
