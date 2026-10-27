"""How an asset gets its name: from the game's resource and scene records, or by hand."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from idleonwikibot.models.items.item_detail import ItemDetail
from idleonwikibot.models.plumbing.assets.asset_kind import NamedBy
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos._core.loader import Loader
from idleonwikibot.repos._core.overrides import FamilyBinding, is_placeholder
from idleonwikibot.repos._core.registry import by_name

#: ``sprite-204-7``, ``background-228-0``, ``sound-717``. The trailing number is
#: a frame or animation index and varies; the resource id is the first one.
RESOURCE_NAMED = re.compile(r"(sound|sprite|background)-(\d+)(?:-\d+)?")


#: ``scene-15``, which is both ``scene-15.mbs`` and ``scene-15.scn``. Scene ids
#: live in their own numbering, not Stencyl's resource ids, so they get their own
#: pattern rather than another alternative in the one above.
SCENE_NAMED = re.compile(r"scene-(\d+)")


@dataclass
class Naming:
    """The five routes to an asset's display name, and the order they are tried.

    The order is not arbitrary and each step of it was earned. An item's own
    internal name and Stencyl's resource table are the game saying what a file
    is, so they come first. **The more specific answer wins**: a sprite sheet's
    animation says which picture that one file is, and the actor type's name
    says what the whole sprite is, so the sheet is asked first -- otherwise
    `Monster` answers for all 238 of sprite 2's files and no monster sheet is
    ever reached. The scene table comes before the family bindings deliberately:
    `scene-15` also splits into the family `scene-` at index 15, so a binding on
    that prefix would otherwise shadow the game's own answer. The family route
    is last because it is the only one that rests on a human's confirmed
    judgement rather than on something the game itself says.

    Anything none of the four names is left `Unnamed`, never guessed at. A
    minified name is worse than admitting the file is unidentified, because it
    looks like an answer.

    **Every route that reads a name out of another table is guarded**, because
    every one of them can come back with something that is not a name. The item
    table calls a card by its own id and calls 278 unused slots `DONTFILL`;
    `MonsterRepo` calls seven of its registrations `Error`, `Filler` or
    `behemoth`'s blank; a family binding can land on a row reading `UNDER
    CONSTRUCTION`. A refused name falls through to the next route, and if
    nothing else answers the file is honestly `Unnamed`.
    """

    by_internal: dict[str, ItemDetail]
    monsters: dict[str, str]
    resources: dict[str, str]
    #: ``sprite-2-158`` -> the animation that sheet holds, which for sprite 2 is
    #: a monster's registration key. Keyed by the whole stem rather than by
    #: sprite id, because working out which animation a file is takes the *set
    #: of files that exist* and that is only known once.
    sheets: dict[str, str]
    #: ``sprite-2-158`` -> how many frames that animation has.
    sheet_frames: dict[str, int]
    scenes: dict[int, str]
    bindings: dict[str, Any]
    loader: Loader
    #: Repositories fetched for a family binding, kept so a binding used by 690
    #: files resolves its repository once.
    targets: dict[str, Repository[Any]] = field(default_factory=dict)

    def name_for(
        self, name: str, family: str | None, index: int | None
    ) -> tuple[str | None, NamedBy]:
        """The best name for one file, and which route produced it.

        The route is returned alongside the name because it is what makes the
        27.3% named figure meaningful: a name from the game's own tables and a
        name from a human's confirmed binding are not the same claim.
        """
        item = self.by_internal.get(name)
        if item is not None and _is_a_name(item.render(), name):
            return item.render(), NamedBy.Item
        monster = self.monsters.get(name)
        if monster is not None and _is_a_name(monster, name):
            return monster, NamedBy.Monster
        # Before the resource route, not after it. Both are the game's own table;
        # this is it read one level deeper, and it is about the single picture
        # rather than about the sprite the picture belongs to. A sprite's actor
        # type has one name for all of its files -- `Monster` covers 238 of them
        # -- so asking it first buries every sheet name underneath it.
        sheet = self.monsters.get(self.sheets.get(name, ""))
        if sheet and _is_a_name(sheet, name):
            return sheet, NamedBy.Sprite
        resource = self.resources.get(_resource_key(name))
        if resource:
            return resource, NamedBy.Resource
        scene = self.scenes.get(_scene_id(name))
        if scene:
            return scene, NamedBy.Scene
        return self._by_family(family, index)

    def _by_family(
        self, family: str | None, index: int | None
    ) -> tuple[str | None, NamedBy]:
        """The row a confirmed family binding says this file is a picture of.

        A binding that resolves to no row still yields no name and no route: the
        family is right about which table, and simply has more pictures in it
        than the table has rows.
        """
        if family is None or family not in self.bindings:
            return None, NamedBy.Unnamed
        binding = self.bindings[family]
        repo = self.targets.get(binding.repo)
        if repo is None:
            repo = self.loader.get(by_name(binding.repo))
            self.targets[binding.repo] = repo
        display = _row_name(repo, index, binding)
        if display is None or not _is_a_name(display, ""):
            return None, NamedBy.Unnamed
        return display, NamedBy.Family


def _is_a_name(display: str, internal: str) -> bool:
    """Whether a name a table handed back says anything worth recording.

    Two ways it does not, both measured on 1.20a. **The id spelled back**: ten
    items, `CardsA0` among them, whose table entry is their own internal name,
    which is the id spelled back and not a name. And **the game's own
    placeholder vocabulary**: 278 item slots are named `DONTFILL`, seven monsters
    are named `Error` or `Filler`, and three family rows read `UNDER
    CONSTRUCTION`. All of those say the entry is unused; none says what the
    picture is of.

    Refusing them is what makes the later routes reachable -- the card families
    resolve through `CardRepo` and would otherwise never be asked -- and it is
    what stops four different sprite sheets all being called `Error`.

    Pass "" for `internal` where the comparison does not apply, as it does not
    for a family binding: the row is looked up by index, so it was never going
    to be the filename spelled back.
    """
    return bool(display) and display != internal and not is_placeholder(display)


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
    for attribute in ("display_name", "name", keyed):
        if not attribute:
            continue
        value = getattr(row, attribute, None)
        if isinstance(value, str) and value.strip():
            return value.strip()
    rendered = row.render().strip()
    return rendered or None
