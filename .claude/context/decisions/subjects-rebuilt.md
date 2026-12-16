# Subjects rebuilt on the machinery: rulings

Rulings for rebuilding every subject as declarations over repositories (the rules: `subject-pipeline.md`).

## The Bonuses pilot covers all of `subjects/_core` (the maintainer, 2026-10-28)

The Bonuses page reads `subjects/_core/bonus_entries.py`, which `divinity`, `upgrade_vault` and `core/wiki/max_levels.py` import too; `shared.py` is imported by 39 files across other subjects. The pilot rebuilds every module under `subjects/_core` (`bonus_curves`, `bonus_entries`, `bonus_systems`, `boxes`, `editions`, `shared`, `uses`), not only the bonus files, and moves each importer onto the repositories that replace them.

Why: the helpers are the shortcuts the other subjects share; rebuilt once in the pilot, the rollout's subjects declare over repositories instead of carrying them.

## A stop after Arcade (the maintainer, 2026-10-28)

The pilots run Arcade, then the Caverns, then Bonuses. Arcade's before and after (line counts, list counts, `output-compare`) are shown first, and the Caverns start only after that review.

## The runner's gaps are closed in the library here (the maintainer, 2026-10-28)

On 1.24, `ArcadeCost` stops at `StampBonusOfTypeX("GoldBallz")` (a cache over `DNSM`, no branch keyed by the stamp) and `ArcadeBonus` at `ArbitraryCode5Inputs` called with a curve name worked out at run time (only `decay`, called with a literal key, was stored). Both are closed on this branch, each with a test: the called branches store every branch of a keyed block reached with a run-time key; a fresh account answers `StampBonusOfTypeX(...)` with 0; the Arcade rules declare their page inputs in their fact. The newest facts are regenerated; `facts-history` is the maintainer's to start before `test_fact_invariants`.

## Arcade's bonuses read from `ArcadeBonus`, not the bot's curve (the maintainer, 2026-10-28)

`max_bonus` and `top_bonus` are `ArcadeBonus` on each row at its last gold ball level and at the shop's top with the companion owned (`At`). On 1.24 `max_bonus` is unchanged on all 74 rows; `top_bonus` becomes the game's value at the top level on 73 (Base Damage 1,200 → 1,224: the curve at 102, not at 100, times 12). A step's multiplier (×2, ×6) is a literal inside `ArcadeBonus`: a code fact for the facts task; until it is read, `arcade_level_step_repo.py` divides the rule's value by the first bonus's curve and stays on `hand_rules`.

## Two more helpers nothing outside their module calls are made private (2026-10-28)

The same rule as above for the catalogue's 400 lines: `headings_from_data` (`core/wiki/module_layout.py`) and `wiki_hashes` (`core/wiki/asset_files.py`) for the `At` kind's two lines.

## `facts/world7/table_rules.py` is split by W111 (the maintainer, 2026-10-28)

The file holds 57 rules facts across nearly every system, imported by 68 files; it reached `world7` whole when fact readers moved into `facts/<system>/`. W111's "facts in their places" step owns the move: it splits the file per fact into each system's place instead of moving it whole. This task edits only the two Arcade declarations in it and moves nothing.

## The Caverns: what the rules give and where (2026-10-28)

- The opal, wave, ping, Gloomie, Monarch, layer and villager tables are `Stepped` rules sampled over the bot's ranges. On 1.24 they equal the page but for the last digit of figures near 10^15 (the game's order of operations against the old port's), and the villagers are eight, not five (the game's three newer villagers).
- Bravery's wave is kept by the monument's screen, not the save: a page input of `cavern_rules` (`wave`), stepped through `Stepped(input=)`.
- `TotalOreREQ` reads the slot its argument picks (`Holes[11][2t+1]`): of several slots, the one read at a worked-out index is the step's.
- The study bonus is `StudyBolaiaBonuses` priced in the study's level (`study_rules`, read from `Holes2`): Bravery's `min(32, 12 + 3L)` and Justice's `50 + 50L` come from the rule.
- The measurement multiplier stays written from the `measurement_rules` record, a display-only column, until a facts task reads `MeasurementMulti` with the per-type quantity term (as ruled for the earlier rebuild).
- `FilePlan` (`core/wiki/files.py`) is made private for the catalogue line `Declared` takes, by the rule above.

