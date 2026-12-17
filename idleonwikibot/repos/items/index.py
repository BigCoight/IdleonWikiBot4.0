"""Every repository at Items and its row model, for a subject's one import. Written by ``library``; a test fails when it is out of date."""

from __future__ import annotations

from idleonwikibot.models._core.bonus_map import BonusMap as BonusMap
from idleonwikibot.models.items.base_item import BaseItem as BaseItem
from idleonwikibot.models.items.carry_capacity_bag import (
    CarryCapacityBag as CarryCapacityBag,
)
from idleonwikibot.models.items.det_drops import DetDrops as DetDrops
from idleonwikibot.models.items.equip_slot import EquipSlot as EquipSlot
from idleonwikibot.models.items.item import Item as Item
from idleonwikibot.models.items.item_blocks import CardEntry as CardEntry
from idleonwikibot.models.items.item_blocks import GoldenFoodEntry as GoldenFoodEntry
from idleonwikibot.models.items.item_blocks import ItemSetEntry as ItemSetEntry
from idleonwikibot.models.items.item_blocks import StampEntry as StampEntry
from idleonwikibot.models.items.item_blocks import StatueEntry as StatueEntry
from idleonwikibot.models.items.item_blocks import ToolkitEntry as ToolkitEntry
from idleonwikibot.models.items.item_blocks import TrapBoxTier as TrapBoxTier
from idleonwikibot.models.items.item_code_grant import ItemCodeGrants as ItemCodeGrants
from idleonwikibot.models.items.item_coupon import ItemCoupon as ItemCoupon
from idleonwikibot.models.items.item_detail import ItemDetail as ItemDetail
from idleonwikibot.models.items.item_entry import ItemEntry as ItemEntry
from idleonwikibot.models.items.item_equip_note import ItemEquipNote as ItemEquipNote
from idleonwikibot.models.items.item_source import ItemSources as ItemSources
from idleonwikibot.models.items.item_source_entry import (
    ItemSourceEntry as ItemSourceEntry,
)
from idleonwikibot.models.items.item_use_outcome import ItemUseOutcome as ItemUseOutcome
from idleonwikibot.models.items.skeleton_key_prize import (
    SkeletonKeyPrize as SkeletonKeyPrize,
)
from idleonwikibot.models.items.storage_order import StorageOrder as StorageOrder
from idleonwikibot.models.items.timely_source import TimelySource as TimelySource
from idleonwikibot.models.items.uses import ItemUseEntry as ItemUseEntry
from idleonwikibot.models.items.uses import ItemUses as ItemUses
from idleonwikibot.models.items.weapon_sheet import AttackFrames as AttackFrames
from idleonwikibot.models.items.weapon_sheet import WeaponTypeFrame as WeaponTypeFrame
from idleonwikibot.models.items.worn_item import WornItem as WornItem
from idleonwikibot.repos.items.attack_frames_repo import (
    AttackFramesRepo as AttackFramesRepo,
)
from idleonwikibot.repos.items.carry_capacity_repo import (
    CarryCapacityRepo as CarryCapacityRepo,
)
from idleonwikibot.repos.items.det_drops_repo import DetDropsRepo as DetDropsRepo
from idleonwikibot.repos.items.equip_slot_repo import EquipSlotRepo as EquipSlotRepo
from idleonwikibot.repos.items.etc_bonus_repo import EtcBonusRepo as EtcBonusRepo
from idleonwikibot.repos.items.item_block_repos import CardEntryRepo as CardEntryRepo
from idleonwikibot.repos.items.item_block_repos import (
    GoldenFoodEntryRepo as GoldenFoodEntryRepo,
)
from idleonwikibot.repos.items.item_block_repos import (
    ItemSetEntryRepo as ItemSetEntryRepo,
)
from idleonwikibot.repos.items.item_block_repos import StampEntryRepo as StampEntryRepo
from idleonwikibot.repos.items.item_block_repos import StatueEntryRepo as StatueEntryRepo
from idleonwikibot.repos.items.item_block_repos import (
    ToolkitEntryRepo as ToolkitEntryRepo,
)
from idleonwikibot.repos.items.item_block_repos import TrapBoxTierRepo as TrapBoxTierRepo
from idleonwikibot.repos.items.item_code_grant_repo import (
    ItemCodeGrantRepo as ItemCodeGrantRepo,
)
from idleonwikibot.repos.items.item_coupon_repo import ItemCouponRepo as ItemCouponRepo
from idleonwikibot.repos.items.item_detail_repo import ItemDetailRepo as ItemDetailRepo
from idleonwikibot.repos.items.item_entry_repo import ItemEntryRepo as ItemEntryRepo
from idleonwikibot.repos.items.item_equip_note_repo import (
    ItemEquipNoteRepo as ItemEquipNoteRepo,
)
from idleonwikibot.repos.items.item_repo import ItemRepo as ItemRepo
from idleonwikibot.repos.items.item_source_entry_repo import (
    ItemSourceEntryRepo as ItemSourceEntryRepo,
)
from idleonwikibot.repos.items.item_source_repo import ItemSourceRepo as ItemSourceRepo
from idleonwikibot.repos.items.item_usage_repo import ItemUsageRepo as ItemUsageRepo
from idleonwikibot.repos.items.item_use_entry_repo import (
    ItemUseEntryRepo as ItemUseEntryRepo,
)
from idleonwikibot.repos.items.item_use_outcome_repo import (
    ItemUseOutcomeRepo as ItemUseOutcomeRepo,
)
from idleonwikibot.repos.items.skeleton_key_prize_repo import (
    SkeletonKeyPrizeRepo as SkeletonKeyPrizeRepo,
)
from idleonwikibot.repos.items.specific_item_repo import (
    SpecificItemRepo as SpecificItemRepo,
)
from idleonwikibot.repos.items.storage_order_repo import (
    StorageOrderRepo as StorageOrderRepo,
)
from idleonwikibot.repos.items.timely_source_repo import (
    TimelySourceRepo as TimelySourceRepo,
)
from idleonwikibot.repos.items.weapon_type_frame_repo import (
    WeaponTypeFrameRepo as WeaponTypeFrameRepo,
)
from idleonwikibot.repos.items.worn_item_repo import WornItemRepo as WornItemRepo
