"""The bundle's own code in a short written form, and back.

A case names a piece of the game's code by hand, and the compiler's one-letter
names make that unreadable: ``c.asNumber(a.engine.getGameAttribute("Rift")[0])``.
The short form leaves out what every line repeats and :func:`Written.expand` puts
it back with this build's letters:

- ``$Rift`` is the attribute ``Rift``;
- ``_Holes("B_UPG",49,10)`` calls the named function ``Holes``;
- ``n(...)`` is the game's cast to a number.

Everything else is the bundle's text as it is.
"""

from __future__ import annotations

import json
import re
from collections import Counter
from dataclasses import dataclass, field

from idleonwikibot.core.extract.compared import BLOCK
from idleonwikibot.overrides.constants import bot_parameter

#: What the bundle writes between the engine's letter and an attribute's name.
ATTRIBUTE = ".engine.getGameAttribute("

#: How much of a piece of code an error quotes.
QUOTED = bot_parameter(120, why="enough of a piece to find it by")

_ENGINE = re.compile(r"(?<![\w$.])([\w$]{1,2})\.engine\.getGameAttribute\(")
_CAST = re.compile(r"(?<![\w$.])([\w$]{1,2})\.asNumber\(")
_OWNER = re.compile(r"(?<![\w$.])([\w$]{1,2})\._customBlock_(\w+)=function")
_SHORT = re.compile(r"\$(?P<attribute>[A-Za-z]\w*)|(?<![\w$.])_(?P<function>[A-Za-z0-9]\w*)\(|(?<![\w$.])(?P<cast>n)\(")


@dataclass(frozen=True, slots=True)
class Fix:
    """One piece of code and what is proposed in its place, both in the short form."""

    old: str
    new: str


@dataclass(slots=True)
class Written:
    """One build's letters."""

    source: str
    engine: str = field(init=False)
    cast: str = field(init=False)
    owners: dict[str, str] = field(init=False)

    def __post_init__(self) -> None:
        self.engine = _commonest(_ENGINE, self.source)
        self.cast = _commonest(_CAST, self.source)
        self.owners = {one.group(2): one.group(1) for one in _OWNER.finditer(self.source)}

    def expand(self, short: str) -> str:
        """The bundle's text for a piece in the short form.

        Raises:
            ValueError: If it calls a function this build does not have.
        """

        def full(found: re.Match[str]) -> str:
            if found["attribute"]:
                return f"{self.engine}{ATTRIBUTE}{json.dumps(found['attribute'])})"
            if found["cast"]:
                return f"{self.cast}.asNumber("
            owner = self.owners.get(found["function"])
            if owner is None:
                raise ValueError(f"no function {found['function']} in this build: {short[:QUOTED]}")
            return f"{owner}.{BLOCK}{found['function']}("

        return _SHORT.sub(full, short)

    def place(self, short: str) -> str:
        """The bundle's text for a piece that must stand in the bundle.

        Raises:
            ValueError: If the bundle does not hold it.
        """
        found = self.expand(short)
        if found not in self.source:
            raise ValueError(f"not in this build's code: {short[:QUOTED]}")
        return found

    def fixed(self, fixes: list[Fix]) -> str:
        """The bundle with every fix made wherever its code stands.

        Raises:
            ValueError: If the bundle does not hold a fix's code, or an earlier fix has changed it.
        """
        source = self.source
        for one in fixes:
            old = self.place(one.old)
            if old not in source:
                raise ValueError(f"an earlier fix changed this code: {one.old[:QUOTED]}")
            source = source.replace(old, self.expand(one.new))
        return source


def _commonest(name: re.Pattern[str], source: str) -> str:
    letters = Counter(one.group(1) for one in name.finditer(source))
    if not letters:
        raise ValueError(f"the bundle holds nothing like {name.pattern}")
    return letters.most_common(1)[0][0]
