"""A pattern the package has a helper for may not be written out again.

One table: the pattern, where it may appear (the helper's own module), and the helper
to use, which the failure names. ``EXCEPTIONS`` holds today's cases per file and only
shrinks. A later duplicate that is folded into a helper adds a row here.
"""

from __future__ import annotations

from idleonwikibot.core.tools.checks import habits

#: (name, regex over the code lines, files where it may appear, the helper to use)
BANNED: tuple[tuple[str, str, tuple[str, ...], str], ...] = (
    (
        "spaced",
        r'\.replace\(\s*"_",\s*" "\s*\)',
        ("models/_core/types.py",),
        "game text: `str(text)` reads it, `spaced(text)` (models/_core/types.py) for underscores only",
    ),
    (
        "figure",
        r"%\.10g|\.10g\}",
        ("core/wiki/numbers.py",),
        "numbers on a page: `numbers.figure(value, digits)` (core/wiki/numbers.py)",
    ),
    (
        "world name",
        r'"(Blunder Hills|Yum Yum Desert|Frostbite Tundra|Hyperion Nebula|Smolderin. Plateau|Spirited Valley|Shimmerfin Deep)"',
        (),
        "a world's name: `places.world_names()` (repos/_core/places.py)",
    ),
    (
        "whole or float",
        r"int\((\w+)\) if \1\.is_integer\(\) else \1",
        ("core/wiki/numbers.py",),
        "a whole number as an int: `numbers.whole_or_float(value)` (core/wiki/numbers.py)",
    ),
    (
        "js_round",
        r"def _?js_round\(",
        ("core/extract/evaluate_values.py",),
        "the game's Math.round: `evaluate_values.js_round` (core/extract/evaluate_values.py)",
    ),
    (
        "subject helpers",
        r"def _?(index_number|monster_name|cost_item|tournament_shop_update)\(",
        ("subjects/_core/shared.py",),
        "the subjects' shared readers: subjects/_core/shared.py",
    ),
    (
        "node walk",
        r"def _?every_node\(",
        ("core/extract/nodes.py",),
        "every node of a parse tree: `nodes.every_node(node)` (core/extract/nodes.py)",
    ),
    (
        "game text round trip",
        r"str\(GameText\(|GameText\(str\(",
        (),
        "a value typed as `GameText` where it is read (the model field, or the stored change's field type); never wrap and unwrap it at the use",
    ),
)

