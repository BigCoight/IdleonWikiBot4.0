"""The archive on disk: its register, its layout, and reading a capture back.

::

    archive/
      index.json              the register, in capture order
      bundles/<hash>.js.gz    the game's N.js, gzipped 5.5:1
      paks/<hash>.pak         default.pak, stored raw -- it does not compress
      <hash>/                 what this code made of that bundle, at the time
        manifest.json         section inventory
        assets.json           asset list, with content hashes
        rules.json            deciphered logic
        data.json             every keyed repository, merged
      blobs/<aa>/<hash>.png   frozen; see store.blobs

**The inputs are the half that cannot be replaced.** Steam overwrites the bundle
in place and a pak only exists for the build currently installed, so an input not
archived on the day is gone. The derived directory beside it is kept as well,
because it is the record of what this code produced *at the time*: re-deriving it
later from the bundle answers a different question, and a report that cannot tell
the two apart reports a patch that changed one card as having changed 272.

A few captures live under their label rather than their hash. Nothing is moved to
match: a register that records where each capture is does not need them all in
one shape.

Order in ``index.json`` is capture order and nothing sorts it. **Capture order is
when a build was looked at, not when it shipped** -- a recovery run can add fifty
older builds in one afternoon. Which build came before which
is :meth:`Archive.in_build_order`, and it comes off ``overrides/archive/versions.toml``:
the labels do not sort -- ``1.19`` is newer than ``2.35``, because the game was
renumbered -- but that file is written oldest first and appended to, so its file
order is the sequence.
"""

from __future__ import annotations

import gzip
import json
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.export.images import Category
from idleonwikibot.core.sprites.grouping import NO_WORLD as _NO_WORLD
from idleonwikibot.core.sprites.grouping import sprite_folder
from idleonwikibot.core.store import signpost
from idleonwikibot.core.store.blobs import BlobStore
from idleonwikibot.core.store.entry import Artefact, VersionEntry
from idleonwikibot.core.store.versions import (
    VERSIONS_FILE,
    LabelInUse,
    VersionLabel,
    VersionTable,
)
from idleonwikibot.repos.places import key_of
from idleonwikibot.repos.renamed import current_keyed

#: Where a picture of an item goes, and a picture of a monster. These are
#: `ItemDetailRepo`'s and `MonsterRepo`'s export folders, written out rather
#: than imported: reaching for those two classes here would pull the whole
#: repository package into the archive for two strings, and a capture is
#: read long after the code that built it.
ITEM_CATEGORY = "Items"
ENEMY_CATEGORY = "Enemies"

#: Where a monster's sprite sheet and the animations cut from it live, under
#: `Enemies/`. The layout is ``Sprites/<category>``, one level under the world.
SPRITES = "Sprites"

#: Re-exported so callers that already import this module for `SPRITES` get the
#: matching leftover folder from the one place that defines it.
NO_WORLD = _NO_WORLD

ARCHIVE_ROOT = paths.ARCHIVE_ROOT

#: The register.
INDEX = "index.json"

#: Where the content-addressed images live, relative to the archive root. Frozen:
#: read from, never written to.
BLOBS = "blobs"

#: The game's own inputs, named by short hash rather than by label -- a label
#: is an annotation somebody applies, and can be changed or lost.
BUNDLES = "bundles"
PAKS = "paks"

#: Suffixes for the two inputs. The bundle is gzipped because it goes 5.5:1; the
#: pak is not, because it returns 1.03:1 and is already 41 MB.
BUNDLE_SUFFIX = ".js.gz"
PAK_SUFFIX = ".pak"


class MissingArtefact(FileNotFoundError):
    """A capture does not hold the file a comparison needs."""


class LabelConflict(Exception):
    """Two different bundles want the same label."""


