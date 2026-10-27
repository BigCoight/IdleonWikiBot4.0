"""One of the game's growth curves, and the two arguments it takes."""

from __future__ import annotations

from collections.abc import Sequence

from idleonwikibot.models._core import formula
from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import MaybeNumeric


class Scaling(Model):
    """A curve the game grows a bonus along, and the two arguments it takes.

    The game holds each as a function name and two coefficients. The functions
    are its own -- ``add``, ``decay``, ``intervalAdd``, ``bigBase`` -- and
    :mod:`models.formula` evaluates every one of them and can put one into
    English. A talent's description refers to its two as *(Table 1)* and
    *(Table 2)*.

    **The coefficients have no name and are not meant to.** They are the two
    arguments of the function beside them, and what they mean depends on which
    function that is: `x2` is a rate under ``add`` and an interval under
    ``intervalAdd``. Naming them apart from their function would invent a
    meaning the game does not give them.

    **The wiki says the same.** ``{{Bubble}}`` takes ``|x1=1 |x2=0
    |func=addDECAY`` and ``{{stampdata}}`` takes ``|ftype= |x1= |x2=``: both
    keep the three together and none of them names the two. Where the wiki
    *does* name a pair -- ``{{InfoCard}}`` publishes a card's as ``bonus=`` and
    ``reqtier=`` -- the model names them too, and the card's are fields rather
    than a curve.
    """

    class Meta:
        whole = True

    #: The game's own function name.
    func: str = ""
    x1: MaybeNumeric = None
    x2: MaybeNumeric = None

    def at(self, level: float) -> float:
        """The value this curve gives at one level.

        Raises:
            UnknownFormula: If the game has a branch for the function and this
                module does not. A zero would be a plausible wrong number.
        """
        return formula.evaluate(self.func, float(self.x1 or 0), float(self.x2 or 0), level)

    @property
    def description(self) -> str:
        """The curve in English: *approaches 60, half of it at level 100*.

        Raises:
            UnknownFormula: As :meth:`at` does, and for the same reason.
        """
        return formula.describe(self.func, float(self.x1 or 0), float(self.x2 or 0))

    def sample(self, levels: Sequence[int] = formula.DEFAULT_SAMPLE_LEVELS) -> dict[str, float]:
        """Values at a few levels, for export.

        Off by default: for talents this would multiply the JSON size, and
        nothing consumes it yet.
        """
        return {str(level): self.at(level) for level in levels}

    def filled(self, effect: str, level: float) -> str:
        """An effect string with this curve's value at ``level`` put into it.

        The game marks the slot with ``{``, as in ``"+{% Total Accuracy"``.

        Named apart from :meth:`render` because they answer different questions:
        `render` is what every model owes a diff -- this curve, said in one line
        -- and this is one *bonus* said at one level.
        """
        value = self.at(level)
        text = formula.number(value) if value == int(value) else f"{value:.4g}"
        return effect.replace("{", text, 1)

    def render(self) -> str:
        return f"{self.func}({self.x1}, {self.x2})"
