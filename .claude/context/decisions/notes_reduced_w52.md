# Notes reduced further, incorrect values (W52)

Answered by the maintainer on 2026-10-13, after the survey (`.claude/scratch/W52/survey.md`).

1. **A note rewording game text the module draws is deleted**, a name the game abbreviates
   included (Cooking `Bill Jack Pep`, Button `Res. XP`, Equinox `Mob Arena`, Killroy
   `Opens at Rift level 50`). The game's text is usable; a wiki name stays only where the game has
   none or a placeholder (`Totem 1`, `Rank 7`, `Attack 1`, `Coral 0`, `Spice 1`).
   *Reason*: the brief keeps a wiki name only where the game's is unusable; an abbreviation is the
   game's own name.
2. **A Weekly Battles "Digits" task draws its kill threshold** as a game fact: `d` digits is
   `Math.ceil(getLOG(kills)) >= d`, `getLOG = ln(max(x, 1)) / 2.30259`, so the smallest count is
   `10^(d-1) + 1` (5 digits: 10,001). The five "Requires 100 K … Kills" notes are deleted.
   *Reason*: the notes' figure is wrong (100,000 is 6 digits), and the threshold is the code's.
3. **Written item sources repeating a game source are removed** from their item pages: the 14 exact
   repeats (Weekly Battles beside `WeeklyShop`, Dungeon items, Character Creation hats, Sesame Seed,
   Megalodon, Straw Hat), and an event-named source where the game's box or minigame belongs to that
   same event. Each event pairing is listed for review before any edit.
4. **CavernsNote, SkillMasteryNote and SailingNote move to `TableNote`**; the three templates are
   listed for the maintainer to delete. The Cargo note templates (TalentNote, TomeNote, TasksNote,
   NPCNote, QuestNote, CompanionNote, EnemyNote, GemShopNote, SpelunkingNote) stay; their notes are
   checked like any other.
   *Reason*: other pages may query the Cargo tables; the page-text ones do nothing `TableNote` does not.

## Later answers (2026-10-14)

5. **Bonus-list rows no stat formula reads come from the code, not from a list kept in the bot.**
   Each was traced to the code that reads it: a formula the bot already read but had not named
   (`CogSlots`, `minBookLv`, `TotemHPtotal`), a term with no source (merit and gem purchases,
   Clamworks promotions, Fractal Island), or a rule computed inline in screen or event code
   (`screen_formulas`). Every row is read from where the game reads it.
6. **The merit shop source reads every merit purchase**, not only the item a list needed: the
   rows are the game's, no live name changes, and they replace merit notes rows on other lists.
   The gem shop source stays limited to the Richelin Kitchen: every other gem purchase would
   rename the rows it collides with ("Carry Capacity" in the Upgrade Vault), which lists name.
7. **A note on a drawn row keeps only what the game lacks**: the Hard Resources set's name and
   picture over the game's card-set row, whose repository carries no set name.
