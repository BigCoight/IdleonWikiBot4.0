"""How the task board's pages word a world's merits, a purchase's requirement and the pictures they draw."""

from __future__ import annotations

from collections.abc import Callable, Mapping

from idleonwikibot.core.wiki.asset_files import asset_file
from idleonwikibot.core.wiki.world_titles import world_title


def merit_icon(world: int) -> str:
    """World ``world``'s (from 0) merit icon, inline and unlinked, with a space after it."""
    return f"[[File:{world_title(world + 1)} Merit.png|20px|link=]] "


def merit_line(world: int) -> str:
    """World ``world``'s merit icon on a line of its own: what a tier's merits are drawn after."""
    return "<br>" + merit_icon(world)


def requirement_line(task: str | None) -> str | None:
    """The small line a merit shop purchase needing ``task`` opens, linking the task; its tier follows."""
    return None if task is None else f"<br><small>''Requires [[#{task}|{task}]] tier "


def label(number: int) -> str:
    """A number as a page labels it: ``3``."""
    return str(number)


def png(name: str | None) -> str | None:
    """The wiki file of a picture named ``name``: ``<name>.png``; none for none."""
    return None if name is None else f"{name}.png"


def item_file(item_name: Callable[[str], str], item: str | None) -> str | None:
    """The wiki file of the picture of ``item`` (an id), by the name the wiki gives it; none for no item."""
    return None if item is None else png(item_name(item))


def shop_picture(reward_name: str | None, reward: str | None, wiki_art: Mapping[str, str]) -> str | None:
    """The picture (without ``.png``) a merit shop purchase draws: its reward item's own by name, else the wiki
    file holding the game's picture of ``reward``, else the wiki's own art for it (``wiki_art``)."""
    if reward_name or reward is None:
        return reward_name
    found = asset_file(f"assets/data/{reward}.png")
    return found.removesuffix(".png") if found else wiki_art.get(reward)
