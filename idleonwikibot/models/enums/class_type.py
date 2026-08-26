"""Character classes an item can be restricted to."""

from __future__ import annotations

from enum import StrEnum


class ClassType(StrEnum):
    All = "All"
    Beginner = "Beginner"
    Warrior = "Warrior"
    Archer = "Archer"
    Mage = "Mage"
