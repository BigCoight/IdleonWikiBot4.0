"""The rows of ``overrides/wiki/vendor_pictures``, typed."""

from __future__ import annotations

from typing import ClassVar

from idleonwikibot.models._core.override_row import OverrideFile, OverrideRow


class VendorPicturesShop(OverrideRow):
    """A row of ``[[shop]]``: a shop by its name, and the wiki's file of its vendor."""

    shop: str
    file: str


class VendorPicturesFile(OverrideFile):
    """``overrides/wiki/vendor_pictures``."""

    stem: ClassVar[str] = "vendor_pictures"

    shop: list[VendorPicturesShop] = []

    def file_of(self, shop: str) -> str:
        """The wiki's file of a shop's vendor.

        Raises:
            LookupError: Naming the shop, where the file has no row for it: a shop the wiki has not pictured.
        """
        found = next((one.file for one in self.shop if one.shop == shop), None)
        if found is None:
            raise LookupError(f"vendor_pictures.toml has no row for the shop {shop!r}")
        return found