## The rest of the Caverns (the maintainer, 2026-10-28)

- A rule that reads each row's level at its own save slot (`AmpMulti`) steps the slot the row's index picks: `Stepped` takes it from the row.
- The Bonuses pilot runs before the monuments, whose stacking column reads the bonus index it rebuilds.
- The Justice cases' condition and redraw logic moves from the subject into repositories.
- The Fountain's fill runs `Fountain_BonTOT` through the rule environment, its level a page input.
- The place check's wish to move six general `_core` helpers into Arcade's folder is left: Arcade is their only placed reader, which does not make them Arcade's.

## The Bonuses pilot's shape (the maintainer, 2026-10-28)

- **A bonus entry is a repository row, its wiki words a `Shown` row.** `BonusEntryRepo` and `StatListRepo` (`repos/plumbing/bonus_index/`) hold the game data: the told-apart name, base name, text, typed curves, tiers, fixed amount, marks, the vial's `ItemId`, the system from `places.toml`. The half of `bonus_systems.toml` that says how a row is read moves to `overrides/names/`; page, pages, family and icon stay in `overrides/wiki/`. Page, family, picture and icon are a `Shown` row through `core/wiki/bonus_display.py`, which `max_levels`, Divinity and Upgrade Vault read too.
- **The Bonuses data page keeps its keys.** Module:Bonuses is read by Template:BonusModifiers, Module:SetBonuses and Module:FriendBonuses; the repository's fields are named for today's keys, a counted curve is a typed model the writer publishes in today's shape, and no module edit is needed.
- **Events is rebuilt in this pilot.** `boxes`, `uses` and `editions` leave `_core`: a library declaration picks each edition's build from `event_editions.toml`, the tables are declared over the repositories that exist, and refusals become declared requirements.
- **`shared.py`'s helpers go to the library**: `price`, `multiplier`, `chance_text` to `core/wiki/numbers.py`; `says`, `without_phrases` to `core/wiki/readouts.py`; `name_key` to `core/wiki/words.py`; `item_field` to `core/wiki/cargo_fields.py`; `scaling` to `core/wiki/curves.py`; `index_number` to `core/wiki/files.py`; `tournament_shop_update` to `core/wiki/schedule.py`; `geometric` to `core/logic/series.py`; `monster_name` and `cost_item` to `MonsterRepo` and `ItemRepo`. Each is typed, tested, and every importer moves to it.
- **The wiki's item titles are a repository** (the maintainer, 2026-10-28). The told-apart bonus names are the page's keys, and 11 of 1,089 item bonuses on 1.24 are named by a title the wiki gives where the game ships one name twice. `core/wiki/name_rules.py` becomes `ItemTitleRepo` (`repos/items/`), worked out from `ItemDetail` and the `wiki_names` override; `Source.item_name` reads it, and the bonus repositories name bonuses themselves with the keys unchanged.
- **Events follows the Caverns** (the maintainer, 2026-10-28). Events is about the size of the whole Caverns subject (8 column tables from 20 editions, each read from its own build). The monuments and buff caverns come first, then the stop for sign-off. Events is the first rollout subject, and `boxes`, `uses` and `editions` leave `_core` with it.
- **The jars' rupies are pending** (the maintainer, 2026-10-29). `JarRupieTypeGiven` (Holes2) draws a rupie at random past save thresholds, so reading it is a facts shape. Until a facts task reads it, the table is `pending(..., why="fact: ...")` in `JarRupieRepo`, and the pending-constants limit rises from 54 to 55.
- **The Lamp's curved wishes keep their cost formula** (the maintainer, 2026-10-29). The page publishes `LampWishCostFacts`' base, per wish, power and bound for More Wishes and 1000000 Opals beside the sampled costs, so their "Cost per Wish" cell draws as it did.
- **`row_paths` and `CountedCurve` stay in `_core`** (the maintainer, 2026-10-29), as the six general helpers do: the picture index and the writer read them too, which makes them no single system's.
- **The Caverns' sampled ranges say what each is** (the maintainer, 2026-10-29). Read against each rule's code on 1.24:
  - **No end in the game** (villager levels, layers, well and hound opals, Bravery waves, bell pings, Gloomie opals, lamp wish counts): the page's own rows, `page_rows(start, stop, why=...)` (`core/wiki/sampled.py`), each with its reason; the reasons guard counts `page_rows` with `bot_parameter` and `pending`. **Preferred later: a calculator on these tables** in place of a fixed list of rows.
  - **A cap the game sets** (an amplifier's top level, `AmpStoneMAX`; the Kaipu level where `SchematicsAvailable` reaches `min(105, HolesBuildings.length)`): `pending(..., why="fact: ...")` in the repository that runs the rule (`den_rules_repo.py`, `schematic_rules_repo.py`) until a facts task reads it; the pending-constants limit rises from 55 to 57.
  - **Harp notes and jars** are caps too: `CanWeAfford_Harp` and `CanWeAfford_Jar` buy only while the count is below 9 (`Holes[11][20]`, `Holes[11][37]`), and the harp screen draws `min(10, 1 + count)` notes, so the first is had free and all ten are shown. Pending in `harp_note_cost_repo.py` and `jar_cost_repo.py` until a facts task reads the cap; the limit rises to 59.

## The fresh start on the typed core (the maintainer, 2026-10-30)

- **Two stops.** Arcade's before and after (line counts, list counts, `output-compare`) are shown first; the Caverns and Bonuses then run together and are shown at one second stop. Why: a shape fault found in Arcade is not repeated across the larger pilots.
- **The Caverns are compared against the live page.** `Module:Caverns/data.json` (1.24) and `Module:Caverns` were published from the earlier branch on 2026-10-28; the rebuild is done when its data page equals the live one, and its differences from `main`'s build are listed as already published. Arcade's live page is still `main`'s 1.23 keys, so its key change needs a sandboxed `Module:Arcade` edit with a go, module before data.
- **Caps the game sets and no fact reads are pending, and the limit rises by exactly those.** The harp's and jars' purchase cap (`CanWeAfford_Harp`, `CanWeAfford_Jar`: `9 > count`), an amplifier's top level (`AmpStoneMAX`) and the Kaipu cap (`min(105, HolesBuildings.length)`) are `pending(..., why="fact: ...")` in the repository that runs each rule, listed in the Hardcoded log; `pending_constants` rises from 57 by that count and no more. Why: reading them is a facts task (fact readers are not this task's), and a page option would label a game cap as the bot's own.

