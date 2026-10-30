"""Each place's index lists every repository at that place, and only those: written by `library`."""

from __future__ import annotations

from idleonwikibot.repos._core.place_index import REPOS_ROOT, index_texts


def test_every_index_is_up_to_date() -> None:
    stale = [str(path.relative_to(REPOS_ROOT)) for path, text in index_texts().items()
             if not path.is_file() or path.read_text(encoding="utf-8") != text]
    assert not stale, f"run `python -m idleonwikibot library`: {stale}"


def test_no_index_is_left_without_a_place() -> None:
    written = set(index_texts())
    stray = [str(path.relative_to(REPOS_ROOT)) for path in REPOS_ROOT.rglob("index.py") if path not in written]
    assert not stray, f"no repository is placed at these indexes' systems: {stray}"


def test_an_index_holds_each_repository_at_its_place() -> None:
    from idleonwikibot.repos.world_5.the_caverns import index as caverns
    from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wish_repo import (
        LampWishRepo,
    )

    assert caverns.LampWishRepo is LampWishRepo
