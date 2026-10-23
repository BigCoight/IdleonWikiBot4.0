# The nested changelog over every archived build

Decisions for the nested `Changelog/<build>` page drawn from every archived build, and for replacing the per-repository pages (`Changelog/<build>/<repository>`). Asked on the 1.22 → 1.23 rows (2026-10-21).

## 1. The page nests by place

Area → system → subsystem (where the game has one) → table (a repository's rows) → row. Every table carries its full place (`["World 6", "Sneaking", "Jade Emporium"]`) and every row the key its table uses.

## 2. A table is named without its place's words

Leading words of a repository's name that its place already says are dropped: under Jade Emporium, `Jade Emporium Order` is `Order`; under Luminous Menagerie, `Menagerie Rank` is `Rank`; under Statues, `Statue Flair` is `Flair` (a word matches its plural). A name is never stripped to nothing. The full name stays in the data (`table`).

- **Why**: the fold above already names the place; repeating it makes every line under World 6 read "Sneaking …".

## 3. A level with one child is one fold

A chain of single children is drawn as one fold named by its path (`Sailing › Artifacts`), and a table alone in its place takes the place's name (`Statues`, `Weekly Battles`).

## 4. The words are system and table; the top cards are the systems

What the page called a "system" is a table (one repository). A system is the game's (Luminous Menagerie, with its six tables). The cards at the top of the page are one per system, under their area; `NEW SYSTEM` marks a system none of whose tables had rows on the older build, `NEW TABLE` a new table in a system that was there. The final look is agreed on the sandbox render.

## 5. A page per archived build

Every consecutive pair in the archive's capture order is its own page, hotfixes included: `Changelog/1.00a`, `Changelog/1.20d`. 1.00 is compared with O2.35, the build before it.

## 6. `Changelog/<build>` becomes the module call

The page's text (today `{{Patchnote/display|X}}`, a list of its subpages) is replaced by `{{#invoke:Changelog|build|X}}`, as one-off article edits with the maintainer's go per batch; a build with no page yet gets one. No bot marker is stamped.

## 7. A fact the older build's code lacks is new code; one it fails to read holds

A repository whose older-build problem is a code fact not read is held only when the older build's code holds one of the fact's anchors (`facts.registry.absent_from`): the code is there and the fact's shape did not match it. Where no anchor is in the older code, the code is new, the repository is compared as each build reads it, and the fields the fact gives show as new.

- Measured on 1.22: `legend_talent_names` (`Minehead_My_Beloved` absent) and `crucible_rules` (`arenaCruc` absent) are new code, so Legend Talents and Breeding Arena Bonus publish. `clamworks_names` (`Clam_Cost` present, 15 times) and `coral_rules` (`_DivPTS` present) are read failures and hold Clamworks Upgrade and Coral Kid Upgrade.
- The causes, measured: 1.22 indexes the Clamworks names `[0|this._DRI]` (one page) where the fact's shape requires `9 * _GenINFO[$page]` (1.23's two pages); `coral_rules`' cost piece matches nothing on 1.22, and its `dances` piece is new code (`BUY_DANCE_FOR_` absent) that fails the whole record. Auditing every fact over every archived build and loosening such shapes is its own task (the maintainer, 2026-10-21), not this one.

## 8. Tables keyed by position are aligned by content