## Repositories carry no hand work either (the maintainer, 2026-10-30)

From the review of the Arcade pilot: every Arcade file reaches zero on every list, the repository shortcuts included (hand joins, rows re-keyed by hand, untyped reads, number formatting).

- **A composed row key is a pattern on the declaration**: `row_key="Bonus {position}"`, `row_key="{tier}:{id}"`, over the row's fields and its position. Export keys stay as they are, so the changelog and History stay continuous.
- **An override table is joined by `JoinOverride`**: a join whose source is an override file's table, keyed by one of its fields, inside a `Combined`; its claim (each override row names a row the build has, and each row has its override row) is checked on every build and reported.
- **The levels past the gold balls publish the rule's value**: the first bonus's `ArcadeBonus` at each tested level, with and without the companion; `Module:Arcade` divides by that bonus's curve, which the page carries. The repository is declared (`Tested` rows joined by level); `multiplier` becomes the rule's value on the data page, with a sandboxed module edit.

## The Arcade's last hand work (the maintainer, 2026-10-30)

- **A unit lives in its type; a conversion is named.** No raw scaling by 100, 1000, 60 or 3600 in repositories, models or subjects: a percent becomes a fraction only through `Percent.to_fraction` (`models/_core/units.py`), whose docstring says what the game's number means.
- **A row's derived game value is a computed field on its model**, published by the writer: the bucket rewards' item shares (`ArcadeGrant.shares(chance)`) on the Combined of the draws and the grants.
- **A fact's map of lists is read by a declaration**: `FactGroups(fact, field, model, group=...)`, its rows tagged with their group, as `GroupedSection` reads a section; no lookups into a fact's dicts in a build.
- **The guards count** a raw unit scaling, a model rebuilt field by field from another row, and a lookup into a fact's dicts in a build, per file and kind, today's cases listed, only falling.

