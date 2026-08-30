"""Obol rarities."""

from __future__ import annotations

from idleonwikibot.repos.namedlist.base import NamedListRepo


class ObolRarityRepo(NamedListRepo):
    sections = ("ObolRarities",)
    category = "Item"
