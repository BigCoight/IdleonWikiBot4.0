"""The picture manifest and the shop cuts: every wiki file names a picture the export writes."""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools.scenes.animated_crop import cuts
from idleonwikibot.core.wiki.animation_files import manifest
from idleonwikibot.paths import GENERATED_ROOT

EXPORT = GENERATED_ROOT / "exported" / "1.23" / "images"


def test_every_shop_names_a_box_or_the_actors_drawn_alone_and_a_wiki_file() -> None:
    for one in cuts():
        assert one.file, one
        assert (one.box is None) != (not one.alone), one
        if one.box is not None:
            left, top, right, bottom = one.box
            assert left < right and top < bottom, one


def test_no_wiki_file_is_named_twice() -> None:
    files = [one.file for one in cuts()]
    assert len(files) == len(set(files))


@pytest.mark.skipif(not EXPORT.is_dir(), reason="the 1.23 images export is not on this disk")
def test_every_wiki_file_names_a_picture_the_export_wrote() -> None:
    missing = sorted(wiki for wiki, path in manifest("1.23").items() if not path.is_file())
    assert missing == []


@pytest.mark.skipif(not EXPORT.is_dir(), reason="the 1.23 images export is not on this disk")
def test_lore_bosses_stop_at_the_last_tunnel_with_a_boss() -> None:
    from idleonwikibot.core.store.doubled import members

    files = [one.file for one in members(EXPORT, "1.23")]
    assert files[0] == "Spelunking Lore Boss 1.png" and len(files) == 10
    assert "Spelunking Lore Boss 11.png" not in files
