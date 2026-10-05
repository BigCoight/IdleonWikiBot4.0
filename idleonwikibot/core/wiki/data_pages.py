"""The pages this project owns outright, as against the pages it renders.

Every other page here is one the wiki already has and people write on. The
data pages are different: **nothing but this bot writes them**, they are
created by it, and a person editing one is editing something the next run
replaces. They carry that warning on their face, because a warning anywhere
else is a warning nobody reads.

**The data page is not the JSON export.** The export is keyed by internal name
and carries every field a model has; this is ordered the way the game orders
companions, holds only what a page needs, and has the game's underscores taken
out of the text. It is a rendering, and it lives beside the wikitext for the
same reason.

**A page title is not a filename here**, which is the one way this differs from
`export.py`. ``Module:Companion/data.json`` holds a colon and a slash and cannot
be a file on Windows, so the titles travel in a manifest beside the files rather
than as their names.

**The title follows the wiki's own convention**, not one invented here:
`Module:Bribes/data.json` is a Lua module with its data on a ``/data.json``
subpage, and every page below is named the same way. `Module:Gemshop/data.json`
already existed under that convention and is written here rather than
duplicated under a new title.

**The data page is JSON and the wiki knows it.** A ``Module:*.json`` page has
the ``json`` content model, which the wiki validates on save -- so a data page
that is not valid JSON is refused there rather than published broken here.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

from idleonwikibot.core.wiki import subjects as subjects_package
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, discover
from idleonwikibot.core.wiki.subjects import (
    alchemy,
    anvil,
    arcade,
    area,
    atom_collider,
    beanstalk,
    big_fish,
    birthday_card,
    bonus_ballot,
    bonuses,
    boss,
    breeding,
    bubba,
    button,
    card_pack,
    clamworks,
    classes,
    colosseum,
    companion,
    construction,
    cooking,
    coral_reef,
    dungeon,
    dungeon_items,
    dungeons,
    enemy,
    equinox,
    event_shop,
    farming,
    forging,
    gallery,
    gaming,
    gemshop,
    glyphs,
    grimoire,
    guilds,
    islands,
    item,
    item_extras,
    item_recipe,
    item_source,
    item_uses,
    jelly_operator,
    killroy,
    laboratory,
    legend_talents,
    limited_specials,
    mechanics,
    minehead,
    minigames,
    multi_meritocracy,
    npc,
    npc_dialogue,
    obols,
    orion,
    poppy,
    portal_requirements,
    post_office,
    quest,
    random_events,
    royal_armory,
    royal_guardian,
    sailing,
    salt_lick,
    set_bonuses,
    skill_mastery,
    skilling,
    sneaking,
    stamps,
    star_signs,
    summoning,
    sushi_station,
    talent,
    talent_tab,
    tasks,
    tesseract,
    the_rift,
    tome,
    trapping,
    upgrade_vault,
    weekly_battles,
    windwalker,
    worlds,
    worship,
)
from idleonwikibot.core.wiki.subjects.caverns import page as caverns_page
from idleonwikibot.core.wiki.subjects.events import page as events_page
from idleonwikibot.core.wiki.subjects.shared import JSON_MODEL, DataPage
from idleonwikibot.core.wiki.subjects.spelunking import page as spelunking_page

#: What a page this project may send has to be called. The wiki's own
#: convention for a Lua module's data, and the check below leans on it.
DATA_SUFFIX = "/data.json"


class NotOurs(ValueError):
    """A page the bot may not send."""


def only_data(pages: Sequence[DataPage]) -> list[DataPage]:
    """The pages, having checked every one is data rather than presentation.

    **The bot sends JSON and nothing else.** A module, a store template, a
    display template and a notes page are all written once by a person and then
    belong to whoever maintains the wiki; a run that overwrote one would undo
    an editor's work with no record that it had. The data pages are the only
    ones this project can regenerate, so they are the only ones it may send.

    Raises:
        NotOurs: If any page is not a ``Module:*/data.json`` under the JSON
            content model. **Refused rather than skipped**: a page reaching
            this list is a change somebody made deliberately, and silently
            dropping it would hide the decision rather than settle it.
    """
    for page in pages:
        if not page.title.endswith(DATA_SUFFIX) or page.content_model != JSON_MODEL:
            raise NotOurs(
                f"{page.title!r} is not a {DATA_SUFFIX} page under the "
                f"{JSON_MODEL!r} model; the bot sends data, not presentation"
            )
    return list(pages)


#: The builders of the subjects not yet declared as a `Subject`, one per
#: subject module, in the order the manifest lists them. A declared subject is
#: discovered (`declared`) and listed after them.
BUILDERS: tuple[Callable[[Source, str], DataPage], ...] = (
    companion.companion_data,
    talent.talent_data,
    talent_tab.talent_tab_data,
    gemshop.gem_shop_data,
    limited_specials.limited_specials_data,
    tome.tome_data,
    trapping.trapping_data,
    salt_lick.salt_lick_data,
    atom_collider.atom_collider_data,
    construction.construction_data,
    the_rift.the_rift_data,
    random_events.random_events_data,
    big_fish.big_fish_data,
    stamps.stamps_data,
    obols.obols_data,
    portal_requirements.portal_requirements_data,
    anvil.anvil_data,
    beanstalk.beanstalk_data,
    islands.islands_data,
    gallery.gallery_data,
    skilling.skilling_data,
    classes.classes_data,
    set_bonuses.set_bonuses_data,
    mechanics.mechanics_data,
    spelunking_page.spelunking_data,
    arcade.arcade_data,
    royal_armory.royal_armory_data,
    sushi_station.sushi_station_data,
    quest.quest_data,
    npc.npc_data,
    npc_dialogue.dialogue_data,
    item.item_data,
    item_source.item_source_data,
    item_uses.item_uses_data,
    item_recipe.item_recipe_data,
    item_extras.item_extras_data,
    sailing.sailing_ships_data,
    caverns_page.caverns_data,
    skill_mastery.skill_mastery_data,
    tasks.tasks_data,
    bubba.bubba_data,
    poppy.poppy_data,
    orion.orion_data,
    minehead.minehead_data,
    button.button_data,
    post_office.post_office_data,
    colosseum.colosseum_data,
    dungeon.dungeon_data,
    card_pack.card_pack_data,
    jelly_operator.jelly_operator_data,
    coral_reef.coral_reef_data,
    legend_talents.legend_talents_data,
    forging.forging_data,
    clamworks.clamworks_data,
    minigames.minigames_data,
    farming.farming_data,
    sneaking.sneaking_data,
    summoning.summoning_data,
    cooking.cooking_data,
    laboratory.laboratory_data,
    breeding.breeding_data,
    bonus_ballot.bonus_ballot_data,
    multi_meritocracy.multi_meritocracy_data,
    equinox.equinox_data,
    weekly_battles.weekly_battles_data,
    guilds.guilds_data,
    birthday_card.birthday_card_data,
    royal_guardian.royal_guardian_data,
    upgrade_vault.upgrade_vault_data,
    grimoire.grimoire_data,
    tesseract.tesseract_data,
    dungeon_items.dungeon_items_data,
    star_signs.star_signs_data,
    worship.worship_data,
    alchemy.alchemy_data,
    windwalker.windwalker_data,
    area.area_data,
    worlds.worlds_data,
    events_page.events_data,
    event_shop.event_shop_data,
    enemy.enemy_data,
    boss.boss_data,
    gaming.gaming_data,
    killroy.killroy_data,
    dungeons.dungeons_data,
    glyphs.glyphs_data,
    bonuses.bonuses_data,
)


#: Builders run only when a run asks for their page by name (``--only``).
#: `Module:Events/data.json` reads each edition from its own build, and the
#: pre-1.00 builds are extracted in W20's worktree, not in `main`'s
#: `generated/sections` (the maintainer, 2026-10-03: skip it unless requested).
ON_REQUEST: dict[Callable[[Source, str], DataPage], str] = {
    events_page.events_data: "Module:Events/data.json",
}


def declared() -> list[type[Subject]]:
    """Every subject declared as a `Subject` class, found under the subjects package."""
    return discover(subjects_package)


def pages(source: Source, version: str, only: str | None = None) -> list[DataPage]:
    """Every page this project owns, for one build.

    Only the data page is generated. The module, the store template and the
    page that runs it are written once by a person and do not change with a
    build, so they are not rewritten every run -- a page nothing has to say
    anything new about should not appear in a diff.

    Args:
        only: The text ``--only`` names, or None. A builder in `ON_REQUEST` runs
            only when this text is in its page's title.
    """
    wanted = (only or "").lower()
    built = [
        build(source, version)
        for build in BUILDERS
        if build not in ON_REQUEST or (wanted and wanted in ON_REQUEST[build].lower())
    ]
    return built + [subject(source, version).page() for subject in declared()]
