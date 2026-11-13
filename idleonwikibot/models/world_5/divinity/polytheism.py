"""The Polytheism talent's bonus to Divinity points, as a calculator writes it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.common.level_curve import LevelCurve


class Polytheism(Model):
    """The talent (`talent`, its id, and `name`), its bonus by level (`bonus`, the first scaling the
    rule reads), and the factor the Divinity points rule multiplies by, over the bonus (`factor`,
    written with the bonus as ``bonus``)."""

    talent: int
    name: str
    bonus: LevelCurve
    factor: str
