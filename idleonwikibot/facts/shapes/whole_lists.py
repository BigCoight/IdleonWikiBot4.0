"""A hole reading an array literal of whole numbers, as the game writes them: numbers or digit strings."""

from __future__ import annotations

from dataclasses import dataclass

from idleonwikibot.core.extract.game_values import Json
from idleonwikibot.core.logic.canonical import Canon, text
from idleonwikibot.facts.shapes.holes import HoleRefused


@dataclass(frozen=True, slots=True)
class Wholes:
    """``["1", "2", "3"]`` or ``[1, 2, 3]``, read as ``[1, 2, 3]``; an empty list or any other entry refuses."""

    def read(self, node: Canon) -> list[Json]:
        if node.kind != "array" or not node.children:
            raise HoleRefused(f"`{text(node)[:60]}` is not a list")
        found: list[Json] = []
        for one in node.children:
            value = one.value
            if isinstance(value, str) and value.isdigit() or isinstance(value, int | float) and not isinstance(value, bool) and value == int(value):
                found.append(int(value))
            else:
                raise HoleRefused(f"`{text(one)[:60]}` is not a whole number")
        return found

    def describe(self) -> str:
        return "a list of whole numbers"
