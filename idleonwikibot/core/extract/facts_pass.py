"""The facts held in logic rather than in a table, written beside the sections.

A section rather than a tool's output for the reason the save-key table is one:
these are facts about a particular build that a patch can change, and a change
should reach the patch report with everything else. Deriving them on demand
from the installed game would answer for whatever Steam last overwrote.
"""

from __future__ import annotations

import json
from pathlib import Path

from tree_sitter import Tree

from idleonwikibot.core.extract.alchemy_bubble_fills import ALCHEMY_BUBBLE_FILLS
from idleonwikibot.core.extract.alchemy_rules import ALCHEMY_RULES
from idleonwikibot.core.extract.alchemy_shop_rewards import ALCHEMY_SHOP_REWARDS
from idleonwikibot.core.extract.amp_debuffs import AMP_DEBUFFS
from idleonwikibot.core.extract.anvil_points import ANVIL_POINT_COSTS
from idleonwikibot.core.extract.anvil_recipe_unlocks import ANVIL_RECIPE_UNLOCKS
from idleonwikibot.core.extract.arcade_ball import ARCADE_BALL
from idleonwikibot.core.extract.arcade_grants import ARCADE_GRANTS
from idleonwikibot.core.extract.armory_fills import ARMORY_FILLS
from idleonwikibot.core.extract.atom_rules import ATOM_RULES
from idleonwikibot.core.extract.basic_cog_roll import BASIC_COG_ROLL
from idleonwikibot.core.extract.beanstalk_bonus import BEANSTALK_BONUS
from idleonwikibot.core.extract.birthday_card import BIRTHDAY_CARD
from idleonwikibot.core.extract.boost_cog_roll import BOOST_COG_ROLL
from idleonwikibot.core.extract.boss_rules import BOSS_RULES
from idleonwikibot.core.extract.bravery_overflow_name import BRAVERY_OVERFLOW_NAME
from idleonwikibot.core.extract.breeding_upgrades import BREEDING_UPGRADES
from idleonwikibot.core.extract.bubba_fills import BUBBA_FILLS
from idleonwikibot.core.extract.button_bonuses import BUTTON_BONUSES
from idleonwikibot.core.extract.card_packs import CARD_PACKS
from idleonwikibot.core.extract.clamworks_class_exp import CLAMWORKS_CLASS_EXP
from idleonwikibot.core.extract.clamworks_names import CLAMWORKS_NAMES
from idleonwikibot.core.extract.class_drops import CLASS_DROPS
from idleonwikibot.core.extract.cog_areas import COG_BOOST_AREAS
from idleonwikibot.core.extract.colosseum_chests import COLOSSEUM_CHESTS
from idleonwikibot.core.extract.companion_food import COMPANION_FOOD
from idleonwikibot.core.extract.companion_legacy_odds import COMPANION_LEGACY_ODDS
from idleonwikibot.core.extract.companion_odds import COMPANION_ODDS
from idleonwikibot.core.extract.compass_fills import COMPASS_FILLS
from idleonwikibot.core.extract.cooking_spices import COOKING_SPICES
from idleonwikibot.core.extract.coral_fills import CORAL_FILLS
from idleonwikibot.core.extract.coral_rules import CORAL_RULES
from idleonwikibot.core.extract.coral_unlocks import CORAL_UNLOCKS
from idleonwikibot.core.extract.crop_rules import CROP_RULES
from idleonwikibot.core.extract.crossover_rewards import CROSSOVER_REWARDS
from idleonwikibot.core.extract.daily_dig import DAILY_DIG
from idleonwikibot.core.extract.darts_rules import DARTS_RULES
from idleonwikibot.core.extract.dialogue import DIALOGUE_LINES
from idleonwikibot.core.extract.divinity_blessings import DIVINITY_BLESSINGS
from idleonwikibot.core.extract.dungeon_kills import DUNGEON_KILLS
from idleonwikibot.core.extract.dungeon_passive_caps import DUNGEON_PASSIVE_CAPS
from idleonwikibot.core.extract.dungeon_ranks import DUNGEON_RANKS
from idleonwikibot.core.extract.early_output import is_early, normalise
from idleonwikibot.core.extract.enemy_rules import ENEMY_RULES
from idleonwikibot.core.extract.event_box_drop import EVENT_BOX_DROP
from idleonwikibot.core.extract.event_boxes import EVENT_BOXES
from idleonwikibot.core.extract.event_minigames import EVENT_SCREEN
from idleonwikibot.core.extract.event_state import EVENT_NAMES, EVENT_STATUS, JACKPOT_PITY
from idleonwikibot.core.extract.facts import Fact, read_facts
from idleonwikibot.core.extract.farming_rules import FARMING_RULES
from idleonwikibot.core.extract.flag_board import FLAG_BOARD
from idleonwikibot.core.extract.forge_card_drop import FORGE_CARD_DROP
from idleonwikibot.core.extract.fountain_fills import FOUNTAIN_FILLS
from idleonwikibot.core.extract.frog_cauldron import FROG_CAULDRON
from idleonwikibot.core.extract.gallery_bonuses import GALLERY_BONUSES
from idleonwikibot.core.extract.gaming_layout import GAMING_LAYOUT
from idleonwikibot.core.extract.gaming_pictures import SEASHELL_PICTURES
from idleonwikibot.core.extract.guild_bonus_screen import GUILD_BONUS_SCREEN
from idleonwikibot.core.extract.guild_giftbox import GUILD_GIFTBOX
from idleonwikibot.core.extract.island_expeditions import ISLAND_EXPEDITIONS
from idleonwikibot.core.extract.item_uses import ITEM_USES
from idleonwikibot.core.extract.jade_emporium_prices import JADE_EMPORIUM_PRICES
from idleonwikibot.core.extract.jar_collectible_pages import JAR_COLLECTIBLE_PAGES
from idleonwikibot.core.extract.jelly_rules import JELLY_RULES
from idleonwikibot.core.extract.jelly_screen import JELLY_SCREEN
from idleonwikibot.core.extract.jelly_upgrade_fills import JELLY_UPGRADE_FILLS
from idleonwikibot.core.extract.jewel_cog_roll import JEWEL_COG_ROLL
from idleonwikibot.core.extract.jewel_rules import JEWEL_RULES
from idleonwikibot.core.extract.justice_endings import JUSTICE_ENDINGS
from idleonwikibot.core.extract.killroy_room_rules import KILLROY_ROOM
from idleonwikibot.core.extract.killroy_shop_rules import KILLROY_SHOP
from idleonwikibot.core.extract.lab_board import LAB_BOARD
from idleonwikibot.core.extract.lamp_wish_costs import LAMP_WISH_COSTS
from idleonwikibot.core.extract.language_fonts import LANGUAGE_FONTS
from idleonwikibot.core.extract.legend_talent_fills import LEGEND_TALENT_FILLS
from idleonwikibot.core.extract.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.lore_page_read import LORE_PAGE_READ
from idleonwikibot.core.extract.master_class_tasks import MASTER_CLASS_TASKS
from idleonwikibot.core.extract.mega_rewards import MEGA_REWARDS
from idleonwikibot.core.extract.minehead_rules import MINEHEAD_RULES
from idleonwikibot.core.extract.minehead_upgrade_fills import MINEHEAD_UPGRADE_FILLS
from idleonwikibot.core.extract.minigame_upgrades import MINIGAME_UPGRADES
from idleonwikibot.core.extract.monument_reward_waves import MONUMENT_REWARD_WAVES
from idleonwikibot.core.extract.msa_bonuses import MSA_BONUSES
from idleonwikibot.core.extract.obol_reroll import OBOL_REROLL
from idleonwikibot.core.extract.obol_rules import OBOL_RULES
from idleonwikibot.core.extract.orion_fills import ORION_FILLS
from idleonwikibot.core.extract.orion_poppy_bonuses import ORION_POPPY_BONUSES
from idleonwikibot.core.extract.palette_rules import PALETTE_RULES
from idleonwikibot.core.extract.pet_arena_rules import PET_ARENA_RULES
from idleonwikibot.core.extract.post_office_rewards import POST_OFFICE_REWARDS
from idleonwikibot.core.extract.posty_notes import POSTY_NOTES
from idleonwikibot.core.extract.recipe_rules import RECIPE_RULES
from idleonwikibot.core.extract.refinery_unlocks import REFINERY_UNLOCKS
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.core.extract.research_grid_fills import RESEARCH_GRID_FILLS
from idleonwikibot.core.extract.ribbon_rules import RIBBON_RULES
from idleonwikibot.core.extract.rift_screen import RIFT_SCREEN
from idleonwikibot.core.extract.royal_guardian_rules import (
    ORBLET_MARKET_RULES,
    ROYAL_GUARDIAN_RULES,
)
from idleonwikibot.core.extract.royal_guardian_screens import (
    COMMAND_RANK_ORDER,
    ORBLET_GLORIFICATION,
    ROYAL_STATUES,
)
from idleonwikibot.core.extract.scene_monsters import SCENE_MONSTERS, SCENE_PICTURES
from idleonwikibot.core.extract.scene_portals import SCENE_PORTALS
from idleonwikibot.core.extract.skill_mastery import SKILL_MASTERY
from idleonwikibot.core.extract.snail_ranks import SNAIL_RANKS
from idleonwikibot.core.extract.sneaking_charm_rule import SNEAKING_CHARM_RULE
from idleonwikibot.core.extract.sneaking_mastery_loot import SNEAKING_MASTERY_LOOT
from idleonwikibot.core.extract.sneaking_mastery_scaling import SNEAKING_MASTERY_SCALING
from idleonwikibot.core.extract.spelunking_auto_mode import SPELUNKING_AUTO_MODE
from idleonwikibot.core.extract.star_sign_keys import STAR_SIGN_KEYS
from idleonwikibot.core.extract.stat_formulas import STAT_FORMULAS
from idleonwikibot.core.extract.sticker_depot import STICKER_DEPOT
from idleonwikibot.core.extract.summoning_discounts import SUMMONING_DISCOUNTS
from idleonwikibot.core.extract.summoning_stones import SUMMONING_STONES
from idleonwikibot.core.extract.sushi_upgrade_fills import SUSHI_UPGRADE_FILLS
from idleonwikibot.core.extract.table_rules import TABLE_RULES
from idleonwikibot.core.extract.tempest_drops import TEMPEST_DROPS
from idleonwikibot.core.extract.tesseract_rules import TESSERACT_RULES
from idleonwikibot.core.extract.tier_chains import TIER_CHAINS
from idleonwikibot.core.extract.tiny_cog_bonus import TINY_COG_BONUS
from idleonwikibot.core.extract.tiny_cog_roll import TINY_COG_ROLL
from idleonwikibot.core.extract.tome_rules import TOME_RULES
from idleonwikibot.core.extract.upgrade_vault_rules import UPGRADE_VAULT_RULES
from idleonwikibot.core.extract.weekly_shop_picks import WEEKLY_SHOP_PICKS
from idleonwikibot.core.extract.weekly_trophies import WEEKLY_TROPHIES
from idleonwikibot.core.extract.windwalker_rules import WINDWALKER_RULES
from idleonwikibot.core.extract.worship_enemies import WORSHIP_ENEMIES
from idleonwikibot.core.extract.zenith_market_cost import ZENITH_MARKET_COST

