"""The event box monsters drop."""

from __future__ import annotations

from idleonwikibot.facts.events.event_box_drop import EVENT_BOX_DROP
from idleonwikibot.models.events.event_box_drop import EventBoxDrop
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place
from idleonwikibot.repos.events.running_event_facts import RunningEventFacts


class EventBoxDropRepo(Repository[EventBoxDrop]):
    """`_customblocks.event_box_drop`, as one row.

    A box the code names (``Event_BoxDrop``, from 1.09a) is read from
    `RunningEventFacts`'s names; a name the build does not give is reported and
    the item left empty.
    """
    place = Place("Events")

    running: RunningEventFacts

    def build(self) -> None:
        found = self.fact(EVENT_BOX_DROP)
        if found is None:
            return
        item = found.item
        named = found.item_from
        if item is None and named is not None:
            names = {key: value for one in self.running.as_list for key, value in one.names.items()}
            item = names.get(named)
            if item is None:
                self.version.problem(f"{EVENT_BOX_DROP.name}: the box is {named}, which this build does not name")
        terms = found.one_in_terms
        try:
            row = EventBoxDrop.model_validate(
                {
                    "item": item,
                    "item_from": named,
                    "place": found.place,
                    "gates": found.gates,
                    "one_in": found.one_in,
                    "one_in_at_least": terms.at_least if terms else None,
                    "one_in_base": terms.base if terms else None,
                    "one_in_steps": terms.steps if terms else [],
                    "one_in_level_cap": terms.level_cap if terms else None,
                    "level_above": found.level_above,
                    "caps": found.caps,
                    "on_drop": found.on_drop,
                    "at_cap": found.at_cap,
                    "tokens": found.tokens,
                }
            )
        except (KeyError, ValueError) as error:
            self.version.problem(f"{EVENT_BOX_DROP.name}: {error}")
            return
        self.add(row.key, row)
