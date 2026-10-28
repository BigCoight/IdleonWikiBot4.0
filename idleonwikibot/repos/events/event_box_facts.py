"""What each event box can hold."""

from __future__ import annotations

from idleonwikibot.facts._core.roll_leaf import outcome_fields
from idleonwikibot.facts.events.event_boxes import EVENT_BOXES, EventBoxesRecord
from idleonwikibot.models.events.event_box_outcome import EventBoxOutcome
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.places import Place


class EventBoxFacts(Repository[EventBoxOutcome]):
    """`_customblocks.event_boxes`, one row per outcome, keyed ``box:index``.

    A box its opening code gives no outcome to -- a time-skip item opened by
    the same functions -- has no rows.
    """
    place = Place("Events")

    def build(self) -> None:
        found = self.fact(EVENT_BOXES)
        if found is None:
            return
        rows, problems = outcomes_of(found)
        for problem in problems:
            self.version.problem(problem)
        for key, outcome in rows:
            self.add(key, outcome)


def outcomes_of(found: EventBoxesRecord) -> tuple[list[tuple[str, EventBoxOutcome]], list[str]]:
    """The fact's leaves as outcomes keyed ``box:index``, and the leaves refused."""
    rows: list[tuple[str, EventBoxOutcome]] = []
    problems: list[str] = []
    for box in found.boxes:
        for index, leaf in enumerate(box.outcomes):
            try:
                outcome = EventBoxOutcome.model_validate(
                    {
                        "index": index,
                        "box": box.box,
                        "trigger": box.trigger,
                        "opens_with": box.opens_with,
                        "counter": box.counter,
                        "rare": box.rules.rare if box.rules else None,
                        "spawned": box.rules.spawned if box.rules else {},
                        **outcome_fields(leaf),
                    }
                )
            except ValueError as error:
                problems.append(f"{EVENT_BOXES.name} {box.box} {index}: {error}")
                continue
            rows.append((f"{box.box}:{index}", outcome))
    return rows, problems