#: Where the records go, beside the game's own sections.
FACTS_SECTION = "_customblocks"

#: Every fact the game keeps in its code rather than in a table. One entry per
#: named record.
FACTS: tuple[Fact, ...] = (
    COMPANION_ODDS,
    COMPANION_LEGACY_ODDS,
    ANVIL_POINT_COSTS,
    COG_BOOST_AREAS,
    CORAL_UNLOCKS,
    SKILL_MASTERY,
    DIALOGUE_LINES,
    CARD_PACKS,
    DUNGEON_KILLS,
    EVENT_BOXES,
    EVENT_SCREEN,
    EVENT_STATUS,
    EVENT_NAMES,
    JACKPOT_PITY,
    EVENT_BOX_DROP,
    ITEM_USES,
    CROSSOVER_REWARDS,
    DAILY_DIG,
    SNEAKING_MASTERY_LOOT,
    SNEAKING_MASTERY_SCALING,
    JADE_EMPORIUM_PRICES,
    SUMMONING_STONES,
    MEGA_REWARDS,
    ORION_POPPY_BONUSES,
    UPGRADE_VAULT_RULES,
    TESSERACT_RULES,
    CORAL_RULES,
    POSTY_NOTES,
    SNEAKING_CHARM_RULE,
    FARMING_RULES,
    MINEHEAD_RULES,
    ORION_FILLS,
    BUBBA_FILLS,
    SUMMONING_DISCOUNTS,
    ALCHEMY_RULES,
    ALCHEMY_SHOP_REWARDS,
    LEVEL_UP_GIFT,
    ZENITH_MARKET_COST,
    CLAMWORKS_CLASS_EXP,
    WINDWALKER_RULES,
    TEMPEST_DROPS,
    JELLY_RULES,
    JELLY_SCREEN,
    ENEMY_RULES,
    CLASS_DROPS,
    KILLROY_SHOP,
    KILLROY_ROOM,
    LORE_PAGE_READ,
    *TABLE_RULES,
    SUSHI_UPGRADE_FILLS,
    ALCHEMY_BUBBLE_FILLS,
    COMPASS_FILLS,
    JELLY_UPGRADE_FILLS,
    MINEHEAD_UPGRADE_FILLS,
    LEGEND_TALENT_FILLS,
    FOUNTAIN_FILLS,
    GUILD_BONUS_SCREEN,
    JUSTICE_ENDINGS,
    JAR_COLLECTIBLE_PAGES,
    LAMP_WISH_COSTS,
    BRAVERY_OVERFLOW_NAME,
    MONUMENT_REWARD_WAVES,
    AMP_DEBUFFS,
    BASIC_COG_ROLL,
    SCENE_MONSTERS,
    SCENE_PICTURES,
    *TIER_CHAINS,
    SNAIL_RANKS,
    ISLAND_EXPEDITIONS,
    MINIGAME_UPGRADES,
    FROG_CAULDRON,
    COMPANION_FOOD,
    GALLERY_BONUSES,
    MSA_BONUSES,
    MASTER_CLASS_TASKS,
    OBOL_RULES,
    PET_ARENA_RULES,
    BUTTON_BONUSES,
    POST_OFFICE_REWARDS,
    COLOSSEUM_CHESTS,
    CLAMWORKS_NAMES,
    LANGUAGE_FONTS,
    CORAL_FILLS,
    ARCADE_GRANTS,
    ARCADE_BALL,
    GUILD_GIFTBOX,
    BIRTHDAY_CARD,
    ROYAL_GUARDIAN_RULES,
    ORBLET_MARKET_RULES,
    ROYAL_STATUES,
    ORBLET_GLORIFICATION,
    COMMAND_RANK_ORDER,
    DARTS_RULES,
    WEEKLY_SHOP_PICKS,
    WEEKLY_TROPHIES,
    ATOM_RULES,
    FLAG_BOARD,
    WORSHIP_ENEMIES,
    TINY_COG_ROLL,
    JEWEL_COG_ROLL,
    BOOST_COG_ROLL,
    REFINERY_UNLOCKS,
    SEASHELL_PICTURES,
    TINY_COG_BONUS,
    BEANSTALK_BONUS,
    ANVIL_RECIPE_UNLOCKS,
    OBOL_REROLL,
    RIFT_SCREEN,
    JEWEL_RULES,
    LAB_BOARD,
    SCENE_PORTALS,
    TOME_RULES,
    BOSS_RULES,
    FORGE_CARD_DROP,
    SPELUNKING_AUTO_MODE,
    ARMORY_FILLS,
    CROP_RULES,
    STICKER_DEPOT,
    RESEARCH_GRID_FILLS,
    RIBBON_RULES,
    RECIPE_RULES,
    COOKING_SPICES,
    BREEDING_UPGRADES,
    GAMING_LAYOUT,
    DUNGEON_RANKS,
    DUNGEON_PASSIVE_CAPS,
    DIVINITY_BLESSINGS,
    PALETTE_RULES,
    STAT_FORMULAS,
    STAR_SIGN_KEYS,
)


