"""One entry of the game's save-key table (``_savekeys``), as the extractor writes it."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model
from idleonwikibot.models._core.plain_values import PlainValues


class SaveKey(Model):
    """Where one save key belongs: the attribute it fills, the path inside it, how it is written, and the
    suffix a per-character key carries (empty for an account key)."""

    key: str
    attribute: str
    path: str
    kind: str
    suffix: str


class SaveKeys(PlainValues):
    """The whole save-key table, in the order the game lists it."""

    values: list[SaveKey]
