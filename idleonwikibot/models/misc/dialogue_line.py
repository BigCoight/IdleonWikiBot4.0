"""One line the game's dialogue box shows."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.types import Count, DisplayText


class DialogueLine(Model):
    """One line a character says, and where the game says it.

    ``speaker`` is the name the game passes to its dialogue box. ``group`` is
    where the line comes from: the ``RANDOlist`` entry holding it, or the
    behaviour and event whose code says it (``SceneEvents_136._customEvent_AttackBoss``,
    ``SceneEvents_136._DeadDialogue``). Characters such as `^`, `\\` and `|` are
    glyphs the game's font draws; they are kept, because which picture each one
    is has not been established.
    """

    speaker: str
    group: str
    #: Position within the group; an empty entry of a list keeps its position.
    index: Count
    text: DisplayText

    class Meta:
        match_on = "index"
        hide = ("index",)

    def render(self) -> str:
        return str(self.text)
