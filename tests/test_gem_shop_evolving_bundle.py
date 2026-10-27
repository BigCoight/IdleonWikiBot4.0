"""What `EvolvingBundles` rows mean."""

from __future__ import annotations

import json
from pathlib import Path

from idleonwikibot.repos._core.version import Version
from idleonwikibot.repos.account.gem_shop.gem_shop_evolving_bundle_repo import (
    GemShopEvolvingBundleRepo,
)

#: Row 0 of the real section, verbatim.
ROW = [["52", "2500", "800", "7", "bin_a", "JELLY_JOY_PACK:"]]


def test_row_0_reads_as_labelled(tmp_path: Path) -> None:
    directory = tmp_path / "1.00"
    directory.mkdir(parents=True)
    (directory / "EvolvingBundles.json").write_text(json.dumps(ROW), encoding="utf-8")

    rows = GemShopEvolvingBundleRepo.load(Version("1.00", tmp_path)).as_list

    assert len(rows) == 1
    row = rows[0]
    assert row.shop_item == 52
    assert row.lower_number == 2500
    assert row.upper_number == 800
    assert row.price_dollars == 7
    assert row.code == "bin_a"
    assert row.name.raw == "JELLY_JOY_PACK:"
