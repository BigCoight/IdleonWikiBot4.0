"""Each place's index lists every repository at that place, and only those: written by `library`."""

from __future__ import annotations

from idleonwikibot.repos._core.place_index import REPOS_ROOT, index_texts
from idleonwikibot.views.place_index import VIEWS_ROOT, view_index_texts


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
    from idleonwikibot.repos.world_5.the_caverns.the_lamp.lamp_wishes import (
        LampWishRepo,
    )

    assert caverns.LampWishRepo is LampWishRepo


def test_every_views_index_is_up_to_date_and_none_is_stray() -> None:
    texts = view_index_texts()
    stale = [str(path.relative_to(VIEWS_ROOT)) for path, text in texts.items()
             if not path.is_file() or path.read_text(encoding="utf-8") != text]
    stray = [str(path.relative_to(VIEWS_ROOT)) for path in VIEWS_ROOT.rglob("index.py") if path not in texts]
    assert not stale and not stray, f"run `python -m idleonwikibot library`: stale {stale}, stray {stray}"


def test_a_views_index_holds_each_view_and_the_rows_it_holds() -> None:
    from idleonwikibot.views.plumbing.bonus_index import index as bonus_views
    from idleonwikibot.views.plumbing.bonus_index.bonus_display import (
        StatGroup,
        StatListing,
    )

    assert bonus_views.StatListing is StatListing
    assert bonus_views.StatGroup is StatGroup
