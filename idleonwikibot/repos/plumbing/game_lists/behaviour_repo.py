"""The behaviour catalogue, out of the file the editor wrote it to."""

from __future__ import annotations

from idleonwikibot.models.plumbing.game_lists.behaviour import (
    Behaviour,
    BehaviourBlock,
    BehaviourEvent,
    BehaviourSetting,
)
from idleonwikibot.models.plumbing.game_lists.game_list_records import (
    BehaviourAttributeRecord,
    BehaviourBlockRecord,
    BehaviourEventRecord,
    BehaviourRecord,
)
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.declared_sections import Section
from idleonwikibot.repos._core.places import Place


class BehaviourRepo(Repository[Behaviour]):
    """Every behaviour script, keyed by its name.

    Decoded from ``behaviors.mbs`` -- see `core.extract.behaviours`. It is the
    game's own account of what each script can be configured with and what it
    answers to, and it is the only thing that can put a name to a value a map
    carries: a map lists its behaviours' settings by the per-script ids this
    holds.

    **Nothing in it names anything the game stores.** A setting's id is unique
    within its own script, so a name here that matches a save container is a
    script that reads it, not a name for a slot of it.
    """

    behaviours = Section(BehaviourRecord, "_behaviours")
    place = Place("Game Lists")

    def build(self) -> None:
        for row in self.behaviours.values():
            self.add(row.name, _behaviour(row))


def _settings(row: BehaviourRecord) -> dict[str, BehaviourSetting]:
    """A script's settings, keyed by the name the editor showed.

    Unique within a script on every build measured. A repeat would be two
    settings under one name, and the first is kept rather than the last so that
    the id a map's configured value names still resolves.
    """
    found: dict[str, BehaviourSetting] = {}
    for one in row.attributes:
        found.setdefault(one.full_name, _setting(one))
    return found


def _behaviour(row: BehaviourRecord) -> Behaviour:
    return Behaviour(
        id=row.id,
        name=row.name,
        classname=row.classname,
        package=row.package,
        type=row.type,
        actor_id=row.actor_id,
        scene_id=row.scene_id,
        description=row.description,
        draw_order=row.draw_order,
        settings=_settings(row),
        events=[_event(one) for one in row.events],
        blocks=[_block(one) for one in row.blocks],
    )


def _setting(row: BehaviourAttributeRecord) -> BehaviourSetting:
    return BehaviourSetting(
        id=row.id,
        full_name=row.full_name,
        name=row.name,
        type=row.type,
        order=row.order,
        hidden=row.hidden,
        description=row.description,
        dropdown=row.dropdown,
    )


def _event(row: BehaviourEventRecord) -> BehaviourEvent:
    return BehaviourEvent(
        id=row.id,
        name=row.name,
        display_name=row.display_name,
        order=row.order,
        enabled=row.enabled,
        repeats=row.repeats,
    )


def _block(row: BehaviourBlockRecord) -> BehaviourBlock:
    return BehaviourBlock(
        id=row.id, block_id=row.block_id, type=row.type
    )
