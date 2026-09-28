"""What the game's characters say, where no table holds it."""

from __future__ import annotations

from idleonwikibot.models.misc.dialogue_line import DialogueLine
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import code_fact
from idleonwikibot.repos.misc.rando_list_repo import RandoListRepo

#: The Massive Troll's three line lists, by their names in
#: `overrides/tables/randolist.toml`, in the order the fight uses them.
TROLL_LINES = ("troll_boss_openers", "troll_minigames", "troll_dying")
#: The speaker the game passes to its dialogue box for those lines.
TROLL = "Massive_Troll"

#: The record the facts pass writes the code's own lines under.
FACT = "dialogue"


class DialogueLineRepo(Repository[DialogueLine]):
    """Dialogue, keyed ``speaker:group:index``.

    Two sources. The Massive Troll's lists are `RANDOlist[73..75]`, read by
    name; an empty string is no line and is left out, and the lines around it
    keep their positions. Every other line is `_customblocks.dialogue`: the
    literal lines the game's code hands its dialogue box, grouped by the
    behaviour and event that says them. The lines whose text the code computes
    are not in either.
    """

    sections = ()
    category = "Misc"

    randolist: RandoListRepo

    def build(self) -> None:
        for group in TROLL_LINES:
            try:
                lines = self.randolist.elements(group)
            except KeyError:
                self.version.problem(
                    f"RANDOlist has no entry named {group!r}, so the Massive "
                    f"Troll's {group} cannot be read"
                )
                continue
            for index, text in enumerate(lines):
                if text:
                    self._line(TROLL, group, index, text)
        found = code_fact(self, FACT)
        positions: dict[tuple[str, str], int] = {}
        for line in found["lines"] if found is not None else []:
            where = (line["speaker"], line["group"])
            index = positions.get(where, 0)
            positions[where] = index + 1
            self._line(line["speaker"], line["group"], index, line["text"])

    def _line(self, speaker: str, group: str, index: int, text: str) -> None:
        try:
            line = DialogueLine(speaker=speaker, group=group, index=index, text=text)
        except ValueError as error:
            self.version.problem(f"{speaker} {group} {index}: {error}")
            return
        self.add(f"{speaker}:{group}:{index}", line)
