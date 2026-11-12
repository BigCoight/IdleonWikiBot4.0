"""Where the Jelly Operation's slots come from."""

from __future__ import annotations

from idleonwikibot.models._core.base import Model


class JellySlotsRecord(Model):
    """``SlotUnlocked`` and ``SlotPurchasesLeft`` of ``_customBlock_JellyOperation``.

    The operation's board is ``plot_width`` slots wide, numbered along the rows.

    - ``start_slots``: the slots open with nothing bought or earned.
    - ``tier_after`` and ``tier_slots``: each obstruction removed opens the
      slots listed at its place (``Research[7][9]`` is the count removed, and a
      tier opens once the count is past ``tier_after``).
    - ``plot_start_field``, ``plot_across_field``, ``plot_down_field``: which
      comma-separated value of a ``CustomLists.Research[50]`` row is the plot's
      first slot, its width and its height; a plot bought opens every slot of
      that block.
    - ``allowance_*``: each term of the purchases the player may make
      (``SlotPurchasesLeft`` is their sum less the plots bought): two upgrades
      by their ``JellyUPG`` row, an obstruction's bonus by its place, an item
      by its game name, the Spelunking value at ``spelunk_index`` halved and
      capped at ``spelunk_cap`` (the level divided by ``spelunk_per``), and, from the build that added it,
      ``shop_each`` for each of the Event Shop's ``shop_item`` owned.
    """

    plot_width: int
    start_slots: list[int]
    tier_after: list[int]
    tier_slots: list[list[int]]
    plot_start_field: int
    plot_across_field: int
    plot_down_field: int
    allowance_upgrades: list[int]
    allowance_obstruction: int
    allowance_item: str
    spelunk_index: int | None = None
    spelunk_cap: int | None = None
    spelunk_per: int | None = None
    shop_item: int | None = None
    shop_each: int | None = None