#: The files that still hold a banned pattern, with how many times. Only shrinks.
EXCEPTIONS: dict[str, dict[str, int]] = {
    "game text round trip": {
        "subjects/world_2/arcade/arcade.py": 2,
    },
    "spaced": {
        "core/bonuses/resolve.py": 1,
        "core/cli/wiki_files.py": 1,
        "core/cli/wiki_sandbox.py": 1,
        "core/cli/wiki_star_maps.py": 1,
        "core/diff/presentation/words.py": 1,
        "core/export/find_index.py": 1,
        "core/logic/annotate.py": 1,
        "core/naming/subjects/aligned.py": 1,
        "core/store/npcs.py": 1,
        "core/tools/port/ts_values.py": 1,
        "core/tools/reports/repo_overlap.py": 1,
        "core/wiki/animation_files.py": 1,
        "core/wiki/asset_files.py": 1,
        "core/wiki/changelog_history.py": 1,
        "core/wiki/draft_guess.py": 1,
        "core/wiki/files.py": 1,
        "core/wiki/files_client.py": 1,
        "core/wiki/ledger.py": 1,
        "core/wiki/override_claims.py": 1,
        "core/wiki/part.py": 2,
        "core/wiki/picture_index.py": 1,
        "core/wiki/row_patterns.py": 1,
        "core/wiki/sandbox_write.py": 1,
        "facts/misc/friend_bonuses.py": 1,
        "facts/misc/guild_bonus_screen.py": 1,
        "facts/misc/tournament_raid_names.py": 2,
        "facts/world2/alchemy_bubble_fills.py": 1,
        "facts/world3/boost_cog_roll.py": 1,
        "facts/world3/jewel_cog_roll.py": 1,
        "facts/world3/tiny_cog_bonus.py": 1,
        "facts/world7/armory_fills.py": 1,
        "facts/world7/research_grid_fills.py": 2,
        "facts/world7/research_shape_text.py": 1,
        "models/_core/definition.py": 1,
        "repos/account/tome/tome_line_repo.py": 1,
        "repos/general/skills/skill_repo.py": 1,
        "repos/general/skills/skilling_node_repo.py": 5,
        "repos/items/equipment_sets/equipment_set_member_repo.py": 1,
        "repos/npcs/npc_appearance_facts.py": 1,
        "repos/npcs/npc_head_repo.py": 1,
        "repos/npcs/npc_repo.py": 2,
        "repos/npcs/quests/main_quest_repo.py": 1,
        "repos/npcs/quests/quest_name_repo.py": 1,
        "repos/talents/active_talent_repo.py": 1,
        "repos/talents/family_bonuses/game_class_repo.py": 1,
        "repos/talents/talent_book_library/talent_book_levels.py": 2,
        "repos/talents/talent_cap_bubble_facts.py": 2,
        "repos/talents/talent_tree_repo.py": 1,
        "repos/world_1/star_signs/star_sign_repo.py": 1,
        "repos/world_2/alchemy/alchemy_bubbles/alchemy_bubble_repo.py": 1,
        "repos/world_2/alchemy/alchemy_vial_repo.py": 1,
        "repos/world_3/construction/boost_cog_tier_repo.py": 1,
        "repos/world_3/worship/worship_totem_repo.py": 3,
        "repos/world_4/cooking/cooking_mastery/cooking_mastery_repo.py": 2,
        "repos/world_4/cooking/cooking_ribbon_repo.py": 3,
        "repos/world_5/gaming/gaming_shop_upgrade_repo.py": 1,
        "repos/world_6/royal_armory/outpost_command_rank_facts.py": 1,
        "repos/world_7/menagerie_doublers.py": 1,
        "repos/world_7/minehead/minehead_upgrade_fill_repo.py": 1,
        "repos/world_7/spelunking/spelunking_tunnel_repo.py": 1,
        "repos/world_7/sushi_station/sushi_repo.py": 1,
        "subjects/account/minigames/minigames.py": 1,
        "subjects/account/pets/companion.py": 1,
        "subjects/account/tasks/tasks.py": 2,
        "subjects/all_systems/bonus_list.py": 1,
        "subjects/enemies/bosses/boss.py": 1,
        "subjects/enemies/enemy_drops.py": 1,
        "subjects/_core/editions.py": 1,
        "subjects/general/random_events/random_events.py": 1,
        "subjects/general/skills/skilling.py": 1,
        "subjects/items/equipment_sets/set_bonuses.py": 1,
        "subjects/npcs/npc_dialogue.py": 1,
        "subjects/talents/classes/classes.py": 3,
        "subjects/talents/talent.py": 4,
        "subjects/world_1/dungeons/dungeons.py": 2,
        "subjects/world_1/stamps/stamps.py": 2,
        "subjects/world_1/star_signs/star_signs.py": 2,
        "subjects/world_2/island_expeditions/islands.py": 1,
        "subjects/world_6/farming/farming.py": 1,
        "subjects/world_6/royal_armory/fills.py": 1,
        "subjects/world_7/big_fish/big_fish.py": 1,
        "subjects/world_7/coral_reef/coral_reef.py": 1,
        "subjects/world_7/spelunking/rocks.py": 1,
        "subjects/world_7/spelunking/tables.py": 1,
    },
    "figure": {
        "core/wiki/columns.py": 2,
    },
    "world name": {
        "subjects/items/vendors/vendors.py": 1,
    },
    "whole or float": {
        "core/bonuses/terms.py": 1,
        "core/bonuses/unread_rows.py": 1,
        "core/wiki/curves.py": 1,
        "models/_core/types.py": 1,
    },
    "js_round": {
        "subjects/talents/talent_book_library/talent_book_library.py": 1,
    },
}


def test_no_banned_pattern_beyond_the_listed() -> None:
    wrong: list[str] = []
    for name, pattern, allowed, use in BANNED:
        listed = EXCEPTIONS.get(name, {})
        for rel, count in habits.pattern_hits(pattern, allowed).items():
            if count > listed.get(rel, 0):
                wrong.append(f"{rel}: {name} x{count} -- use {use}")
    assert not wrong, "written out again, a helper exists:\n" + "\n".join(wrong)


def test_a_listed_case_that_was_fixed_leaves_the_list() -> None:
    loose: list[str] = []
    for name, pattern, allowed, _use in BANNED:
        found = habits.pattern_hits(pattern, allowed)
        loose += [
            f"{rel}: {name} listed {count}, found {found.get(rel, 0)}"
            for rel, count in EXCEPTIONS.get(name, {}).items()
            if found.get(rel, 0) < count
        ]
    assert not loose, "lower or remove these rows:\n" + "\n".join(loose)