## The Bonuses pilot's reads, formulas and rows (the maintainer, 2026-10-30)

- **A row gives its bonus by its type.** Each row model a bonus is read from declares its bonus face as typed fields or properties (name, text, curve, marks, fixed amount) behind one Protocol; `BonusEntryRepo` reads that face. The field-path reading of `bonus_reads.toml` (name patterns, curve paths over exported rows) is not kept; page, family and icon stay in `overrides/wiki/`. Why: the path language is an untyped read of every system, which no list allows.
- **A bonus the game gives as a formula publishes the formula.** The Lamp's marks and the Fountain's `$` are the game's formulas on `L` (`LampBonuses`, the Fountain's fill) as strings in `marks` and `dollarCurve`; `Module:Bonuses` draws a string as a formula fill, as `Module:Caverns` does. One sandboxed module edit at the second stop.
- **A Combined repository's row is declared beside it**, named `<Combined>Row` (as `typed_core.md` rules); the pilots' rows in `models/` move back beside their repositories.

## The Arcade's earlier wordings (the maintainer, 2026-10-30)

- **A field's earlier values are a repository**: `FieldHistory` (`repos/_core/field_history.py`), declared once per field (`ArcadeEffectHistory`: `ArcadeBonusRepo.effect`), one row per row key and the build that changed it. A build's history is the build before's exported history plus the one stored change between them; where the build before exported none, it is worked out the same way back to the first build. Why: what the game said before a build is game data; the pair list no longer comes from a wiki file.
- **Every rewording is kept, by build.** 1.05's `+{% Breed Pet DMG` (Bonus 30) joins 1.23's fourteen. The rotation numbering stays the wiki's: `overrides/wiki/arcade_rotations.toml`, read only by the subject, adds `through` where it dates the build; an undated entry has `build` and no `through`, and a `rotation=` call never draws it. Why: `Arcade/Gold Ball Shop Rotations` (11 calls, rotations 55 to 74) is the one article and asks by rotation, which the game never numbers.
- Override models stay in `models/overrides/` (`file_models` reads that package); the rotation row joins its file model there.

## The Bonuses names (the maintainer, 2026-10-31)

- **`BonusEntryRepo` holds game names only**, each bonus keyed by its source (repository, key, slot), with the face its row gives (`models/_core/bonus_face.py`: `BonusFace`, `GivesBonus`, `face_of`; the common shape is a `name` field and `BonusCurved.bonus_curve`). The wiki's labels (`Bonus Ballot`), name patterns (`{name} Statue`), title case and the telling apart of shared names are the subject's (`core/wiki/bonus_display.py`), which keys the data page as before. Why: a name as the wiki writes it is not game data.
- **A row's `bonus_curve` is its bonus.** Where a system's old read named no curve and the row's type holds the game's (Jelly Operation's upgrades: `UpgradeQTY`, as Sushi's), the page gains it (36 rows on 1.24): the game says it.

