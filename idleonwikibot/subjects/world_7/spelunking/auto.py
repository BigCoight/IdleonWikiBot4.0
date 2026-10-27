"""Spelunking's Auto button: its speeds by tier and when it uses each elixir.

`SpelunkingAutoModeRepo` holds the game's rule. **Every time here is worked by
that model** (`SpelunkingAutoMode.updates`, `.seconds`,
`SpelunkingAutoElixir.depths_to_decay`), so the page and the
tests share one arithmetic: tier ``t`` acts every ``updates(t)`` engine
updates, sooner after an elixir and later after the hole is uncovered.

Every elixir the game lists has a row: one no Auto rule tests is ``never``,
which is a fact about the game rather than a gap in the data.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.curves import whole
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.world_7.spelunking.auto_mode import (
    AutoElixirWhen,
    SpelunkingAutoElixir,
    SpelunkingAutoMode,
)
from idleonwikibot.repos.world_7.spelunking.elixirs.spelunking_elixir_repo import (
    SpelunkingElixirRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_auto_mode_repo import (
    SpelunkingAutoModeRepo,
)
from idleonwikibot.repos.world_7.spelunking.spelunking_rules import SpelunkingRules


def spelunking_auto_rows(source: Source) -> dict[str, Any] | None:
    """The Auto button's rule for the page, or None where the build has none."""
    rule = source.repo(SpelunkingRules).only(SpelunkingAutoModeRepo)
    if rule is None:
        return None
    rules = {one.elixir: one for one in rule.elixirs}
    return {
        "shopUpgrade": rule.shop_upgrade,
        "gemPurchase": rule.gem_purchase.title(),
        "tutorialSteps": int(rule.tutorial_steps),
        "updateMs": int(rule.update_ms),
        "spotTries": int(rule.spot_tries),
        "tiers": [_tier(rule, tier) for tier in range(rule.max_tier + 1)],
        "elixirs": [
            _elixir(int(one.position), rules.get(int(one.position)))
            for _key, one in source.repo(SpelunkingElixirRepo).items()
        ],
    }


def _tier(rule: SpelunkingAutoMode, tier: int) -> dict[str, Any]:
    """One speed: the clicks and purchases it needs and how long it waits."""
    return {
        "tier": tier + 1,
        "purchases": tier,
        "updates": rule.updates(tier),
        "seconds": rule.seconds(tier),
        "perSecond": round(1 / rule.seconds(tier), 2),
        "relative": whole(rule.updates(0) / rule.updates(tier)),
        "afterElixir": rule.seconds(tier, rule.after_elixir),
        "afterHole": rule.seconds(tier, rule.after_hole),
    }


def _elixir(position: int, rule: SpelunkingAutoElixir | None) -> dict[str, Any]:
    """One elixir's rule as the page words it; ``never`` where Auto has none."""
    if rule is None:
        return {"position": position, "when": "never"}
    row: dict[str, Any] = {"position": position, "when": str(rule.when)}
    if rule.source is not None:
        row["source"] = str(rule.source)
    if rule.not_while is not None:
        row["notWhile"] = int(rule.not_while)
    if rule.fraction is not None:
        row["percent"] = whole(round(float(rule.fraction) * 100, 6))
    if rule.chance is not None:
        row["chance"] = whole(rule.chance)
        row["cells"] = int(rule.cells) if rule.cells is not None else None
    if rule.when is AutoElixirWhen.DECAYED and rule.decay_base is not None and rule.decay_percent is not None:
        row["decayBase"] = whole(rule.decay_base)
        row["decayPercent"] = whole(rule.decay_percent)
        row["decayDepths"] = rule.depths_to_decay()
    return row
