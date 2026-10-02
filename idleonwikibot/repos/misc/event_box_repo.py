"""What each event box can hold."""

from __future__ import annotations

from idleonwikibot.models.misc.event_box_outcome import EventBoxOutcome
from idleonwikibot.models.misc.roll_outcome import outcome_fields
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.code_facts import FACTS, code_fact

#: The record the facts pass writes the boxes under.
FACT = "event_boxes"


class EventBoxRepo(Repository[EventBoxOutcome]):
    """`_customblocks.event_boxes`, one row per outcome, keyed ``box:index``.

    A box its opening code gives no outcome to -- a time-skip item opened by
    the same functions -- has no rows.
    """

    sections = (FACTS,)
    category = "Events"

    def build(self) -> None:
        found = code_fact(self, FACT)
        if found is None:
            return
        for box in found["boxes"]:
            for index, leaf in enumerate(box["outcomes"]):
                try:
                    outcome = EventBoxOutcome.model_validate(
                        {
                            "index": index,
                            "box": box["box"],
                            "trigger": box["trigger"],
                            "opens_with": box["opens_with"],
                            "counter": box.get("counter"),
                            "rare": (box.get("rules") or {}).get("rare"),
                            "spawned": (box.get("rules") or {}).get("spawned") or {},
                            **outcome_fields(leaf),
                        }
                    )
                except ValueError as error:
                    self.version.problem(f"{FACT} {box['box']} {index}: {error}")
                    continue
                self.add(f"{box['box']}:{index}", outcome)