## The Bonuses pilot's wiki side (the maintainer, 2026-10-31)

- **`views/` holds the wiki-side data several pages or the machinery read** (`subject-pipeline.md`, "The wiki-side layer"): `views/item_titles.py`; `views/plumbing/bonus_index/bonus_names.py` (`BonusRows`: each bonus under the name the page lists it by, its system's words, family and page, told apart; read by Bonuses, Upgrade Vault, Divinity and max levels) and `bonus_display.py` (a bonus's page words, a stat's list by name). A view imports no `core/wiki` or `subjects`; what needs `Source`, pictures or the writer is `core/wiki/bonus_grants.py`. The one-page `BonusVials` stays beside the Bonuses subject.
- **Twins and groups are the page's**: the repository lists every bonus by key, the first grant of each; the page drops two that show the same name and words (a trophy and its replica), and a group left with one member.

## The bonus names under the views guard (the maintainer, 2026-10-31)

- **A view's rows are its own data, never another repository's rows re-keyed.** `BonusRows` holds one `BonusName` per bonus (its told name, base, system, family, page), keyed by the bonus's key in `BonusEntryRepo`; the Bonuses page publishes `BonusEntryRepo` through `Keyed(key="name")`, so the told name keys the page. `BonusRows.under` is the bonus each listed name stands for (of two told apart to one name, the later). Why: main's views guard counts a view that lists a repository's rows again under new keys as a hand join and re-keyed rows; the names are what the view adds.
- A worn item's words (its stats, numbers written) are `core/wiki/bonus_grants.py`'s, with a group's label; a view compares worn twins by the raw amounts. Why: a view writes no number.

## The Bonuses' joins and pictures (the maintainer, 2026-10-31, from the review of a8aa82ccd)

- **A Shown row only adds display columns; its joins are declared.** The bonus's told name, system, family and page come from a view that joins: `BonusEntryRepo`'s row with `BonusRows`' `BonusName` by the bonus key (a `Combined` with `Join`, the view as a source), published by `Keyed(key="name")`. `Shown` is typed (`Shown[BonusEntry]`, `Shown[StatList]`): no `row_as` casts. A stat's `groups` and `places` are row models, not `dict[str, Json]`; `vial_sprites()` leaves the row.
- **The picture index is a view, not machinery.** `core/wiki/picture_index.py` moves to `views/`; a row's picture is joined from it as any other view's row. Why: it is wiki-side data several pages read, and core/wiki is machinery only.
- **A page's own logic sits beside its subject.** `core/wiki/bonus_grants.py` leaves core/wiki: what one page reads goes beside `subjects/all_systems/bonuses.py`, what several read to `views/`. The subject imports through the place index and `declare as d`.

## The Bonuses' joining view, pictures and shared rows (the maintainer, 2026-10-31)

- **A join of repositories and views is a `JoinedView`**: a View built from `primary` and `joins` as a `Combined` is (the same `Join`, the same row checks), never exported or stored. Its sources are repositories and views only; a rule join is refused. The Bonuses' is `BonusListing(JoinedView[BonusListingRow])` in `views/plumbing/bonus_index/`. Why: `views/` declares no `Combined` (a game read), `repos/` imports no view, and a `Combined` is exported, which would put the wiki's told names in the changelog.
- **A row's picture is joined from one generic view**: `RowPictures`, a View over the picture index keyed `Repository|key`; `Join.on` takes a pattern over the primary's fields (`Join(RowPictures, on="{repository}|{key}")`). Why: every page's view joins pictures the same way, with no lookup in a build.
- **The bonus rows several pages draw are one shared `Shown` row in `subjects/_core/`** (`BonusDrawn`, over `BonusListingRow`), read by Bonuses, Upgrade Vault and Divinity; `max_levels.py` leaves core/wiki for the subject that publishes it, or reads the view's rows without words. The data pages are unchanged. Why: the worn item's words write numbers, which no view does.

## One Section, one Join (the maintainer, 2026-10-31)

- **A section is read by one `Section`, its shape an option**: by position (none), `keyed=True`, `grouped=True` (with `group=`), `one=True` (with `optional=True` for a later patch), `entries=(...)`. Overloads give each option its typed rows; the classes behind it are the machinery. Every declaration is converted in this task by a scripted rewrite, proved by identical exports. `FactGroups`/`FactEntries` stay a pair: their input is a fact record, not a section.
- **A join is one `Join`, of a repository, a rule or an override file**: an override file's table with its per-build claim sits in `joins` beside the rest, the Combined telling it by its type; `JoinOverride` and `overrides=` go once their two uses are converted.

## What the stat formulas read (the maintainer, 2026-10-31)

- `bonus_terms.toml` goes. `BonusTermRepo` (`repos/plumbing/bonus_index/`) holds what the formulas' code reads. Its rows come from a code fact that reads which list each called block's branch indexes by its key argument; the registry's declared sections give the repository for that list. The file keeps only what the code cannot show, checked against each build, and only shrinks.
- No field names in any file: how a row is read is a `TermRow` protocol on its model, with position and key defaults.
- The terms that are no bonus are code: a declared tuple in `core/bonuses/vocabulary.py` beside `GUARD_CALLS`.
- Design note: `.claude/context/drafts-W115/bonus-terms-design.md`.

## What the game totals over worn items (the maintainer, 2026-11-02)

- **The worn stats are an enum named by the game's item fields**: `WornStat` (`STR`, `AGI`, `WIS`, `LUK`, `Defence`, `Weapon_Power`), each naming its `EquipBlock` field, its label the spaced value. A check per build refuses a `TotalStats` branch that reads an item field the enum lacks, and a value no branch reads.
- **An item is worn when the game's slot list takes it**: `CustomLists.EquipmentTypeReq` rows 0 and 1, the rows `TotalStats` sums over `EquipmentOrder`, read by a repository; the hand list of item types that are not worn goes. DNA splicers (a tool slot) count. **The trophy and nametag replicas do not** (the maintainer, later the same day): they are cosmetic, one replica toggled to show another trophy or nametag, and add nothing; `WornItemRepo` leaves out the `Replica Trophy` and `Replica Nametag` types and refuses a build that has neither.
- **A slot `TotalStats` skips while a system is on is counted and marked**: the trophy and nametag slots (`GalleryBonusSystemON`), the premium hat slot (`PremHatBonusesSystemON`) and the cape slot (`CapevineBonusesSystemON`), each slot's switch read from the code; the Bonuses page notes the condition on those items. Why: the game sums them only while the system is off, and the reader decides which applies.
- **Dungeon items count, marked "in a dungeon"**, for the stats other than Power; **Weapon Power follows the game's rule**: row 0 only, an item whose name holds one of `PowerSuffixes` left out (the dungeon weapons leave it), the rule read from the code.
- **A condition is words after the worn item's stats** on the Bonuses page ("(not while the Gallery bonus system is on)"); no new data key, no module edit.
- **Every stat `TotalStats` sums is a `WornStat`** (ruled the same day, after the loop was read whole): the fourteen `TotalStats` rules that read `TotalStatsDN`, i.e. the six above plus `Accuracy` and the seven skill powers (`Mining_Power` ... `Dung_Power`). A power stat sums the `Weapon_Power` column. In row 0 an item counts for the first `PowerSuffixes` word its name holds, or for `Weapon` where it holds none; in row 1, for the word at its slot. So the dungeon weapons give `Dung_Power`, and a skill armour piece gives its skill's power. No item carries `Accuracy` (`EquipBlock` refuses an undeclared key).
- **A gate's words name the system**: "(not once the Gallery is unlocked)", "(not once the Hat Rack is unlocked)", "(not once the Cape Vine is unlocked)"; a dungeon item's, "(in a dungeon)". The words are kept by switch beside the Bonuses rows (`subjects/_core/bonus_shown.py`), and a switch without words fails the page.

## How the Bonuses page tells apart bonuses of one name (the maintainer, 2026-11-02)

- **Never an internal name.** No listed name carries a key (`EquipmentRings28`, `NjTr2`, `0:5`).
- **The same name and the same words, at the same slot, are one bonus**, with one row and one name: a trophy and its replica, identical items. Words are the bonus's text, and for a worn item what it adds and when.
- **Where a name is still shared**, a qualifier is added in turn, each only where it differs among those sharing the name: the item's type (`Ring`); the system's words (Upgrade Vault against Gem Shop); the row's own words where its model gives them (`LabelledRow.row_label`, e.g. a bubble's cauldron); then a number in the game's order.


