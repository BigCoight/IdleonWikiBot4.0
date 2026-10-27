"""What the game declares each of its own attributes starts as."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count


class GameAttributeEntry(Model):
    """One key and value of an attribute the game starts as a map."""

    key: str
    value: str

    class Meta:
        match_on = "key"
        hide = ("key",)

    def render(self) -> str:
        return f"{self.key} = {self.value}"


class GameAttribute(Model):
    """One of the game's own attributes, and what it holds before anything runs.

    These are the universe the save containers are drawn from: every container
    the bundle indexes is declared here, which is that universe stated outside
    the JavaScript.

    **A starting length is not an extent, and the two look identical.** The game
    grows these while it runs -- ``MonsterRespawnTime`` starts twelve long and
    the bundle indexes slot 468 of it -- so anything reading
    :attr:`starting_length` as how long a container is would cut the rest off.
    """

    key: str
    #: ``number``, ``text``, ``list`` or ``map``.
    kind: str
    starts_number: float | None = None
    starts_text: str = ""
    #: How many entries the list starts with. ``None`` where it is not a list.
    starting_length: Count | None = None
    #: A plain list's starting contents, where it has any. 181 of the 192 lists
    #: start empty or as a row of zeros and carry nothing here.
    values: list[str] = []
    #: A map's starting pairs, where the attribute is one.
    entries: list[GameAttributeEntry] = []

    class Meta:
        match_on = "key"
        #: Whether the engine stores this attribute as a number, a string or a
        #: list. A fact about the container rather than about what is in it.
        hide = ("kind", "key")

    def render(self) -> str:
        if self.kind == "number":
            return f"{self.key} = {self.starts_number}"
        if self.kind == "text":
            return f"{self.key} = {self.starts_text!r}"
        return f"{self.key}: {self.kind} of {self.starting_length}"
