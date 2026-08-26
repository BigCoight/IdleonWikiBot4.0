"""Material bag categories."""

from __future__ import annotations

from enum import StrEnum


class BagType(StrEnum):
    Mining = "Mining"
    Chopping = "Chopping"
    Fishing = "Fishing"
    Bugs = "Bugs"
    Critters = "Critters"
    Souls = "Souls"
    Foods = "Foods"
    bCraft = "bCraft"
