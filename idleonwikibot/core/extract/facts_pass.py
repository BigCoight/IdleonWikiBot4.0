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

from idleonwikibot.core.extract.early_output import is_early, normalise
from idleonwikibot.core.extract.facts import Fact, read_facts
from idleonwikibot.core.extract.locate import parse
from idleonwikibot.core.extract.report import SectionResult
from idleonwikibot.facts.arcade.arcade_ball import ARCADE_BALL
from idleonwikibot.facts.arcade.arcade_grants import ARCADE_GRANTS
from idleonwikibot.facts.dungeons.dungeon_kills import DUNGEON_KILLS
from idleonwikibot.facts.dungeons.dungeon_passive_caps import DUNGEON_PASSIVE_CAPS
from idleonwikibot.facts.dungeons.dungeon_ranks import DUNGEON_RANKS
from idleonwikibot.facts.dungeons.frog_cauldron import FROG_CAULDRON
from idleonwikibot.facts.enemy.boss_rules import BOSS_RULES
from idleonwikibot.facts.enemy.class_drops import CLASS_DROPS
from idleonwikibot.facts.enemy.enemy_rules import ENEMY_RULES
from idleonwikibot.facts.item.anvil_recipe_unlocks import ANVIL_RECIPE_UNLOCKS
from idleonwikibot.facts.item.birthday_card import BIRTHDAY_CARD
from idleonwikibot.facts.misc.card_packs import CARD_PACKS
from idleonwikibot.facts.misc.colosseum_chests import COLOSSEUM_CHESTS
from idleonwikibot.facts.misc.companion_food import COMPANION_FOOD
from idleonwikibot.facts.misc.companion_legacy_odds import COMPANION_LEGACY_ODDS
from idleonwikibot.facts.misc.companion_odds import COMPANION_ODDS
from idleonwikibot.facts.misc.compass_fills import COMPASS_FILLS
from idleonwikibot.facts.misc.crossover_rewards import CROSSOVER_REWARDS
from idleonwikibot.facts.misc.daily_dig import DAILY_DIG
from idleonwikibot.facts.misc.darts_rules import DARTS_RULES
from idleonwikibot.facts.misc.dialogue import DIALOGUE_LINES
from idleonwikibot.facts.misc.event_box_drop import EVENT_BOX_DROP
from idleonwikibot.facts.misc.event_boxes import EVENT_BOXES
from idleonwikibot.facts.misc.event_minigames import EVENT_SCREEN
from idleonwikibot.facts.misc.event_state import EVENT_NAMES, EVENT_STATUS, JACKPOT_PITY
from idleonwikibot.facts.misc.guild_bonus_screen import GUILD_BONUS_SCREEN
from idleonwikibot.facts.misc.item_uses import ITEM_USES
from idleonwikibot.facts.misc.killroy_room_rules import KILLROY_ROOM
from idleonwikibot.facts.misc.killroy_shop_rules import KILLROY_SHOP
from idleonwikibot.facts.misc.language_fonts import LANGUAGE_FONTS
from idleonwikibot.facts.misc.master_class_tasks import MASTER_CLASS_TASKS
from idleonwikibot.facts.misc.minigame_upgrades import MINIGAME_UPGRADES
from idleonwikibot.facts.misc.obol_reroll import OBOL_REROLL
from idleonwikibot.facts.misc.obol_rules import OBOL_RULES
from idleonwikibot.facts.misc.scene_monsters import SCENE_MONSTERS, SCENE_PICTURES
from idleonwikibot.facts.misc.scene_portals import SCENE_PORTALS
from idleonwikibot.facts.misc.star_sign_keys import STAR_SIGN_KEYS
from idleonwikibot.facts.misc.stat_formulas import STAT_FORMULAS
from idleonwikibot.facts.misc.tempest_drops import TEMPEST_DROPS
from idleonwikibot.facts.misc.tesseract_rules import TESSERACT_RULES
from idleonwikibot.facts.misc.tome_rules import TOME_RULES
from idleonwikibot.facts.misc.upgrade_vault_rules import UPGRADE_VAULT_RULES
from idleonwikibot.facts.misc.windwalker_rules import WINDWALKER_RULES
from idleonwikibot.facts.weeklyboss.weekly_shop_picks import WEEKLY_SHOP_PICKS
from idleonwikibot.facts.weeklyboss.weekly_trophies import WEEKLY_TROPHIES
from idleonwikibot.facts.world1.anvil_points import ANVIL_POINT_COSTS
from idleonwikibot.facts.world1.forge_card_drop import FORGE_CARD_DROP
from idleonwikibot.facts.world2.alchemy_bubble_fills import ALCHEMY_BUBBLE_FILLS
from idleonwikibot.facts.world2.alchemy_rules import ALCHEMY_RULES
from idleonwikibot.facts.world2.alchemy_shop_rewards import ALCHEMY_SHOP_REWARDS
from idleonwikibot.facts.world2.island_expeditions import ISLAND_EXPEDITIONS
from idleonwikibot.facts.world2.level_up_gift import LEVEL_UP_GIFT
from idleonwikibot.facts.world2.post_office_rewards import POST_OFFICE_REWARDS
from idleonwikibot.facts.world2.tier_chains import TIER_CHAINS
from idleonwikibot.facts.world3.atom_rules import ATOM_RULES
from idleonwikibot.facts.world3.basic_cog_roll import BASIC_COG_ROLL
from idleonwikibot.facts.world3.boost_cog_roll import BOOST_COG_ROLL
from idleonwikibot.facts.world3.cog_areas import COG_BOOST_AREAS
from idleonwikibot.facts.world3.flag_board import FLAG_BOARD
from idleonwikibot.facts.world3.guild_giftbox import GUILD_GIFTBOX
from idleonwikibot.facts.world3.jewel_cog_roll import JEWEL_COG_ROLL
from idleonwikibot.facts.world3.refinery_unlocks import REFINERY_UNLOCKS
from idleonwikibot.facts.world3.tiny_cog_bonus import TINY_COG_BONUS
from idleonwikibot.facts.world3.tiny_cog_roll import TINY_COG_ROLL
from idleonwikibot.facts.world3.worship_enemies import WORSHIP_ENEMIES
from idleonwikibot.facts.world4.breeding_upgrades import BREEDING_UPGRADES
from idleonwikibot.facts.world4.cooking_spices import COOKING_SPICES
from idleonwikibot.facts.world4.jewel_rules import JEWEL_RULES
from idleonwikibot.facts.world4.lab_board import LAB_BOARD
from idleonwikibot.facts.world4.pet_arena_rules import PET_ARENA_RULES
from idleonwikibot.facts.world4.recipe_rules import RECIPE_RULES
from idleonwikibot.facts.world4.ribbon_rules import RIBBON_RULES
from idleonwikibot.facts.world4.rift_screen import RIFT_SCREEN
from idleonwikibot.facts.world4.skill_mastery import SKILL_MASTERY
from idleonwikibot.facts.world5.divinity_blessings import DIVINITY_BLESSINGS
from idleonwikibot.facts.world5.gaming_layout import GAMING_LAYOUT
from idleonwikibot.facts.world5.gaming_pictures import SEASHELL_PICTURES
from idleonwikibot.facts.world5.hole.amp_debuffs import AMP_DEBUFFS
from idleonwikibot.facts.world5.hole.bravery_overflow_name import BRAVERY_OVERFLOW_NAME
from idleonwikibot.facts.world5.hole.fountain_fills import FOUNTAIN_FILLS
from idleonwikibot.facts.world5.hole.jar_collectible_pages import JAR_COLLECTIBLE_PAGES
from idleonwikibot.facts.world5.hole.justice_endings import JUSTICE_ENDINGS
from idleonwikibot.facts.world5.hole.lamp_wish_costs import LAMP_WISH_COSTS
from idleonwikibot.facts.world5.hole.monument_reward_waves import MONUMENT_REWARD_WAVES
from idleonwikibot.facts.world5.msa_bonuses import MSA_BONUSES
from idleonwikibot.facts.world5.palette_rules import PALETTE_RULES
from idleonwikibot.facts.world5.snail_ranks import SNAIL_RANKS
from idleonwikibot.facts.world6.beanstalk_bonus import BEANSTALK_BONUS
from idleonwikibot.facts.world6.coral_unlocks import CORAL_UNLOCKS
from idleonwikibot.facts.world6.crop_rules import CROP_RULES
from idleonwikibot.facts.world6.farming_rules import FARMING_RULES
from idleonwikibot.facts.world6.jade_emporium_prices import JADE_EMPORIUM_PRICES
from idleonwikibot.facts.world6.sneaking_charm_rule import SNEAKING_CHARM_RULE
from idleonwikibot.facts.world6.sneaking_mastery_loot import SNEAKING_MASTERY_LOOT
from idleonwikibot.facts.world6.sneaking_mastery_scaling import SNEAKING_MASTERY_SCALING
from idleonwikibot.facts.world6.sticker_depot import STICKER_DEPOT
from idleonwikibot.facts.world6.summoning_discounts import SUMMONING_DISCOUNTS
from idleonwikibot.facts.world6.summoning_stones import SUMMONING_STONES
from idleonwikibot.facts.world7.armory_fills import ARMORY_FILLS
from idleonwikibot.facts.world7.bubba_fills import BUBBA_FILLS
from idleonwikibot.facts.world7.button_bonuses import BUTTON_BONUSES
from idleonwikibot.facts.world7.clamworks_class_exp import CLAMWORKS_CLASS_EXP
from idleonwikibot.facts.world7.clamworks_names import CLAMWORKS_NAMES
from idleonwikibot.facts.world7.coral_fills import CORAL_FILLS
from idleonwikibot.facts.world7.coral_rules import CORAL_RULES
from idleonwikibot.facts.world7.gallery_bonuses import GALLERY_BONUSES
from idleonwikibot.facts.world7.jelly_rules import JELLY_RULES
from idleonwikibot.facts.world7.jelly_screen import JELLY_SCREEN
from idleonwikibot.facts.world7.jelly_upgrade_fills import JELLY_UPGRADE_FILLS
from idleonwikibot.facts.world7.legend_talent_fills import LEGEND_TALENT_FILLS
from idleonwikibot.facts.world7.mega_rewards import MEGA_REWARDS
from idleonwikibot.facts.world7.minehead_rules import MINEHEAD_RULES
from idleonwikibot.facts.world7.minehead_upgrade_fills import MINEHEAD_UPGRADE_FILLS
from idleonwikibot.facts.world7.orion_fills import ORION_FILLS
from idleonwikibot.facts.world7.orion_poppy_bonuses import ORION_POPPY_BONUSES
from idleonwikibot.facts.world7.posty_notes import POSTY_NOTES
from idleonwikibot.facts.world7.research_grid_fills import RESEARCH_GRID_FILLS
from idleonwikibot.facts.world7.royal_guardian_rules import (
    ORBLET_MARKET_RULES,
    ROYAL_GUARDIAN_RULES,
)
from idleonwikibot.facts.world7.royal_guardian_screens import (
    COMMAND_RANK_ORDER,
    ORBLET_GLORIFICATION,
    ROYAL_STATUES,
)
from idleonwikibot.facts.world7.spelunking.lore_page_read import LORE_PAGE_READ
from idleonwikibot.facts.world7.spelunking.spelunking_auto_mode import (
    SPELUNKING_AUTO_MODE,
)
from idleonwikibot.facts.world7.sushi_upgrade_fills import SUSHI_UPGRADE_FILLS
from idleonwikibot.facts.world7.table_rules import TABLE_RULES
from idleonwikibot.facts.world7.zenith_market_cost import ZENITH_MARKET_COST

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
