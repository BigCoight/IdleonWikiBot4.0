"""Stand-ins for the engine methods the data sections call.

Most sections are self-contained expressions, but the largest ones build their data
by calling an engine method repeatedly::

    G.make = function () {
        G.monsterDefs = new l();
        G.addNewMonster("ForgeA", { Name: "Fire_Forge", MonsterHPTotal: 420, ... });
    };

and the dialogue modules build theirs through a fluent chain::

    yb.addDialogueFor("TP_Pete", a)
        .addLine_None({ DialogueText: "Hey_you!...", NextIndex: 1 })
        .addLine_LevelReq({ ... });

Reading both with regular expressions over the function's source text is the
alternative and is not taken. Here the
calls dispatch to collectors, so values arrive already typed and a change to a
call's shape is a loud failure rather than silently missing items.
"""

from __future__ import annotations

from functools import partial

from idleonwikibot.core.extract.evaluate_values import Collector
from idleonwikibot.core.extract.evaluated import Chained, Evaluated
from idleonwikibot.core.extract.values import to_json

# Engine methods that register one named definition each. Counts are from 2.35.
REGISTERING_METHODS = (
    "addNewMonster",  # 334, scripts.MonsterDefinitions
    "addNewEquip",  # 1006 across the five ItemDefinitions modules
    "addNewConsumable",  # 199
    "addNewQuest",  # 853
    "addNewItem",  # 34
    "addAtkMoveDef",  # attack moves, in scripts.CustomMaps
)

# Opens a fluent chain of dialogue lines.
DIALOGUE_OPENER = "addDialogueFor"

# Ends a chain, or hands the collected definitions back to the engine, without
# contributing any data of its own. Called both on a chain and on the module
# object itself, as `yb.finishDialogue(a, yb.dialogueDefs)`.
CHAIN_TERMINATORS = frozenset({"finishDialogue"})


class Chain(Chained):
    """One fluent chain, e.g. every dialogue line belonging to one NPC.

    Any method called on this object is recorded and returns the chain itself, so
    new ``addLine_*`` variants in a future patch are picked up without a code change
    -- the line's kind is kept alongside its payload.
    """

    def __init__(self, key: str, opener_args: list[Evaluated]) -> None:
        self.key = key
        self.opener_args = [to_json(argument) for argument in opener_args]
        self.links: list[dict[str, Evaluated]] = []

    def js_call(self, method: str, args: list[Evaluated]) -> Chain:
        if method not in CHAIN_TERMINATORS:
            self.links.append(
                {"kind": method, "args": [to_json(argument) for argument in args]}
            )
        return self

    def as_json(self) -> list[dict[str, Evaluated]]:
        return self.links


#: Key added to each collected entry naming what registered it.
REGISTERED_BY = "registeredBy"


def registration_kind(method: str) -> str:
    """``addNewConsumable`` -> ``Consumable``.

    The method that registers a definition is the only thing distinguishing some
    item kinds: quests and consumables produce structurally identical blocks
    (``common`` + ``consumable``), so without this the two cannot be told apart.
    Relying on the method name for exactly this picks a different model
    from it.
    """
    for prefix in ("addNew", "add"):
        if method.startswith(prefix) and len(method) > len(prefix):
            return method[len(prefix) :]
    return method


class Registry:
    """Collects the definitions a section registers as it is evaluated."""

    def __init__(self) -> None:
        self.entries: dict[str, Evaluated] = {}
        self.chains: dict[str, Chain] = {}

    def add(self, method: str, key: Evaluated = None, value: Evaluated = None, *rest: Evaluated) -> None:
        """Record an ``addX(name, definition)`` call, tagged with what added it.

        Raises:
            ValueError: If the entry already carries the tag field. Overwriting it
                would silently replace the game's own data with this project's
                bookkeeping.
        """
        entry = to_json(value)
        if isinstance(entry, dict):
            if REGISTERED_BY in entry:
                raise ValueError(
                    f"Entry {key!r} already has a {REGISTERED_BY!r} field; the "
                    f"extractor cannot tag it without overwriting game data."
                )
            entry[REGISTERED_BY] = registration_kind(method)
        self.entries[str(key)] = entry

    def open_chain(self, key: Evaluated = None, *rest: Evaluated) -> Chain:
        """Record a ``addDialogueFor(name, ...)`` call and return its chain."""
        chain = Chain(str(key), list(rest))
        self.chains[str(key)] = chain
        return chain

    def as_json(self) -> dict[str, Evaluated]:
        result: dict[str, Evaluated] = dict(self.entries)
        for key, chain in self.chains.items():
            result[key] = chain.as_json()
        return result

    def __len__(self) -> int:
        return len(self.entries) + len(self.chains)


def registry_collectors() -> tuple[Registry, dict[str, Collector]]:
    """Build a registry plus the collector table that feeds it.

    Returns:
        The registry, and a mapping of method name to collector suitable for
        passing to :class:`extract.evaluate.Evaluator`.
    """
    registry = Registry()
    collectors: dict[str, Collector] = {
        method: partial(registry.add, method) for method in REGISTERING_METHODS
    }
    collectors[DIALOGUE_OPENER] = registry.open_chain
    for method in CHAIN_TERMINATORS:
        collectors[method] = _ignore
    return registry, collectors


def _ignore(*args: Evaluated, **kwargs: Evaluated) -> None:
    """Collector for calls that hand data back to the engine and yield nothing."""
    return


__all__ = [
    "CHAIN_TERMINATORS",
    "REGISTERED_BY",
    "DIALOGUE_OPENER",
    "REGISTERING_METHODS",
    "Chain",
    "Registry",
    "registration_kind",
    "registry_collectors",
]
