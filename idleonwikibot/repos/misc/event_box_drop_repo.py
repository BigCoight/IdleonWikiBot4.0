"""The event box monsters drop."""

from __future__ import annotations

from idleonwikibot.models.misc.event_box_drop import EventBoxDrop
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact
from idleonwikibot.repos.misc.running_event_repo import RunningEventRepo

#: The record the facts pass writes the drop under.
FACT = "event_box_drop"


class EventBoxDropRepo(Repository[EventBoxDrop]):
    """`_customblocks.event_box_drop`, as one row.

    A box the code names (``Event_BoxDrop``, from 1.09a) is read from
    `RunningEventRepo`'s names; a name the build does not give is reported and
    the item left empty.
    """

    sections = (FACTS,)
    category = "Events"

    running: RunningEventRepo

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        item = found.get("item")
        named = found.get("item_from")
        if item is None and named is not None:
            names = {key: value for one in self.running.as_list for key, value in one.names.items()}
            item = names.get(named)
            if item is None:
                self.version.problem(f"{FACT}: the box is {named}, which this build does not name")
        terms = found.get("one_in_terms") or {}
        try:
            row = EventBoxDrop.model_validate(
                {
                    "item": item,
                    "item_from": named,
                    "place": found["place"],
                    "gates": found["gates"],
                    "one_in": found["one_in"],
                    "one_in_at_least": terms.get("at_least"),
                    "one_in_base": terms.get("base"),
                    "one_in_steps": terms.get("steps", []),
                    "level_above": found.get("level_above"),
                    "caps": found.get("caps", []),
                    "on_drop": found.get("on_drop", {}),
                    "at_cap": found.get("at_cap"),
                    "tokens": found.get("tokens", []),
                }
            )
        except (KeyError, ValueError) as error:
            self.version.problem(f"{FACT}: {error}")
            return
        self.add(row.key, row)
