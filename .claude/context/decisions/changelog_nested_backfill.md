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
