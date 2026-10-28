"""The values the game's sections and code hold, typed: what a section gives and a fact stores.

A section is JSON the extract wrote; a fact's record is JSON the facts pass stores. Both are this
union all the way down, so a reader names the type it holds rather than leaving it open.
"""

from __future__ import annotations

#: A value as JSON holds it: a number, text, a flag, nothing, or a list or map of these.
type Json = int | float | str | bool | None | list[Json] | dict[str, Json]