## A term's key from the code it calls (the maintainer, 2026-11-02)

- **The stat formulas read every block a stat block calls**, to the last call, and follow a block that hands the keys it has no branch for to another (`Holes` to `Holes2`).
- **The code gives a call term's key; the file names the repository.** The code cannot choose the repository where several read one list (`ResearchStuff.Grid_Bonus`'s list has 25 readers). A `bonus_terms.toml` source leaves `key` out wherever the called branch indexes a list of its repository by one argument set (`core/bonuses/code_keys.py`). A source that still writes it is reported, so the file only shrinks. A source with no key in either is left out and reported, never read as key 0.
- An argument the branch reassigns, or reads only through another lookup (`GodsInfo[Divinity[t]]`), does not index the list.
- **A save read gets its source where code indexes the save beside a game list** (ruled 2026-11-03). **A save read nothing names is reported**: it is an unresolved "no source" term of its stat, never skipped silently. Its notes row stays "Not yet read from the game", and the file does not grow. A save that is context, not a bonus (skill levels, the current map, worn items), is a working term with its reason (`core/bonuses/vocabulary.py`).

## One Rule for the rule kinds (the maintainer, 2026-11-03)

- `Priced`, `Stepped`, `Tested`, `At` and `Summed` fold into one `Rule(fact, rule, over=…, args=…, arguments=…, shown=…, mode=Mode.…, field=…)`. `Mode` names what the page input does: `PRICED` (none), `AT` (at the row's `field`), `SUMMED` (summed from 0 to the row's `field`), `TESTED` (each value the code tests it equal to), `STEPPED` (a save slot at a step, `field` the slot). One field name, `field`, serves every mode. The old names point on until their 29 uses are converted.