@dataclass(frozen=True)
class ArchivedVersion:
    """One capture, and the artefacts it holds."""

    entry: VersionEntry
    directory: Path
    #: The archive it came out of, so a reader can reach its inputs.
    archive: Archive | None = None

    @property
    def label(self) -> str:
        return self.entry.label

    def path(self, artefact: Artefact) -> Path:
        return self.directory / artefact.filename

    def holds(self, artefact: Artefact) -> bool:
        return self.path(artefact).is_file()

    @property
    def has_bundle(self) -> bool:
        return self.archive is not None and self.archive.has_bundle(self.entry.sha256)

    @property
    def has_pak(self) -> bool:
        return self.archive is not None and self.archive.has_pak(self.entry.sha256)

    def inputs(self) -> str:
        """What of the game's own files this capture kept, for `archive list`."""
        held = [
            name
            for name, present in (("bundle", self.has_bundle), ("pak", self.has_pak))
            if present
        ]
        return "+".join(held) or "-"

    def read(self, artefact: Artefact) -> Any:
        """One artefact's contents.

        The data artefact comes back under today's repository and field names.
        A capture keeps the names its code used when it was stored, and a
        reader asking for ``Enemies/MonsterMapRepo`` of a capture that stored it
        as ``Enemies/MapDataRepo`` would otherwise find nothing and carry on.

        Raises:
            MissingArtefact: If this capture does not hold it. The message names
                the command that writes it, because reporting "no changes" for a
                comparison that could not be made is the failure this whole
                package exists to prevent.
        """
        path = self.path(artefact)
        if not path.is_file():
            raise MissingArtefact(
                f"{self.label} has no {artefact.filename}, so {artefact.describes} "
                f"cannot be compared.\nIt is written by:\n    "
                f"{artefact.produced_by(self.label)}"
            )
        content = json.loads(path.read_text(encoding="utf-8"))
        return current_keyed(content) if artefact is Artefact.DATA else content

    def asset_categories(self) -> dict[str, Category]:
        """Which repository's subject each asset is a picture of, where one is.

        The repository decides the folder. Three routes, all read from the
        archived export rather than a live build, so
        this answers for a capture whose sections are long gone:

        * the filename **is** an item's internal name -- 2,412 images -- so it is
          a picture of an item, filed under that item's own ``Type``;
        * the filename is a **monster's** registration key -- 150 -- so it is a
          picture of an enemy;
        * the filename is a **sprite sheet** whose animation is a monster's, so
          it goes to ``Enemies/Sprites/<world>/`` beside the animations cut from
          it;
        * the family carries a **confirmed binding** in `asset_families.toml`, so
          it is a picture of whatever that repository holds.

        Item beats monster where both apply, which is not a tiebreak but the
        order `AssetRepo` already names in: 73 filenames are both an item id and
        a monster id -- 52 ids and their scale variants -- and the picture the
        item route named is the item's icon.

        **A bound row's own category is part of the answer**, so
        `CardsA0.png` reads `Cards/Blunder Hills` rather than `Cards`. Only a
        binding with a `key` template contributes one: an offset binding indexes
        the *ordered* export, which keeps the placeholders the keyed export drops,
        so resolving one from `data.json` would be off by however many
        placeholders precede it -- and a picture filed under the wrong set is
        worse than one filed under none.

        Returns:
            Asset path to :class:`export.images.Category` -- ``Item``,
            ``Enemies``, ``Cards`` plus the row's ``Blunder Hills``. Absent for an asset no repository accounts
            for, which is 73% of them: the game ships far more pictures than it
            ships data about, and a category invented for those would be a guess.
        """
        from idleonwikibot.repos.overrides import bound_asset_families
        from idleonwikibot.repos.registry import by_name

        if not self.holds(Artefact.DATA):
            return {}
        data = self.read(Artefact.DATA)
        rows = data.get(key_of("AssetRepo"), {})
        if not isinstance(rows, dict):
            return {}
        monsters = set(data.get(key_of("MonsterRepo"), {}))
        items = data.get(key_of("ItemDetailRepo"), {})
        worlds = _worlds(data)
        keys = _monster_keys(data)
        companions = set(data.get(key_of("CompanionRepo"), {}))
        bindings = bound_asset_families()
        bound = {
            prefix: _category_of(binding.repo, by_name)
            for prefix, binding in bindings.items()
        }

        categories: dict[str, Category] = {}
        for key, row in rows.items():
            if not isinstance(row, dict):
                continue
            if row.get("namedBy") == "Item":
                categories[key] = Category(
                    ITEM_CATEGORY, _item_type(items, str(row.get("name") or ""))
                )
            elif row.get("name") in monsters:
                categories[key] = Category(ENEMY_CATEGORY)
            elif row.get("namedBy") == "Sprite":
                display = str(row.get("displayName") or "")
                # Not `key`: that is the asset's path and the loop variable, and
                # shadowing it files 219 categories under a monster id rather
                # than under a picture. Nothing fails; the sheets quietly stop
                # being categorised.
                monster = keys.get(display, "")
                folder = sprite_folder(
                    monster, worlds.get(display, ""), monster in companions
                )
                categories[key] = Category(ENEMY_CATEGORY, f"{SPRITES}/{folder}")
            elif (category := bound.get(row.get("family") or "")) is not None:
                family = str(row.get("family") or "")
                within = _row_category(data, category, bindings[family], row)
                categories[key] = Category(category, within)
        return categories

    def asset_names(self) -> dict[str, str]:
        """What each asset depicts, from the archived export.

        ``AssetRepo`` is keyed by path and its keyed and ordered exports are
        identical -- 17,936 rows either way on 1.19, none of them placeholders --
        so the merged ``data.json`` carries the names and the ordered export does
        not need archiving as well.

        Absent is fine: the asset diff still runs, it just reads in the game's
        internal names.
        """
        if not self.holds(Artefact.DATA):
            return {}
        rows = self.read(Artefact.DATA).get(key_of("AssetRepo"), {})
        if not isinstance(rows, dict):
            return {}
        return {
            key: row["displayName"]
            for key, row in rows.items()
            if isinstance(row, dict) and row.get("displayName")
        }


