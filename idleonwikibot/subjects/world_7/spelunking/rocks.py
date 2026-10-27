"""Spelunking's rocks and the tunnels that turn them up."""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.repos._core.overrides import placeholder_names
from idleonwikibot.repos.world_7.spelunking.spelunking_discovery_repo import (
    SpelunkingDiscoveryRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_tunnel_repo import (
    SpelunkingTunnelRepo,
)
from idleonwikibot.subjects._core.shared import name_key


def spelunking_rows(source: Source) -> list[dict[str, Any]]:
    """Every rock a tunnel turns up, in the order the tunnel turns them up.

    **A lore boss is a rock**, in the same section and the same eight columns as
    the pebbles around it. What marks one is its depth: a tunnel's boss is the
    rock whose minimum depth is the tunnel's boss depth, which picks out exactly
    one rock in each of the ten tunnels. It is published as a flag so a page can
    draw the bosses as their own table without knowing that rule.

    **A tunnel's own facts are not copied onto its rocks.** The name and the
    lore bonus belong to :func:`spelunking_tunnel_rows`, and a page that wants
    them beside a rock joins the two tables on the tunnel's number. Carrying a
    copy here would put one fact in two places and make a tunnel's bonus
    findable only through whichever rock happened to hold it.

    ``powRequirement`` is the game's own arithmetic, not a reading of the wiki's
    table: ``100 x the tunnel's factor x the rock's base``. Where the rock
    scales infinitely the game raises ``powMulti`` to the depth past the rock's
    first, and that part is left to whoever draws it -- it depends on how deep
    the player is, which is not a fact about the rock.
    """
    tunnels = {
        int(one.index): one for _key, one in source.repo(SpelunkingTunnelRepo).items()
    }
    factor: dict[int, float] = {}
    for _key, rock in source.repo(SpelunkingDiscoveryRepo).items():
        if rock.tunnel_pow_factor is not None:
            factor.setdefault(int(rock.tunnel), float(rock.tunnel_pow_factor))

    rows: list[dict[str, Any]] = []
    order: dict[int, int] = {}
    for _key, rock in source.repo(SpelunkingDiscoveryRepo).items():
        index = int(rock.tunnel)
        tunnel = tunnels.get(index)
        order[index] = order.get(index, 0) + 1
        boss = tunnel is not None and int(rock.minimum_depth) == int(
            tunnel.boss_depth
        )
        rows.append(
            {
                "name": str(rock.name),
                "nameKey": name_key(str(rock.name)),
                "tunnel": index,
                "order": order[index],
                "powRequirement": whole(
                    float(rock.pow_base) * 100 * factor.get(index, 1.0)
                ),
                "powMulti": whole(rock.pow_multi),
                "infinitePowScaling": int(float(rock.infinite_pow_scaling)),
                "health": whole(rock.health),
                "amberMultiplier": whole(rock.amber_multiplier),
                "minimumDepth": int(rock.minimum_depth),
                "isBoss": int(boss),
            }
        )
    rows.sort(key=lambda row: (row["tunnel"], row["order"]))
    return rows


def _named(name: str) -> bool:
    """Whether the game has given this a name or only a position.

    `placeholder_names()` knows `name` and does not know `Name11`, so the
    numbered shape is tested here as well. It is the second place to need it --
    the wiki sweep asks the same question -- which is a sign the shared list
    wants the shape rather than another entry.
    """
    plain = " ".join(name.replace("_", " ").lower().split())
    return bool(plain) and plain not in placeholder_names() and not re.fullmatch(
        r"name\s*\d+", plain
    )


def spelunking_tunnel_rows(source: Source) -> list[dict[str, Any]]:
    """Every tunnel the game has actually named.

    The section holds fifteen and ten have rocks. **The other five are not
    named**: the game writes ``Name11`` through ``Name15``, which is a position
    with nothing in it, and publishing one would put a placeholder on a page as
    though it were a place. They are dropped, and the ten that remain are
    exactly the ten with rocks.
    """
    counted: dict[int, int] = {}
    for _key, rock in source.repo(SpelunkingDiscoveryRepo).items():
        counted[int(rock.tunnel)] = counted.get(int(rock.tunnel), 0) + 1
    return [
        {
            "name": str(one.name),
            "nameKey": name_key(str(one.name)),
            "position": int(one.index),
            "bossDepth": int(one.boss_depth),
            "loreBonus": str(one.lore_bonus),
            "rocks": counted.get(int(one.index), 0),
        }
        for _key, one in source.repo(SpelunkingTunnelRepo).items()
        if _named(str(one.name))
    ]