def facts_pass(
    tree: Tree, source: bytes, destination: Path, indent: int
) -> list[SectionResult]:
    """Write the logic-held facts for one bundle.

    A fact that cannot be read is recorded as failed **by name** and the others
    are still written: one relocated constant should cost that constant, not
    the rest.

    A build of the game's earlier compiler is read through
    :func:`~core.extract.early_output.normalise`, which rewrites its forms into
    the ones the facts are written for; ``tree`` is then not used.
    """
    if is_early(source):
        source = normalise(source)
        tree = parse(source)
    seconds: dict[str, float] = {}
    records, refused = read_facts(tree, source, FACTS, seconds)
    results = [
        SectionResult(
            name=f"{FACTS_SECTION}.{name}",
            owner="CustomBlocks",
            module=None,
            offset=0,
            status="failed",
            error=why,
        )
        for name, why in sorted(refused.items())
    ]
    result = SectionResult(
        name=FACTS_SECTION,
        owner="CustomBlocks",
        module=None,
        offset=0,
        status="extracted" if records else "failed",
        fact_seconds=seconds,
    )
    if not records:
        result.error = "no fact could be read from any customBlock"
        return [result, *results]

    (destination / f"{FACTS_SECTION}.json").write_text(
        json.dumps(records, indent=indent, ensure_ascii=False), encoding="utf-8"
    )
    result.entries = len(records)
    return [result, *results]