def checkout_table(root: Path) -> Path | None:
    """The label table of the checkout whose ``archive/`` ``root`` is, or None.

    The table's place inside a checkout is the project's own
    (``overrides/archive/versions.toml`` under the package), so a root named
    ``archive`` with that file beside it in the parent is a checkout's archive.
    """
    if root.name != paths.ARCHIVE_ROOT.name:
        return None
    table = root.resolve().parent / VERSIONS_FILE.relative_to(paths.REPO_ROOT)
    return table if table.is_file() else None


@dataclass(frozen=True)
class Archive:
    """The archive root, and the register of what is in it."""

    root: Path = ARCHIVE_ROOT
    #: An explicit label table. Almost never given -- see :attr:`versions`.
    version_table: VersionTable | None = None

    @property
    def versions(self) -> VersionTable:
        """Where this archive's labels live.

        The real archive uses the committed table under ``overrides/``, so the
        labels are held somewhere git can protect while ``archive/`` is
        gitignored. That is the point of naming captures by hash: the identity is
        in the archive, the names are in the repository.

        **A scratch archive gets a table of its own, beside it.** A test or a
        throwaway root that shared the project's table could rename a real
        capture, and a capture writes a row without being asked -- so the sharing
        would not even be visible in the calling code.

        **Another checkout's archive reads that checkout's table.** A worktree
        pointed at the main checkout's ``archive/`` finds the labels in the main
        checkout's ``overrides/``, so no build is named by its hash there. A
        root is a checkout's archive when the checkout beside it holds the table.
        """
        if self.version_table is not None:
            return self.version_table
        if self.root == ARCHIVE_ROOT:
            return VersionTable()
        beside = checkout_table(self.root)
        if beside is not None:
            return VersionTable(beside)
        return VersionTable(self.root / "versions.toml")

    @property
    def index_path(self) -> Path:
        return self.root / INDEX

    @property
    def blobs(self) -> BlobStore:
        """The frozen image store. Read from; never added to.

        Its contents are the bytes the pak stored, which are compressed. Read one
        through :func:`store.images.picture_bytes` rather than directly, or the
        `.png` you get back will be a gzip stream.
        """
        return BlobStore(self.root / BLOBS)

    def directory(self, entry: VersionEntry) -> Path:
        return self.root / entry.directory

    def signpost(self, sha256: str) -> Path | None:
        """Refresh the file whose *name* says which build a directory holds.

        A capture's directory is its hash and stays that way, so this is what
        makes the archive browsable: `1.20.md` beside the
        artefacts, renamed when the build is renamed. See :mod:`store.signpost`.

        Returns the file written, or None when the build has no name or no
        directory to leave it in.
        """
        entry = self.find(sha256)
        if entry is None:
            return None
        label = self.versions.label_of(sha256)
        if label is None:
            signpost.clear(self.directory(entry))
            return None
        return signpost.write(self.directory(entry), entry, label)

    # ------------------------------------------------------------------
    # the game's own inputs
    # ------------------------------------------------------------------

    def bundle_path(self, sha256: str) -> Path:
        return self.root / BUNDLES / f"{sha256[:12]}{BUNDLE_SUFFIX}"

    def pak_path(self, sha256: str) -> Path:
        return self.root / PAKS / f"{sha256[:12]}{PAK_SUFFIX}"

    def has_bundle(self, sha256: str) -> bool:
        return self.bundle_path(sha256).is_file()

    def has_pak(self, sha256: str) -> bool:
        return self.pak_path(sha256).is_file()

    def read_bundle(self, sha256: str) -> bytes:
        """The archived ``N.js``, decompressed.

        Raises:
            MissingArtefact: If this build's bundle was never archived. Nothing
                can produce it -- Steam overwrites the file in place -- so the
                message says that rather than naming a command.
        """
        path = self.bundle_path(sha256)
        if not path.is_file():
            raise MissingArtefact(
                f"No bundle archived for {sha256[:12]}, so nothing can be "
                f"re-derived from it. Steam overwrites N.js in place, so a build "
                f"whose bundle was not archived on the day cannot be fetched again."
            )
        return gzip.decompress(path.read_bytes())

    def store_bundle(self, sha256: str, data: bytes) -> bool:
        """Archive one ``N.js``, gzipped.

        Returns:
            True if this call wrote it, False if it was already archived. An
            archived input is never overwritten: it is the one thing here that
            cannot be made again, and a re-capture has no business touching it.
        """
        return _write_once(self.bundle_path(sha256), lambda: gzip.compress(data))

    def store_pak(self, sha256: str, data: bytes) -> bool:
        """Archive one ``default.pak``, raw -- it returns 1.03:1 from gzip.

        Returns:
            True if this call wrote it, False if it was already archived.
        """
        return _write_once(self.pak_path(sha256), lambda: data)

    # ------------------------------------------------------------------
    # the register
    # ------------------------------------------------------------------

    def entries(self) -> list[VersionEntry]:
        """Every capture, in capture order, labelled from the version table.

        An absent index is an empty archive, not an error -- that is a fresh
        checkout.

        Raises:
            ValueError: If the index exists but holds no list of versions. The
                one directory with no second copy does not get to be guessed at.
        """
        if not self.index_path.is_file():
            return []
        payload = json.loads(self.index_path.read_text(encoding="utf-8"))
        versions = payload.get("versions", [])
        if not isinstance(versions, list):
            raise ValueError(f"{self.index_path} has no list of versions.")
        labels = {row.sha256: row.label for row in self.versions.rows()}
        return [
            VersionEntry.from_json(row, labels.get(str(row.get("sha256", ""))))
            for row in versions
        ]

    def in_build_order(self) -> list[VersionEntry]:
        """Every capture, oldest build first, and not in capture order.

        **Capture order is not build order.** It reads as one only while every
        capture is made the day its build ships; a recovery run re-captures fifty
        builds in an afternoon and the register then runs ``1.20b, 1.20, 1.20a,
        1.19b ... 1.00``, where "the one before" is ``1.00`` and a bare
        ``changelog`` compares ``1.00a`` against ``1.00``.

        The labels are not the order either -- ``1.19`` is newer than ``2.35``,
        because the game was renumbered. But ``overrides/archive/versions.toml`` is
        written oldest first and ``record`` appends, so **its file order is the
        build order**, hand-maintained, in the one file that already says what a
        build is called. A capture the table has never named sorts after
        everything it has, in capture order: it has no place in the sequence
        until somebody gives it one.
        """
        place = {row.sha256: index for index, row in enumerate(self.versions.rows())}
        after = len(place)
        return sorted(
            self.entries(),
            key=lambda entry: place.get(entry.sha256, after),
        )

    def write(self, entries: list[VersionEntry]) -> None:
        """Replace the register with these entries, in this order.

        Order is capture order and is meaningful, so this writes the list it is
        given rather than sorting. The whole file is rewritten each time: it is a
        few hundred lines, and a partial update to the index of the one
        directory with no second copy is not worth the speed.
        """
        self.root.mkdir(parents=True, exist_ok=True)
        self.index_path.write_text(
            json.dumps(
                {"versions": [entry.to_json() for entry in entries]},
                indent=2,
                ensure_ascii=False,
            )
            + "\n",
            encoding="utf-8",
        )

    def find(self, sha256: str) -> VersionEntry | None:
        """The capture of this exact bundle, if there is one."""
        return next((e for e in self.entries() if e.sha256 == sha256), None)

    def open(self, entry: VersionEntry) -> ArchivedVersion:
        return ArchivedVersion(entry, self.directory(entry), self)

    def by_label(self, label: str) -> ArchivedVersion:
        """One capture by its label.

        Raises:
            KeyError: If nothing is captured under that label.
        """
        for entry in self.entries():
            if entry.label == label:
                return self.open(entry)
        known = ", ".join(entry.label for entry in self.entries()) or "nothing"
        raise KeyError(f"No capture labelled {label!r}. The archive holds: {known}")

    def last(self, count: int = 2) -> list[ArchivedVersion]:
        """The newest builds, oldest of them first.

        Build order, not capture order -- see :meth:`in_build_order`.
        """
        return [self.open(entry) for entry in self.in_build_order()[-count:]]

    def resolve_pair(
        self, old: str | None, new: str | None
    ) -> tuple[ArchivedVersion, ArchivedVersion]:
        """Which two captures a changelog means, for the CLI and the app alike.

        No arguments is the last two in **build** order -- see
        :meth:`in_build_order` for why that is neither capture order nor label
        order. One argument names the later of the pair and the build before it
        is the earlier, which is the question actually being asked when a single
        version is named. Naming both is always available and always exact.

        Raises:
            ValueError: If the archive does not hold enough captures.
            KeyError: If a named label is not in it.
        """
        if old is not None and new is not None:
            return self.by_label(old), self.by_label(new)

        entries = self.in_build_order()
        if len(entries) < 2:
            raise ValueError(
                f"The archive holds {len(entries)} capture(s) and a changelog "
                f"needs two. Capture a version that is already extracted with:\n"
                f"    python -m idleonwikibot archive capture --version <n>"
            )
        if old is None:
            return self.open(entries[-2]), self.open(entries[-1])

        labels = [entry.label for entry in entries]
        if old not in labels:
            raise KeyError(f"No capture labelled {old!r}. The archive holds: {labels}")
        position = labels.index(old)
        if position == 0:
            raise ValueError(f"{old} is the first capture; nothing precedes it.")
        return self.open(entries[position - 1]), self.open(entries[position])

    def record(self, entry: VersionEntry) -> bool:
        """Put a capture in the register, replacing an earlier one in place.

        Replacing in place rather than appending is what keeps capture order
        meaningful when a version is re-captured: a rebuilt 1.18 is still the
        1.18 that came before 1.19, whatever day the rebuild happened.

        Matched on the hash alone, because the bundle is the identity. Matching
        on the label as well makes the label one, and a re-capture under a new
        name then leaves two entries for a single bundle. Labels live in the
        version table and clash there, where the fix is one line.

        The label is written to that table here rather than by the caller, so
        that a row in the register always has a name. A hash the table already
        knows keeps the name it has: a re-capture must not undo a label somebody
        corrected by hand, which is why the label is not a directory name.

        Returns:
            True if this call named the bundle for the first time.

        Raises:
            LabelConflict: If a different bundle already answers to this label.
        """
        try:
            named = self.versions.record(
                VersionLabel(
                    entry.sha256, entry.label, entry.steam_build, entry.manifest
                )
            )
        except LabelInUse as error:
            raise LabelConflict(str(error)) from error
        self.register(entry)
        self.signpost(entry.sha256)
        return named

    def register(self, entry: VersionEntry) -> None:
        """Put a capture in the register, named or not.

        Separate from :meth:`record` so that **a capture with no label still
        reaches the register.** One that does not is 19 MB of artefacts, bundle
        and pak on disk with no row saying they are there -- invisible to
        `archive list`, to the sweep's resume, and to the naming pass that reads
        the register.

        Being in the register is a fact about what the archive holds. Having a
        name is a fact about what somebody has decided to call it, and the
        second is what `versions.toml` is for.
        """
        entries = self.entries()
        for position, existing in enumerate(entries):
            if existing.sha256 == entry.sha256:
                entries[position] = entry
                break
        else:
            entries.append(entry)
        self.write(entries)

    def relabel(self, old: str, new: str) -> str:
        """Rename one capture, touching no archived byte.

        Returns:
            The short hash of the capture that was renamed.

        Raises:
            KeyError: If nothing is labelled ``old``.
            LabelConflict: If ``new`` already names a different bundle.
        """
        try:
            renamed = self.versions.relabel(old, new)
        except LabelInUse as error:
            raise LabelConflict(str(error)) from error
        self.signpost(renamed.sha256)
        return renamed.short_hash

    def forget(self, label: str, inputs: bool = False) -> ForgetResult:
        """Remove one capture from the register, without a hand-edit.

        The register row and the derived directory both regenerate from the
        archived bundle, which is why they are kept alongside it. The
        bundle and the pak regenerate from nothing at all, so they are left where
        they are and reported, unless ``inputs`` explicitly asks otherwise.

        Args:
            label: Which capture.
            inputs: Also delete the archived bundle and pak. Irreversible.

        Raises:
            KeyError: If nothing is captured under that label.
        """
        version = self.by_label(label)
        entry = version.entry
        result = ForgetResult(label=label, sha256=entry.sha256)

        if version.directory.is_dir():
            for child in sorted(version.directory.rglob("*"), reverse=True):
                if child.is_file():
                    child.unlink()
                else:
                    child.rmdir()
            version.directory.rmdir()
            result.directory = version.directory

        self.write([e for e in self.entries() if e.sha256 != entry.sha256])
        self.versions.forget(entry.sha256)

        for path, kept in (
            (self.bundle_path(entry.sha256), not inputs),
            (self.pak_path(entry.sha256), not inputs),
        ):
            if not path.is_file():
                continue
            if kept:
                result.kept.append(path)
            else:
                path.unlink()
                result.removed.append(path)
        return result