Where every key of both builds is a position, rows are paired by content (`core/diff/data.aligned`): an inserted row is one new row and the rows after it are unchanged; a run of differing rows as long on both sides pairs by position (a rename in place, such as Bubba's Megaflesh); in a run that grew or shrank a row pairs with the next holding at least half its fields equal. A field equal to its row's position on every row of both builds (`index`) is not a change. A removed row keeps its old position as `old N`.

- **Why**: a stable key per row, robust across any repository, without a hand list. Bubba Megaflesh is a rename in place (same description at each index), and stays 12 changed.

## 9. Curves, growths and ranges are compared whole

A model that is one value declares `Meta.whole`, and its sentence is in `core/diff/subjects.SAID`; a test holds the two to each other and fails on a model named `…Curve`, `…Scaling`, `…Range` or `…Growth` without the flag. `LevelCurve` reads in the per-level notation (`{2 per level}`, `{60 × level ÷ (100 + level)}`). `TomeScaling` (an enum) and `UnknownFormula` (an exception) are already one value or none; `BonusCurved` is a row's mixin, not a value.

## 10. The backfill covers `archive/` only

Every consecutive pair of `archive/`'s 57 builds (1.00a … 1.24), and 1.00 against O2.35 (§5). The wiki's 0.1.x labels (103 subpages) and its 1.50 … 2.41 labels (499 subpages) keep their old pages and are listed for the maintainer; nothing is parsed from them (the maintainer, 2026-10-22).

- **Why**: `archive-old/` is local only and untested; its dated captures match no wiki label except by date, and the 0.1.x labels match no capture.

## 11. One rule hides internal fields; a model holding one confirms it

A changelog row shows player-facing fields only. One rule in `core/diff/presentation.py` hides a field by the kind its name states (index, position, id, internal name, slot, order, source, origin, route, reference, and `_id`/`_index` endings). A published model holding a field the rule names confirms it: `Meta.hide` keeps it hidden, `Meta.show` shows it (`TomeLineRepo.key_quantity` is a quantity). A test fails on a published model holding such a field it has not confirmed (the maintainer, 2026-10-22).

- Measured on `main` 9aeaa8be: 465 published models, 2,924 fields; 448 models declared nothing; 306 fields in 247 models carry an internal kind's name (`index` 111, `position` 24, `id` 17, `internal_name` 17).
- **Why**: a name alone misreads some fields, and a declaration on every model of 465 decides 218 that hold nothing to decide.

## 12. The re-derivation cache is keyed by the code that derives

A re-derived capture is served only while a fingerprint of the deriving code (models, repositories, facts, extract) equals the one recorded beside it, as well as the format and renderer versions. Each capture is derived once for the backfill, and a later code change re-derives what it reaches (the maintainer, 2026-10-22).

- **Why**: keyed by the format and renderer alone, `wiki-changes 1.22 1.23` without `--rebuild` served a capture built by older models (198 tables against 45). `--rebuild` on every pair derives 112 captures where 57 suffice.

## 13. Old subpages are listed for deletion

Once a build's nested page is live, `Changelog/<build>`'s per-repository subpages are listed for the maintainer to delete, each whose last editor is not the bot marked. No link is re-pointed: nothing outside `Changelog/` links to them (measured 2026-10-22: 0 of 861) (the maintainer, 2026-10-22).

## 14. A build page too large for the include cap is split by area

A build page whose render passes 1,500,000 bytes post-expand (`changelog_page.SPLIT_AT`, measured by `wiki-changes` with nothing saved) is drawn as one page per area, `Changelog/<build>/Areas/<area>` (`{{#invoke:Changelog|build|<build>|area=<area>}}`), and `Changelog/<build>` draws the contents and the new-on-this-build cards linking to them (`areas=pages`). Every row is kept (the maintainer, 2026-10-23).

- Measured over the 56 pairs: only 1.05 passes (828,101 data bytes; its render stops at the 2,097,152-byte cap). The next largest renders 925,906 bytes (1.20).
- **Why `Areas/`**: an area page at `Changelog/1.05/Items` would land on an old per-repository subpage of that name.

## 15. A build with no published change has a page saying so

16 of the 56 builds change nothing the changelog publishes (1.00b, 1.00c, 1.01a, 1.03a–c, 1.04a, 1.12a, 1.14a, 1.17a, 1.17b, 1.18a, 1.18c, 1.19b, 1.20a, 1.23b). Each gets `Changelog/<build>`, which says the build changed nothing the changelog publishes, so every archived build has a page (the maintainer, 2026-10-23).

## 16. Old changelog pages are deleted once their replacement is live, as a one-off

The bot deletes the old per-repository changelog subpages (and the early-access hub pages) as a one-off, outside its sandbox-only rule (the maintainer, 2026-10-23). Each page is deleted only once its build's nested page is live, is linked or transcluded from nothing outside `Changelog/`, and is not one of the new area pages; deletes are paced 3 s and reversible from `Special:Undelete`. Builds no capture holds (0.1.x, 1.50–1.80 and a few others, 369 pages) have no replacement and are kept.

## 17. Every archive, early access included; builds dated by their Steam manifest

`archive-old/`'s early-access builds are compared too, in one build order with the archive's (EA2.41 → 1.00 is a pair), and titled `EA` (`Changelog/EA2.35`, `Changelog/EA 2021-04-02`). Each build carries the publication day of its Steam manifest (`docs/steam-manifests.md`, `core/store/published.py`, US Pacific time), shown beside it in a year's box and on `Changelog/All Builds`. Supersedes §10 (the maintainer, 2026-10-23).

## 18. An area past the cap is split by system, a system past it in parts of 25 rows

An area page of a split build that still renders past 1,500,000 bytes is drawn one page per system (`Changelog/<build>/Areas/<area>/<system>`; for a system named as its area, Items, one per table), the area page listing them. A system page still past the cap is drawn in parts of 25 rows of each table (`.../<system>/<k>`). Every row and every hover card is kept (the maintainer, 2026-10-23). Each page is measured unsaved, with the module this checkout sends.

- Measured: 18 area pages of early-access builds passed 1.5 MB after the area split, 10 at the cap. Items and World 1 are long item lists drawn through `{{ItemDisplay}}` (15–18× their data); NPCs on EA 2023-04-01 is 80 new NPCs, 561 KB of data, whose first 25 render 1,255,004 bytes.
