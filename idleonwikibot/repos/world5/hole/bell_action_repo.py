"""What the Hole's bell can be told to do."""

from __future__ import annotations

from idleonwikibot.models.world5.hole.bell import BellAction
from idleonwikibot.repos.base import Repository
from idleonwikibot.repos.overrides import load


class BellActionRepo(Repository[BellAction]):
    """The bell's four actions, keyed by name.

    Every value comes from `overrides/hole_tables.toml`: the bundle drives these
    by index and names none of them. A repository with no section at all rather
    than one pretending to read `HolesInfo`, which is what 3.0 declared while
    reading nothing from it.
    """

    sections = ()
    category = "Worlds/5/Hole"

    def build(self) -> None:
        for index, entry in enumerate(load("hole_tables").get("bell_action", [])):
            self.add(
                str(entry["name"]),
                BellAction(
                    index=index,
                    name=str(entry["name"]),
                    description=str(entry["description"]),
                ),
            )