@dataclass
class ForgetResult:
    """What `archive forget` removed, and what it deliberately did not."""

    label: str
    sha256: str
    directory: Path | None = None
    #: Inputs left in place, because they cannot be made again.
    kept: list[Path] = field(default_factory=list)
    #: Inputs deleted, because ``--inputs`` asked for it.
    removed: list[Path] = field(default_factory=list)

    def render(self) -> str:
        lines = [f"forgot {self.label}  ({self.sha256[:12]})"]
        lines.append("  register entry removed")
        if self.directory is not None:
            lines.append(f"  removed {self.directory}")
        for path in self.removed:
            lines.append(f"  removed {path}  -- this cannot be fetched again")
        for path in self.kept:
            lines.append(f"  kept    {path}")
        if self.kept:
            lines.append(
                "  The inputs are left because nothing can produce them again. "
                "Pass --inputs to delete them too."
            )
        return "\n".join(lines)


def _write_once(path: Path, produce: Callable[[], bytes]) -> bool:
    """Write a file only if it is not there, and say whether it wrote.

    ``produce`` is a callable rather than the bytes themselves so that gzipping
    23.5 MB is not paid for on a re-capture that is about to skip the write.
    """
    if path.is_file():
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(produce())
    return True


def _monster_keys(data: dict[str, Any]) -> dict[str, str]:
    """Monster display name -> registration key, from the archived export.

    A sprite sheet's row carries the name and not the key, and the key is what
    `sprite_groups` is written against -- `Pet0` rather than `Squirrel`, because
    a registration key is stable across the renames a display name goes through.
    """
    rows = data.get(key_of("MonsterRepo"), {})
    if not isinstance(rows, dict):
        return {}
    return {
        row["name"]: str(key)
        for key, row in rows.items()
        if isinstance(row, dict) and row.get("name")
    }


