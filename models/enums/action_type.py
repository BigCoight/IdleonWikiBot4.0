"""Kinds of weekly boss action."""

from __future__ import annotations

from enum import StrEnum


class ActionType(StrEnum):
    Attack = "ATTACK"
    Buff = "BUFF"
    Misc = "MISC"
