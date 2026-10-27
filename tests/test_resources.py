"""Stencyl's resource table, and the one thing about it that can go quietly wrong.

A sheet is tied to its animation by the animation's own id, and the whole risk
is that the tie is silent when it is wrong: every name is a real monster's,
every sheet has one, and no count moves. So the subject here is not whether a
name is read correctly -- it is whether the id can be checked against something
outside the table.

It can, and that is what makes this route safe where counting was not: **the
record states the size of the picture the animation is drawn on**, so the file
the id names either is that size or the id is wrong. The check runs against the
archive because the table is packed inside a capture's ``default.pak``, and it
skips where the machine holds no capture -- the archive is not in the repository
and never can be.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.extract.images import png_dimensions, unpack
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.manifest import read_manifest
from idleonwikibot.core.extract.mbs_resources import (
    Catalogue,
    read_catalogue,
)
from idleonwikibot.core.extract.mbs_types import read_typedefs
from idleonwikibot.core.extract.pak import Pak, resource_table
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact

RESOURCE_TABLE = "assets/data/resources.mbs"


@pytest.fixture(scope="session")
def capture() -> tuple[Catalogue, Pak, dict[str, object]]:
    """The newest capture's resource table, its blob, and its shipped files.

    Session-scoped: reading it means parsing a 25 MB bundle for the type
    declarations, and every check here wants the same answer.
    """
    archive = Archive()
    # Build order, not capture order: the sweep captured 2021's builds last.
    for entry in reversed(archive.in_build_order()):
        try:
            source = archive.read_bundle(entry.sha256)
            pak = Pak(
                data=archive.pak_path(entry.sha256).read_bytes(), origin=entry.label
            )
        except (MissingArtefact, OSError):
            continue
        assets = read_manifest(source)
        if not pak.matches(assets):
            continue
        catalogue = read_catalogue(
            resource_table(assets, pak), read_typedefs(parse(source))
        )
        by_stem = {
            one.id.rsplit("/", 1)[-1].rsplit(".", 1)[0]: one
            for one in assets
            if one.id.endswith(".png")
        }
        return catalogue, pak, dict(by_stem)
    pytest.skip("no capture on this machine holds a resource table and its blob")


@pytest.mark.archive
class TestAnAnimationIsTiedToItsFileByItsOwnId:
    def test_every_animation_is_the_size_its_own_file_is(
        self, capture: tuple[Catalogue, Pak, dict[str, object]]
    ) -> None:
        # The check the id rule rests on, and the reason `aligned` is gone: an
        # id that named the wrong file would name a picture of another size,
        # and 855 of 855 agreeing is not something a shifted list can do.
        catalogue, pak, by_stem = capture
        wrong = []
        for sprite in catalogue.sprites.values():
            for one in sprite.animations:
                asset = by_stem.get(f"sprite-{sprite.id}-{one.id}")
                if asset is None:
                    continue
                size = png_dimensions(unpack(pak.read(asset)))  # type: ignore[arg-type]
                if size != (one.width, one.height):
                    wrong.append(
                        (sprite.id, one.id, one.name, size, (one.width, one.height))
                    )
        assert not wrong, (
            f"{len(wrong)} animations name a file that is not the size the record "
            f"gives them, so the id does not name that file: {wrong[:5]}"
        )

    def test_the_check_reaches_the_animations_rather_than_skipping_them(
        self, capture: tuple[Catalogue, Pak, dict[str, object]]
    ) -> None:
        # A rule that looked its subject up by key and found nothing would pass
        # the check above by checking nothing at all, which is the failure mode
        # of every test of this shape.
        catalogue, _pak, by_stem = capture
        placed = sum(
            1
            for sprite in catalogue.sprites.values()
            for one in sprite.animations
            if f"sprite-{sprite.id}-{one.id}" in by_stem
        )
        assert placed > 800, f"only {placed} animations reached a shipped file"

    def test_a_file_no_animation_claims_is_left_alone(
        self, capture: tuple[Catalogue, Pak, dict[str, object]]
    ) -> None:
        # Spare art. Counting would hand each of these its neighbour's name and
        # slide every later name along by one; the id simply does not reach
        # them, so the number is small and stays small.
        catalogue, _pak, by_stem = capture
        claimed = {
            f"sprite-{sprite.id}-{one.id}"
            for sprite in catalogue.sprites.values()
            for one in sprite.animations
        }
        shipped = {
            stem
            for stem in by_stem
            if stem.startswith("sprite-") and stem.count("-") == 2
        }
        assert len(shipped - claimed) < 20, sorted(shipped - claimed)


@pytest.mark.archive
class TestTheTableAccountsForItself:
    def test_every_record_is_listed_whatever_kind_it_is(
        self, capture: tuple[Catalogue, Pak, dict[str, object]]
    ) -> None:
        # The section is written from `entries`, so a kind left out of it would
        # be a row missing from `_resources.json` with nothing saying so.
        catalogue, _pak, _by_stem = capture
        listed = {one.id for one in catalogue.entries}
        for shaped in (catalogue.sprites, catalogue.actor_types, catalogue.backgrounds):
            assert set(shaped) <= listed
        assert len(listed) == len(catalogue.entries)
        assert len({one.type for one in catalogue.entries}) > 1

    def test_a_type_keeps_one_typecode_across_the_table(
        self, capture: tuple[Catalogue, Pak, dict[str, object]]
    ) -> None:
        # `_resources.json` carries both, and `asset_repo` falls back to the
        # code for a section written before the name. That fallback is only
        # sound while the two agree within a build.
        catalogue, _pak, _by_stem = capture
        codes: dict[str, set[int]] = {}
        for one in catalogue.entries:
            codes.setdefault(one.type, set()).add(one.code)
        assert all(len(seen) == 1 for seen in codes.values()), codes
