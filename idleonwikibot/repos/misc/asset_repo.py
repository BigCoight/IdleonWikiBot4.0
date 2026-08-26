"""Every file the game ships, named where the data can account for it.

The bundle carries an OpenFL manifest of all 17,936 packaged assets. Their
filenames are internal handles -- ``Ccards27.png``, ``EquipmentHats42.png`` --
so the catalogue is only useful once each one is tied back to the thing it
depicts. Two routes do that, and neither of them guesses:

* the filename *is* an item's internal name, which settles it outright;
* the filename carries a Stencyl resource id -- ``sprite-204-7.png``,
  ``sound-717.mp3`` -- and the game ships its own table of what those ids are
  called;
* the filename carries a scene id -- ``scene-15.mbs``, ``scene-15.scn`` -- and
  the game ships its own table of what those maps are called;
* the filename is a prefix plus an index, and a binding in
  ``overrides/asset_families.toml`` records which table that index counts
  through, along with the evidence for saying so.

Everything else is listed as ``Unnamed``. ``python -m idleonwikibot.tools.asset_families``
writes the shortlist of families still to identify.
"""

from __future__ import annotations

import re
from typing import Any

from idleonwikibot.models.enums.asset_kind import AssetKind, NamedBy
from idleonwikibot.models.misc.asset import Asset
from idleonwikibot.repos.base import Loader, Repository
from idleonwikibot.repos.item.item_detail_repo import ItemDetailRepo
from idleonwikibot.repos.overrides import FamilyBinding, asset_families
from idleonwikibot.repos.registry import by_name

#: ``Ccards27`` splits into ``Ccards`` and ``27``. A name that is all digits has
#: no prefix to bind, so it is left whole.
NUMBERED = re.compile(r"^(.*?)(\d+)$")

#: ``sprite-204-7``, ``background-228-0``, ``sound-717``. The trailing number is
#: a frame or animation index and varies; the resource id is the first one.
RESOURCE_NAMED = re.compile(r"(sound|sprite|background)-(\d+)(?:-\d+)?")

#: ``scene-15``, which is both ``scene-15.mbs`` and ``scene-15.scn``. Scene ids
#: live in their own numbering, not Stencyl's resource ids, so they get their own
#: pattern rather than another alternative in the one above.
SCENE_NAMED = re.compile(r"scene-(\d+)")

#: Stencyl's resource kinds, from :mod:`extract.resources`.
BACKGROUND, SOUND, ACTOR_TYPE = 11, 15, 16

#: Where the resource and scene tables are written by the extractor.
RESOURCES_SECTION = "_resources"
SCENES_SECTION = "_scenes"