## The rollout's first area: enemies and items (the maintainer, 2026-11-03)

- **A key may move within a row where the parsed page is equal.** A `Shown` column and a joined field come after the repository's own fields, so a page whose wiki column sat mid-row keeps every key and value with that key last (Vendors' `vendor_file`). The proof shows only that move.
- **Wiki shaping one page reads is a `Shown.of` in that page's subject**, calling the library and the override files; a view is for shaping several pages read. Game shaping is a repository's.
- **A top-level list of rows is one library block, `d.Listed`**, its count under `_generated`: the Cargo pages (`Item`, `ItemSource`, `ItemUses`, `ItemExtras`, `Enemy`) become declared subjects with byte-identical output.
- **A roll the game draws by a formula is read by its fact's shape**: the `item_uses` roll leaf gives a stepped amount's base, ratio, scale and power, with its check; no subject reads game code with a regex.
- **Enemy loads to the same data** (the maintainer, 2026-11-03): its keys move later within rows (joined and `Shown` columns last) and whole floats are written as integers; the parsed page is equal, and that is accepted. The other Cargo pages stay byte-identical.

## Modules out of their places at the merge (the master, 2026-12-16)

- **The branch moves no module to its place before it merges.** `test_every_module_sits_in_its_place` stays red, as it is on main: the merge-ready note gives the count of moves the plan lists (266 on the branch, 78 on main). `move-places` runs on main as work of its own, once no other branch has files in flight.
