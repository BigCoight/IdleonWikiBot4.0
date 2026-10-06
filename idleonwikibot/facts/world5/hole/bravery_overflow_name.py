"""What the Bravery monument names a foe past its list, from ``Bravery_EnemyName``.

The foes are named from ``HolesInfo[33]``; a fight past the end of that list
is named by a fixed text and a number counting from 1::

    n < HolesInfo[33].length ? HolesInfo[33][n] : ";]_BORED_GAMER_" + (n + 1 - length)

The record: ``{"prefix": ";]_BORED_GAMER_", "list": 33}``.
"""

from __future__ import annotations

import re

from pydantic import Field
from tree_sitter import Node

from idleonwikibot.core.extract.code_literals import text_of
from idleonwikibot.core.extract.facts import WHOLE_FILE, Fact, FactNotFound, Record
from idleonwikibot.models.base import Model

NAME = re.compile(
    r'"Bravery_EnemyName"==e\)return [^?]{0,300}<[^?]{0,120}\.HolesInfo\[(\d+)\]\.length\?'
    r'[^:]{0,300}:"([^"]{1,60})"\+Math\.round\('
)


def _read(code: str) -> Record:
    found = list(NAME.finditer(code))
    if len(found) != 1:
        raise FactNotFound(f"the Bravery foe past the list: {len(found)} matches of the known shape")
    return {"prefix": found[0].group(2), "list": int(found[0].group(1))}


def read_bravery_overflow_name(root: Node, source: bytes) -> Record:
    """``{"prefix", "list"}``: the name of a Bravery foe past ``HolesInfo[list]``, before its number.

    Raises:
        FactNotFound: If the naming rule is not in the shape above.
    """
    return _read(text_of(root, source))


class BraveryOverflowNameRecord(Model):
    """The ``bravery_overflow_name`` record."""

    prefix: str
    list_: int = Field(alias='list')


BRAVERY_OVERFLOW_NAME = Fact(
    name="bravery_overflow_name",
    at=WHOLE_FILE,
    about="what the Bravery monument names a foe past the end of its list",
    read=read_bravery_overflow_name,
    gives=BraveryOverflowNameRecord,
)