class AssetRepo(Repository[Asset]):
    sections = ("_assets",)
    category = "Misc"

    item_details: ItemDetailRepo

    def build(self) -> None:
        by_internal = {
            model.internal_name: model
            for _key, model in self.item_details.items()
            if model.internal_name
        }
        resources = self._resource_names()
        scenes = self._scene_names()
        bindings = asset_families()
        # Family bindings name repositories at runtime rather than through an
        # annotation, so they are fetched from the shared loader. It is the same
        # loader that built this repository, so ordering and cycle detection
        # still apply.
        loader = Loader.for_version(self.version)
        targets: dict[str, Repository[Any]] = {}

        for record in self.section():
            path = str(record["id"])
            name = path.rsplit("/", 1)[-1].rsplit(".", 1)[0]
            family, index = _split(name)

            display: str | None = None
            named_by = NamedBy.Unnamed

            item = by_internal.get(name)
            resource = resources.get(_resource_key(name))
            scene = scenes.get(_scene_id(name))
            if item is not None:
                display = item.render()
                named_by = NamedBy.Item
            elif resource:
                display = resource
                named_by = NamedBy.Resource
            elif scene:
                # Ahead of the family route deliberately. `scene-15` also splits
                # into the family `scene-` at index 15, so a binding on that
                # prefix would otherwise shadow the game's own answer.
                display = scene
                named_by = NamedBy.Scene
            elif family is not None and family in bindings:
                binding = bindings[family]
                repo = targets.get(binding.repo)
                if repo is None:
                    repo = loader.get(by_name(binding.repo))
                    targets[binding.repo] = repo
                display = _row_name(repo, index, binding)
                if display is not None:
                    named_by = NamedBy.Family

            self.add(
                path,
                Asset(
                    path=path,
                    name=name,
                    kind=AssetKind(record["kind"]),
                    size=int(record["bytes"]),
                    preload=bool(record["preload"]),
                    display_name=display,
                    named_by=named_by,
                    family=family,
                    index=index,
                ),
            )


    def _resource_names(self) -> dict[str, str]:
        """Stencyl's names for the numbered assets, keyed by filename prefix.

        Absent when the extraction had no packed asset blob to read the table
        out of. That costs the numbered names and nothing else, so it is not an
        error -- a bundle handed over on its own has no blob beside it.
        """
        if not self.version.has_section(RESOURCES_SECTION):
            return {}
        names: dict[str, str] = {}
        for record in self.version.section(RESOURCES_SECTION):
            name = str(record.get("name") or "")
            if not name:
                continue
            kind = int(record["kind"])
            if kind == SOUND:
                names[f"sound-{record['id']}"] = name
            elif kind == BACKGROUND:
                names[f"background-{record['id']}"] = name
            elif kind == ACTOR_TYPE and record.get("spriteId") is not None:
                # An actor's sprite is what the file is named after, but the
                # sprite's own record holds animation names -- the actor is the
                # thing with a name worth having.
                names[f"sprite-{record['spriteId']}"] = name
        return names

    def _scene_names(self) -> dict[int, str]:
        """The game's names for the numbered maps, keyed by scene id.

        Absent for the same reason as the resource names: the table is packed
        into ``default.pak``, so a bundle extracted without its blob has no map
        names and every ``scene-<id>`` file stays honestly unnamed.
        """
        if not self.version.has_section(SCENES_SECTION):
            return {}
        return {
            int(record["id"]): str(record["name"])
            for record in self.version.section(SCENES_SECTION)
            if record.get("name")
        }


def _resource_key(name: str) -> str:
    """``sprite-204-7`` -> ``sprite-204``, or "" if it is not resource-numbered."""
    match = RESOURCE_NAMED.fullmatch(name)
    return f"{match.group(1)}-{match.group(2)}" if match else ""


def _scene_id(name: str) -> int:
    """``scene-15`` -> 15, or -1 if it is not a scene file.

    -1 rather than ``None`` so the caller can look it up without a branch; no
    scene id is negative, so it can never collide with a real one.
    """
    match = SCENE_NAMED.fullmatch(name)
    return int(match.group(1)) if match else -1


def _split(name: str) -> tuple[str | None, int | None]:
    match = NUMBERED.match(name)
    if match is None or not match.group(1):
        return None, None
    return match.group(1), int(match.group(2))


def _row_name(
    repo: Repository[Any], index: int | None, binding: FamilyBinding
) -> str | None:
    """The name of the row an asset's index points at.

    An index past the end of the table is not an error -- the game ships spare
    artwork, and several families run longer than the data they illustrate -- but
    it is not a name either, so the asset stays unnamed.
    """
    if index is None:
        return None
    if binding.key:
        row = repo.get(binding.key.format(index=index))
        if row is None:
            return None
    else:
        at = index - binding.offset
        rows = repo.as_list
        if not 0 <= at < len(rows):
            return None
        row = rows[at]

    # `render()` is the model's wikitext, which for some models is every field
    # laid out end to end. A model that carries a display name means it, and the
    # field it keys itself on is the fallback -- a card's key is `A7`, which is
    # an identifier rather than a name.
    keyed = getattr(getattr(row, "Meta", None), "match_on", None)
    for field in ("display_name", "name", keyed):
        if field and isinstance(value := getattr(row, field, None), str) and value.strip():
            return value.strip()
    rendered = row.render().strip()
    return rendered or None
