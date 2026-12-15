"""FriendBonusesRecord: the ``friend_bonuses`` fact's record."""

from __future__ import annotations

from pydantic import Field

from idleonwikibot.models._core.base import Model


class FriendBonus(Model):
    """One bonus: its place, the screen's text (``{`` the value) and its base."""

    index: int
    text: str
    base: float

    class Meta:
        hide = ("index",)

    @property
    def name(self) -> str:
        """The text without its value: ``Total Damage``."""
        return self.text.replace("{%", "").strip()


class FriendCurve(Model):
    """``min(cap, floor + scale * Lc / (Lc + half))``, ``Lc = min(level_cap, max(0, L))``."""

    cap: float
    floor: float
    scale: float
    #: Keyed as the record writes it, where a page carries the curve whole.
    level_cap: float = Field(alias="level_cap")
    half: float

    class Meta:
        whole = True

    def worth(self, base: float, level: float) -> float:
        """A bonus of ``base`` sent at ``level``, before the companions' shares."""
        held = min(self.level_cap, max(0.0, level))
        return base * min(self.cap, self.floor + self.scale * held / (held + self.half))

    def formula(self, base: float) -> str:
        """:meth:`worth` in the calculator gadget's language, ``L`` the level."""
        held = f"min({self.level_cap:g}, max(0, L))"
        return f"{base:g} * min({self.cap:g}, {self.floor:g} + {self.scale:g} * {held} / ({held} + {self.half:g}))"


class FriendShare(Model):
    """``percent``% more of every bonus with companion ``companion`` (its upgraded form where ``plus``)."""

    companion: int
    percent: float
    plus: bool


class FriendBonusesRecord(Model):
    """The ``friend_bonuses`` record."""

    bonuses: list[FriendBonus]
    curve: FriendCurve
    #: The bonuses offered, where the code lists them; None where the server does.
    offered: list[int] | None
    #: The server variable that lists them, where it does.
    offered_by: str | None
    shares: list[FriendShare]
