"""``Module:Vendors/data.json``: what each shop sells, for how much, and how many a day, slot by slot
(`VendorSlotRepo`), with the wiki's picture of the shop's vendor; ``Module:Vendors`` lays it out, a picker of
the shops' vendors and a section per shop."""

from __future__ import annotations

from idleonwikibot.core.wiki import declare as d
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.models.overrides.wiki.vendor_pictures import VendorPicturesFile
from idleonwikibot.repos._core.overrides.files import override_file
from idleonwikibot.repos.items.vendors import index as vendors


class VendorPictured(d.Shown[vendors.VendorSlot]):
    """A slot with the wiki's file of its shop's vendor (``vendor_pictures.toml``)."""

    vendor_file: str

    @classmethod
    def of(cls, one: vendors.VendorSlot, source: Source, **given: object) -> VendorPictured:
        return super().of(one, source, vendor_file=override_file(VendorPicturesFile).file_of(one.shop))


class Vendors(d.Subject):
    """Each shop's stock: a row per item in the shop's order."""

    place = d.Place("Vendors")

    shop = d.Table(vendors.VendorSlotRepo, key="slot", row=VendorPictured, notes=False, pictures=("vendor_file",),
                   names={"vendor_file": "vendor_file"})
