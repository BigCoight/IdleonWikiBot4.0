"""Every repository at Vendors and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models.items.vendors.shop_task_purchase import (
    ShopTaskPurchase as ShopTaskPurchase,
)
from idleonwikibot.models.items.vendors.vendor import Vendor as Vendor
from idleonwikibot.models.items.vendors.vendor_price import VendorPrice as VendorPrice
from idleonwikibot.models.items.vendors.vendor_slot import VendorSlot as VendorSlot
from idleonwikibot.repos.items.vendors.shop_task_purchase_facts import (
    ShopTaskPurchaseFacts as ShopTaskPurchaseFacts,
)
from idleonwikibot.repos.items.vendors.vendor_price_facts import (
    VendorPriceFacts as VendorPriceFacts,
)
from idleonwikibot.repos.items.vendors.vendor_repo import VendorRepo as VendorRepo
from idleonwikibot.repos.items.vendors.vendor_slot_repo import (
    VendorSlotRepo as VendorSlotRepo,
)
