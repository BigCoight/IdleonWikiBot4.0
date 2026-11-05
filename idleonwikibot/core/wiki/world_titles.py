"""What the wiki calls a world, and the title it files the world's pages under.

A world's name is ``layout/places.toml``'s and every label reads it. The wiki's own
pages and pictures for a world (its Tasks subpage, merit icon, area map and notes key)
keep an older title where ``wiki/world_titles.toml`` gives one.
"""

from __future__ import annotations

from idleonwikibot.repos._core.overrides import load
from idleonwikibot.repos._core.places import world_names


def world_name(number: int) -> str:
    """World ``number``'s name, counted from 1; ``World <number>`` past the worlds ``places.toml`` names."""
    names = world_names()
    return names[number - 1] if 1 <= number <= len(names) else f"World {number}"


def world_title(number: int) -> str:
    """The title the wiki files world ``number``'s pages and pictures under, counted from 1."""
    titled = {int(one["number"]): str(one["title"]) for one in load("world_titles").get("world", [])}
    return titled.get(number, world_name(number))


def world_section(name: str) -> str:
    """The heading the Worlds page gives the world named ``name``: ``World <number> - <name>``; the name alone
    for one ``places.toml`` does not name."""
    names = world_names()
    return f"World {names.index(name) + 1} - {name}" if name in names else name
