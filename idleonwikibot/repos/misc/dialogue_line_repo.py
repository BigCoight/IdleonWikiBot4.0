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

#: The terms a spliced line may be built round, and what its text writes for
#: each: the character's name, as the game writes it into the line. A line
#: built round any other term is left out.
NAMED_TERMS = {"UserInfo[0]": "(Name)"}


class DialogueLineRepo(Repository[DialogueLine]):
    """Dialogue, keyed ``speaker:group:index``.

    Two sources. The Massive Troll's lists are `RANDOlist[73..75]`, read by
    name; an empty string is no line and is left out, and the lines around it
    keep their positions. Every other line is `_customblocks.dialogue`: the
    literal lines the game's code hands its dialogue box, grouped by the
    behaviour and event that says them. A line the code joins round the
    character's name is published with the name as ``(Name)``
    (`NAMED_TERMS`); every other line whose text the code computes is not
    published.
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
        for line in found.get("spliced", []) if found is not None else []:
            joined = _named(line["parts"])
            if joined is None:
                continue
            where = (line["speaker"], line["group"])
            index = positions.get(where, 0)
            positions[where] = index + 1
            self._line(line["speaker"], line["group"], index, joined)

    def _line(self, speaker: str, group: str, index: int, text: str) -> None:
        try:
            line = DialogueLine(speaker=speaker, group=group, index=index, text=text)
        except ValueError as error:
            self.version.problem(f"{speaker} {group} {index}: {error}")
            return
        self.add(f"{speaker}:{group}:{index}", line)


def _named(parts: list[object]) -> str | None:
    """A spliced line's text with each term written as `NAMED_TERMS` says, or None."""
    out = []
    for part in parts:
        if isinstance(part, str):
            out.append(part)
        elif isinstance(part, dict) and part.get("term") in NAMED_TERMS:
            out.append(NAMED_TERMS[str(part["term"])])
        else:
            return None
    return "".join(out)