def _worlds(data: dict[str, Any]) -> dict[str, str]:
    """Monster display name -> the world the map table places it in.

    Keyed by display name rather than by registration key, because a sprite
    sheet's row carries the name and not the key -- both sides come out of
    `MonsterRepo.render()`, so they are the same string by construction.
    Checked on 1.20a: 115 display names, none of them in two worlds.

    Covers **112 of 223** sprite sheets. The rest are bosses, pets, crystals and
    spawned-only enemies, which appear in no map table -- so they have no world
    in the data, and inventing one from the shape of their ids would be a guess
    that reads as a fact.
    """
    rows = data.get(key_of("MonsterMapRepo"), {})
    if not isinstance(rows, dict):
        return {}
    return {
        row["displayName"]: row["world"]
        for row in rows.values()
        if isinstance(row, dict) and row.get("displayName") and row.get("world")
    }


def _item_type(items: Any, internal_name: str) -> str:
    """The item's own ``Type`` -- ``Helmet``, ``Monster Drop``, ``Boost Food``.

    The item's own type field is the category where it has one: 2,458 items carry
    it, already title-cased and already the words a player would use, so `Item/`
    becomes a hundred-odd readable folders instead of 2,119 files in one.

    Empty where the item has none, and the picture then sits in `Item/` itself.
    Inventing a folder for it would be a claim the data does not make.
    """
    if not isinstance(items, dict):
        return ""
    row = items.get(internal_name)
    if not isinstance(row, dict):
        return ""
    kind = row.get("Type")
    return kind.strip() if isinstance(kind, str) else ""


def _row_category(
    data: dict[str, Any], category: str, binding: Any, row: dict[str, Any]
) -> str:
    """The bound row's own category, where the archived export can reach it.

    Empty whenever anything is missing -- an offset binding, an index past the
    end of the table, a repository whose rows carry no category. Empty means the
    picture is filed under the repository alone, which is a true statement about
    it; a guessed subfolder would not be.
    """
    index = row.get("index")
    if not binding.key or index is None:
        return ""
    rows = data.get(f"{category}/{binding.repo}")
    if not isinstance(rows, dict):
        return ""
    target = rows.get(binding.key.format(index=index))
    if not isinstance(target, dict):
        return ""
    within = target.get("category")
    return within.strip() if isinstance(within, str) else ""


def _category_of(repo: str, by_name: Any) -> str:
    """The export folder of a repository named in a family binding.

    Falls back to `General` for a binding naming a repository that no longer
    exists. That is a real state -- a binding outlives a rename -- and it is
    already reported by the loader; failing the whole image export over it would
    lose 17,440 pictures to one stale line of TOML.
    """
    from idleonwikibot.repos.places import folder_of

    try:
        return folder_of(by_name(repo))
    except (KeyError, ValueError):
        return "General"
