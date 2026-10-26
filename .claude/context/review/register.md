# Manageability register

Review only: what makes the package hard to manage, ranked by payoff within each section, for the maintainer to rule on before any fix. Measured on `main` at `26ebaae5` (2026-10-26), with the 1.22 sections and bundle (`archive/bundles/49a106e5ea60.js.gz`). Nothing in the package was changed.

## Summary

| Section | Findings | High payoff |
| --- | ---: | --- |
| 1. Repetition | 9 | R1 `said()` copies, R2 underscore replacers, R3 parse-tree helpers |
| 2. Hardcoded values | 7 | H1 the bonus system's typed values, H2 the 79 pending constants, H3 world names typed in 8 places |
| 3. Overrides | 6 | O1 one README per folder, O2 126 files without a stated check, O3 overrides the game now holds |
| 4. Long files | 6 | L1 the size test and its exception list, L2 the ten largest files |
| 5. Layout | 3 | E1 the `area/system/` tree for repositories and models |
| 6. Folders | 4 | F1 `item-pages/` and `.claude/scratch/` have no reader |
| 7. The bot docs | 3 | G1 no `CLAUDE.md` exists; the knowledge index |

**Fix order** (each a separate task, each proven by identical output: the newest build's export byte-for-byte and every `wiki-data --only` page's JSON equal before and after):

1. **Shared pieces first** (R1, R3, R4, R5, R7, R8, R9): small, behaviour-preserving, and every later task reuses them.
2. **The size test** (L1) with today's 138 files (114 package, 24 tests) named as exceptions, so nothing new grows past 400 lines while the splits run.
3. **Folders and docs** (F1–F4, G1–G3): rulings only, no code; cheap, and they shorten every later brief.
4. **Overrides** (O1, O2, then O3–O6): the READMEs and header test first, then each game-held override replaced by a read.
5. **Hardcoded values** (H1–H7): the bonus system, the pending constants, world names.
6. **Core splits** (L2–L4): `core/` is not moved by the layout change, so it splits first.
7. **The layout move** (E1–E3), one area per task, after the core splits and before any repository or subject split.
8. **Repository, model and subject splits** (L5) in their new places.

**Decisions for the maintainer** are marked **Decide:** in the findings: R1 (which text form), R4 (`.10g` or positional), R6 (Lua helpers: when to edit), H3 (which spelling of World 2), E1 (where repositories declared in `facts/` go), E2 (subjects' place), F1–F4 (each folder), G1–G3 (the docs shape), O3 (each game-held override).

## Coverage

Every folder in scope, its file count (Python, Lua, CSS and override TOML files), the finding blocks that name a file in it, and its rows in the long-file and override tables. A folder with no finding and no row was read and found clean.

| Folder | Files | Finding blocks | Table rows |
| --- | ---: | ---: | ---: |
| `idleonwikibot` | 3 | 2 | 0 |
| `idleonwikibot/core` | 1 | 0 | 0 |
| `idleonwikibot/core/app` | 26 | 1 | 4 |
| `idleonwikibot/core/bonuses` | 9 | 2 | 4 |
| `idleonwikibot/core/cli` | 55 | 4 | 4 |
| `idleonwikibot/core/coverage` | 6 | 1 | 1 |
| `idleonwikibot/core/diff` | 14 | 3 | 8 |
| `idleonwikibot/core/export` | 11 | 2 | 2 |
| `idleonwikibot/core/extract` | 52 | 3 | 10 |
| `idleonwikibot/core/harness` | 5 | 1 | 0 |
| `idleonwikibot/core/logic` | 36 | 3 | 13 |
| `idleonwikibot/core/naming` | 6 | 0 | 1 |
| `idleonwikibot/core/naming/subjects` | 9 | 0 | 1 |
| `idleonwikibot/core/save` | 4 | 1 | 0 |
| `idleonwikibot/core/server` | 8 | 0 | 0 |
| `idleonwikibot/core/sprites` | 6 | 0 | 0 |
| `idleonwikibot/core/store` | 37 | 5 | 7 |
| `idleonwikibot/core/tools` | 2 | 0 | 0 |
| `idleonwikibot/core/tools/assets` | 5 | 0 | 1 |
| `idleonwikibot/core/tools/checks` | 17 | 1 | 3 |
| `idleonwikibot/core/tools/labelling` | 12 | 1 | 1 |
| `idleonwikibot/core/tools/port` | 8 | 0 | 4 |
| `idleonwikibot/core/tools/reports` | 15 | 1 | 5 |
| `idleonwikibot/core/tools/saves` | 5 | 0 | 3 |
| `idleonwikibot/core/tools/scenes` | 4 | 2 | 2 |
| `idleonwikibot/core/wiki` | 83 | 11 | 11 |
| `idleonwikibot/facts` | 4 | 0 | 0 |
| `idleonwikibot/facts/arcade` | 4 | 0 | 0 |
| `idleonwikibot/facts/dungeons` | 7 | 2 | 1 |
| `idleonwikibot/facts/enemy` | 5 | 2 | 1 |
| `idleonwikibot/facts/item` | 5 | 2 | 1 |
| `idleonwikibot/facts/misc` | 65 | 3 | 6 |
| `idleonwikibot/facts/shapes` | 17 | 1 | 4 |
| `idleonwikibot/facts/weeklyboss` | 4 | 0 | 0 |
| `idleonwikibot/facts/world1` | 3 | 0 | 0 |
| `idleonwikibot/facts/world2` | 11 | 1 | 0 |
| `idleonwikibot/facts/world3` | 12 | 1 | 0 |
| `idleonwikibot/facts/world4` | 15 | 0 | 0 |
| `idleonwikibot/facts/world5` | 12 | 0 | 0 |
| `idleonwikibot/facts/world5/hole` | 13 | 2 | 1 |
| `idleonwikibot/facts/world6` | 17 | 1 | 0 |
| `idleonwikibot/facts/world7` | 40 | 2 | 1 |
| `idleonwikibot/facts/world7/spelunking` | 3 | 0 | 0 |
| `idleonwikibot/models` | 5 | 4 | 1 |
| `idleonwikibot/models/arcade` | 8 | 2 | 0 |
| `idleonwikibot/models/card` | 2 | 2 | 0 |
| `idleonwikibot/models/common` | 4 | 2 | 0 |
| `idleonwikibot/models/dungeons` | 18 | 2 | 0 |
| `idleonwikibot/models/enemy` | 15 | 2 | 0 |
| `idleonwikibot/models/enums` | 19 | 2 | 0 |
| `idleonwikibot/models/equinox` | 4 | 2 | 0 |
| `idleonwikibot/models/item` | 29 | 2 | 0 |
| `idleonwikibot/models/item/specific` | 25 | 2 | 0 |
| `idleonwikibot/models/misc` | 106 | 2 | 0 |
| `idleonwikibot/models/npc` | 8 | 2 | 0 |
| `idleonwikibot/models/server` | 12 | 2 | 0 |
| `idleonwikibot/models/talent` | 12 | 2 | 0 |
| `idleonwikibot/models/weeklyboss` | 8 | 2 | 0 |
| `idleonwikibot/models/world1` | 7 | 2 | 0 |
| `idleonwikibot/models/world2` | 19 | 2 | 0 |
| `idleonwikibot/models/world3` | 26 | 2 | 0 |
| `idleonwikibot/models/world4` | 35 | 2 | 0 |
| `idleonwikibot/models/world5` | 29 | 2 | 0 |
| `idleonwikibot/models/world5/hole` | 32 | 2 | 0 |
| `idleonwikibot/models/world6` | 32 | 2 | 0 |
| `idleonwikibot/models/world7` | 69 | 2 | 0 |
| `idleonwikibot/models/world7/spelunking` | 11 | 2 | 0 |
| `idleonwikibot/overrides/archive` | 1 | 1 | 1 |
| `idleonwikibot/overrides/layout` | 6 | 4 | 6 |
| `idleonwikibot/overrides/names` | 25 | 3 | 25 |
| `idleonwikibot/overrides/names/save_indexes` | 37 | 1 | 37 |
| `idleonwikibot/overrides/names/section_indexes` | 28 | 1 | 28 |
| `idleonwikibot/overrides/sprites` | 3 | 1 | 3 |
| `idleonwikibot/overrides/tables` | 25 | 4 | 25 |
| `idleonwikibot/overrides/wiki` | 18 | 3 | 18 |
| `idleonwikibot/repos` | 16 | 6 | 2 |
| `idleonwikibot/repos/arcade` | 10 | 2 | 0 |
| `idleonwikibot/repos/bonusmap` | 5 | 2 | 0 |
| `idleonwikibot/repos/card` | 2 | 2 | 0 |
| `idleonwikibot/repos/dungeons` | 17 | 3 | 0 |
| `idleonwikibot/repos/enemy` | 12 | 2 | 0 |
| `idleonwikibot/repos/equinox` | 4 | 2 | 0 |
| `idleonwikibot/repos/item` | 30 | 4 | 1 |
| `idleonwikibot/repos/item/sources` | 6 | 3 | 1 |
| `idleonwikibot/repos/misc` | 105 | 7 | 3 |
| `idleonwikibot/repos/misc/upgrades` | 7 | 2 | 0 |
| `idleonwikibot/repos/namedlist` | 4 | 2 | 0 |
| `idleonwikibot/repos/npc` | 7 | 4 | 0 |
| `idleonwikibot/repos/server` | 12 | 2 | 0 |
| `idleonwikibot/repos/talent` | 15 | 4 | 1 |
| `idleonwikibot/repos/weeklyboss` | 7 | 2 | 0 |
| `idleonwikibot/repos/world1` | 7 | 3 | 0 |
| `idleonwikibot/repos/world2` | 20 | 2 | 0 |
| `idleonwikibot/repos/world3` | 30 | 4 | 0 |
| `idleonwikibot/repos/world4` | 32 | 4 | 0 |
| `idleonwikibot/repos/world5` | 33 | 3 | 0 |
| `idleonwikibot/repos/world5/hole` | 37 | 2 | 0 |
| `idleonwikibot/repos/world6` | 29 | 2 | 0 |
| `idleonwikibot/repos/world7` | 74 | 5 | 0 |
| `idleonwikibot/repos/world7/spelunking` | 13 | 3 | 0 |
| `idleonwikibot/subjects` | 104 | 13 | 4 |
| `idleonwikibot/subjects/caverns` | 10 | 4 | 0 |
| `idleonwikibot/subjects/events` | 4 | 5 | 1 |
| `idleonwikibot/subjects/royal_armory` | 2 | 2 | 0 |
| `idleonwikibot/subjects/spelunking` | 6 | 3 | 0 |
| `tests` | 399 | 4 | 24 |
| `wiki` | 143 | 7 | 0 |

Outside the package scope, also named: `.` (1), `.claude/context` (2), `.claude/scratch` (1), `.claude/standards` (3), `docs` (1), `idleonwikibot/overrides` (1), `item-pages` (1), `outside_data` (1), `reports` (1).

107 folders, 2556 files; 11 read and found clean: `idleonwikibot/core`, `idleonwikibot/core/server`, `idleonwikibot/core/sprites`, `idleonwikibot/core/tools`, `idleonwikibot/facts`, `idleonwikibot/facts/arcade`, `idleonwikibot/facts/weeklyboss`, `idleonwikibot/facts/world1`, `idleonwikibot/facts/world4`, `idleonwikibot/facts/world5`, `idleonwikibot/facts/world7/spelunking`.

## 1. Repetition

### R1. `said()`: 37 local copies beside `GameText`
Files: idleonwikibot/subjects/*, idleonwikibot/subjects/caverns/values.py, idleonwikibot/models/types.py
Now: 32 subjects define `said(text)` as `(text.raw if GameText else str(text)).replace("_", " ")`; 3 more add `.strip()` (`area.py`, `dungeon.py`, `post_office.py`); 2 use `str(text).replace("_", " ")` (`caverns/values.py`, `equinox.py`); 4 define `_said` the same way (`anvil.py`, `atom_collider.py`, `portal_requirements.py`, `the_rift.py`). 41 functions, 3 bodies. None equals `str(GameText)`: `despace` also turns `|` into a space and strips, `said()` keeps both.
After: one function in `models/types.py` beside `despace`, the form the subjects use (underscores only), e.g. `spaced(text)`, and `GameText` exposing it as a property. Every subject imports it.
Payoff: high. 41 copies of one rule; the next subject copies a 42nd.
Effort: S
Risk: none if the shared form is `said()`'s exact body. **Decide:** keep `said()`'s form (pipes kept, no strip), or move the subjects to `str(GameText)`, which changes every row holding `|` or edge spaces; the second needs a wiki diff and a go.

### R2. Underscore-to-space replacements outside `GameText`: 161 in 129 files
Files: idleonwikibot/subjects/*, idleonwikibot/core/wiki/*, idleonwikibot/repos/npc/*, idleonwikibot/repos/talent/*, idleonwikibot/repos/world1/*, idleonwikibot/repos/world4/*, idleonwikibot/repos/world3/*, idleonwikibot/repos/world7/*, idleonwikibot/repos/misc/*, idleonwikibot/facts/world7/*, idleonwikibot/facts/misc/*, idleonwikibot/facts/world3/*, idleonwikibot/core/cli/*, idleonwikibot/core/store/npcs.py, idleonwikibot/subjects/bonuses.py
Now: `.replace("_", " ")` 161 times (a regex over every `.py` in scope): subjects 78, repositories 39, `core/wiki` 14, facts 13, the rest 17 across 13 folders (3 in tests). A repository that replaces underscores is holding a field its model should declare as game text.
After: a repository's field is `GameText` (or the despaced type) in its model; code that needs the spaced form calls R1's function. A test (the merge review's "Nothing repeated") fails on a new `.replace("_", " ")` outside `models/types.py`.
Payoff: high. The largest repeated pattern in the package; it also hides model fields typed `str` that are game text.
Effort: M (one task per layer)
Risk: a model change alters the exported TypeScript type of a field (`string` → `GameText`); prove with the export byte-compare and declare `format: true` where a field's shape changes.

### R3. Parse-tree helpers re-written in 48 places
Files: idleonwikibot/core/extract/code_literals.py, idleonwikibot/core/extract/evaluate.py, idleonwikibot/core/extract/grants.py, idleonwikibot/core/extract/mbs_types.py, idleonwikibot/core/extract/packed_codes.py, idleonwikibot/core/extract/save_keys.py, idleonwikibot/core/extract/indexes.py, idleonwikibot/core/extract/writes.py, idleonwikibot/core/save/dating.py, idleonwikibot/core/harness/inject.py, idleonwikibot/core/logic/dispatch.py, idleonwikibot/core/logic/handlers.py, idleonwikibot/core/logic/canonical_build.py, idleonwikibot/core/logic/run_rule.py, idleonwikibot/core/logic/inputs.py, idleonwikibot/core/tools/checks/distortion.py, idleonwikibot/core/wiki/rule_formula.py, idleonwikibot/core/coverage/*, idleonwikibot/facts/misc/*, idleonwikibot/facts/dungeons/*, idleonwikibot/facts/world2/*, idleonwikibot/facts/enemy/boss_rules.py, idleonwikibot/facts/item/anvil_recipe_unlocks.py, idleonwikibot/facts/world5/hole/justice_rules.py, idleonwikibot/facts/world6/*
Now: identical bodies, by normalised AST: a node's text from the source bytes (`_text(node, source)`, 6); a node's own text decoded (`_text`/`_name`/`text_of`/`text_of_bytes`, 14, in 3 null-handling variants); a field child that raises `FactNotFound` (`_field`, 11, in 2 wordings); the operator type (`_operator`, 4); `text_of` or `""` (`_said`, 4); unwrapping parentheses (`_unwrapped`/`_bare`/`_unparenthesized`/`unwrap`, 4); call arguments without comments (`_arguments`, 3); a recursive `walk` (3). `core/extract/code_literals.py` already has `text_of`, `text_of_bytes`, `unwrapped`, and a private `_field`.
After: one module of node helpers, `core/extract/nodes.py` (`text`, `own_text`, `field`, `operator`, `arguments`, `unwrapped`, `walk`), re-exported from `code_literals.py` so existing imports hold. `_field` becomes public there.
Payoff: high. Every hand reader and every logic pass needs these; the guide already points readers at `code_literals.py`, and the copies show it is not found.
Effort: S
Risk: the `FactNotFound` message differs between the two `_field` wordings; a fact refusal's text changes. Prove with `facts-history` output equal except those messages, listed.

### R4. Number writing: 15 Python functions, 31 Lua modules
Files: idleonwikibot/subjects/*, idleonwikibot/subjects/events/*, idleonwikibot/core/diff/*, idleonwikibot/core/store/*, idleonwikibot/repos/misc/*, idleonwikibot/subjects/big_fish.py, idleonwikibot/subjects/classes.py, idleonwikibot/core/wiki/numbers.py, wiki/Module_Alchemy.lua, wiki/Module_BitDisplay.lua, wiki/Module_CardTable.lua, wiki/Module_Caverns.lua, wiki/Module_Arcade.lua, wiki/Module_GameTable.lua
Now: `f"{v:.10g}"` as `_figure`/`_number`/`number` (8, 7 in subjects); `int(n) if n.is_integer() else n` as `_number` (5: `core/store`, `repos/misc`, 3 in `subjects/events`); `.14g` as `_plain` (2). `core/wiki/numbers.py` has `positional` and `readable`, which no subject uses. In Lua, 11 modules define a local `figure`, 4 with the identical `string.format('%.10g', value)` body, and 31 modules write `%.10g`; `commas` is in `Module:Arcade` and `Module:GameTable`. The guide: `%.10g` writes small values as exponents, which `Numdisplay` refuses.
After: Python: `numbers.figure(value)` and `numbers.whole_or_float(value)` in `core/wiki/numbers.py`. Lua: `T.figure` and `T.commas` in `Module:GameTable`, used by subject modules as they are next edited.
Payoff: high. A number that reaches `Numdisplay` as `2e-09` breaks a page; 15 functions and 31 modules can produce it.
Effort: S (Python), M (Lua, through wiki edits)
Risk: **Decide:** keep `.10g` (identical output) or write positionally (`positional`), which changes any value now written as an exponent. The Lua side edits the wiki's modules: each needs a go, and `Module:GameTable` is saved once, last.

### R5. `_listed`: 4 copies of `effect_notes.listed`
Files: idleonwikibot/subjects/*, idleonwikibot/core/wiki/effect_notes.py
Now: 4 subjects define `_listed(names)` ("a, b and c"); `core/wiki/effect_notes.py` has `listed`, which also handles one or no name.
After: the subjects import `listed`; it moves to a words module (`core/wiki/words.py`) if a third user appears outside notes.
Payoff: medium. Small, but the pattern (a library function nobody finds) is the one the review gate is for.
Effort: S
Risk: `_listed([])` raises today; `listed([])` returns `""`. No subject passes an empty list on 1.22 (the dry run proves it).

### R6. Lua argument helpers: 17 copies of `value`
Files: wiki/Module_Arcade.lua, wiki/Module_Companion.lua, wiki/Module_Gemshop.lua, wiki/Module_Item.lua, wiki/Module_ItemExtras.lua, wiki/Module_ItemRecipe.lua, wiki/Module_ItemSource.lua, wiki/Module_ItemUses.lua, wiki/Module_NPC.lua, wiki/Module_NPCDialogue.lua, wiki/Module_Quest.lua, wiki/Module_RoyalArmory.lua, wiki/Module_Spelunking.lua, wiki/Module_SushiStation.lua, wiki/Module_Talent.lua, wiki/Module_TalentTab.lua, wiki/Module_Tome.lua, wiki/Module_Area.lua, wiki/Module_Bosses.lua, wiki/Module_Caverns.lua, wiki/Module_Enemy.lua, wiki/Module_ItemDetails.lua, wiki/Module_StarSigns.lua, wiki/Module_ItemBox.lua, wiki/Module_ItemRows.lua, wiki/Module_ItemTable.lua, wiki/Module_Notes.lua, wiki/Module_GameTable.lua
Now: the body `if one == nil then return '' end return tostring(one)` in 17 modules (16 define a local `value`); a local `given` (nil for `''`) in 7 modules, 3 with one body, `Module:GameTable`'s among them; a local `blank` in 5, 3 with one body. 28 of 134 local Lua modules do not load `Module:GameTable`.
After: `T.text`, `T.given`, `T.blank` in `Module:GameTable`; each module drops its copy when it is next edited for another reason.
Payoff: medium. Lua is the wiki's after its first write, so this saves future editors, not the bot.
Effort: M
Risk: every edit is a wiki write with a go; item modules are read by thousands of pages, so each is saved once. **Decide:** fold now as one batch, or only when a module is next touched.

### R7. Test fixtures copied per file
Files: tests/*
Now: a module fixture `v122` returning `cut()` in 13 files (plus `build`, `v122_lenient`: 15 bodies); a tmp-archive `build` maker in 8 files; `_page` (5) and `source` (4) fixtures; test helpers `raw`, `raised`, `_pixel` (3 each). 74 test files type a build label (`"1.20"` 164 times, `"1.21"` 135, `"1.22"` 221, `"1.23"` 42); most label synthetic archives, and the 13 `v122` fixtures read the cut, not 1.22, under a build's name.
After: `cut_build`, `tmp_build`, `page_of` and `source_of` in `tests/conftest.py`; the fixture names carry no build number (the guide: no test names a build).
Payoff: medium. 41 copies; the build-named fixtures read as build-pinned tests and invite build-pinned expectations.
Effort: S
Risk: none to output; the touched tests run before and after with the same results.

### R8. Picture and naming helpers copied in `core/`
Files: idleonwikibot/core/wiki/*, idleonwikibot/core/export/*, idleonwikibot/core/store/*, idleonwikibot/repos/misc/*, idleonwikibot/core/cli/*, idleonwikibot/core/tools/labelling/*
Now: `_png` (image to PNG bytes) 3 in `core/wiki`; `_open` (an export image by name) 4 in `core/wiki`; `_stem` (a path's stem) 3; `snake` (CamelCase to snake) 3.
After: `core/wiki/files.py` holds `_png` and `_open` (the picture index's neighbours); `_stem` and `snake` go to `core/text.py`, a module of the bot's own string helpers (not game text).
Payoff: low
Effort: S
Risk: none; pure functions with identical bodies.

### R9. `_noted`: 3 copies in subjects
Files: idleonwikibot/subjects/*, idleonwikibot/core/wiki/subject.py
Now: 3 subjects add a `dollarNote` from `fill_note(shows, doubled_by)` with the identical body.
After: a `Table` option or a helper in `core/wiki/subject.py` beside `fill_note`.
Payoff: low
Effort: S
Risk: none.

## 2. Hardcoded values

### H1. The bonus system's typed values
Files: idleonwikibot/subjects/bonuses.py, idleonwikibot/core/bonuses/places.py, idleonwikibot/core/bonuses/text_effect.py, idleonwikibot/core/bonuses/terms.py, idleonwikibot/core/bonuses/marks.py, idleonwikibot/core/bonuses/stacking.py, idleonwikibot/core/bonuses/resolve.py, idleonwikibot/core/bonuses/flow.py, idleonwikibot/core/bonuses/unread_rows.py
Now (`subjects/bonuses.py`, 738 lines; `core/bonuses/`, 2,697 lines in 9 files):
- `MONUMENT_HALF = 250`, `MEASUREMENT_HALF = 100`, `DIVINITY_HALF = 60` (`bonuses.py:545`): pending constants; each is the constant of a game rule (`250 + level` in `MonumentROGbonuses`, `100 + level` in `MeasurementBaseBonus`, `60 + level`). **Needed, readable**: through `run_rule` or a shape on those rules.
- `VIAL_CAULDRON = "Vials"` (`bonuses.py:163`): a cauldron's name, also row 5 of `tables/cauldrons.toml`. **Read** from the cauldron list (O3).
- `VIAL_BOTTLE`, `VIAL_OVERLAY` (`bonuses.py:724`): asset paths. **Read** from the picture index (`exported/<v>/pictures.json`), which the guide makes the one picture source.
- `FILLS` (`bonuses.py:196`): one hand join of `FountainUpgradeFillRepo`, which its comment says copies the join the systems' own pages make (five subjects named). **Shared**: the join belongs to the fill repository (a key it publishes), read by every page.
- `GROWTH`, `STACK_CODES`, `DIVIDING`, `TARGET_WORDS` (`bonuses.py:569–629`): the bot's and the wiki's vocabulary. **Needed**; `TARGET_WORDS` is the wiki's wording and moves to `overrides/wiki/`, the other three stay as the bonus list's declared codes.
- `place_label` builds "World N" and `place_icon` types `Quest Icon World{n}` (`bonuses.py:551–578`): **read** world titles from `places.world_names()` and the icon from the picture index.
- `HOLE_MAP = 216` (`core/bonuses/places.py:56`): the Caverns' map index; entry 216 of 1.22's `MapDispName` is `The_Hole`. **Read** by that name.
- `FOUR = ("STR", "AGI", "WIS", "LUK")` (`text_effect.py:62`): says it names stats "as `stat_names.toml` names them". **Read** from `stat_names.toml`.
- `FORMS` (six artifact forms) and `MULTIPLIES` (`text_effect.py:67–68`): the artifact forms' names and text. Not in 1.22's `ArtifactInfo`; "Eldritch" occurs in `ItemNamesLANG`, `JadeUpg` and `RiftStuff`. **Needed** until a shape finds the list the artifact screen draws.
- `DNSM_NAMES`, `GUARD_CALLS = {"Dungon"}`, `ROUNDING`, `RANGES`, `STOPS`, `FUNCTIONS`, `LOOPS`, the comparison maps: names of the game's code identifiers and of JavaScript node types. **Needed**: the bot's reading of code; they stay, declared in one `core/bonuses/vocabulary.py`.
After: 8 values read from the game or the picture index; 4 wiki words in `overrides/wiki/bonus_systems.toml`; the code vocabulary in one module.
Payoff: high. The bonus list is the widest-read data page (`Module:Bonuses`); a typed half-level or map index goes stale silently.
Effort: M
Risk: a read value that differs from the typed one changes the page: that is the point, and the diff is shown before any send. Identical on 1.22 is the proof the read is right.

### H2. The 79 pending constants
Files: idleonwikibot/overrides/tables/constants.toml, idleonwikibot/subjects/*, idleonwikibot/subjects/caverns/*, idleonwikibot/subjects/spelunking/*, idleonwikibot/subjects/events/*, idleonwikibot/repos/misc/*, idleonwikibot/repos/world5/*, idleonwikibot/repos/world7/*, idleonwikibot/repos/item/*, idleonwikibot/repos/dungeons/*, idleonwikibot/repos/npc/*, idleonwikibot/repos/world4/*, idleonwikibot/repos/world7/spelunking/*, idleonwikibot/repos/overrides.py
Now: `constants.toml` declares 373 constants: 204 game claims with a check, 90 bot parameters, **79 pending**. Pending: subjects 58 (top level 49, of which `sailing` 8, `trapping` 4, `minehead` 3, `lab_rotation` 3; `caverns` 6, `spelunking` 2, `events` 1), `repos.world5.gaming_shop_upgrade_repo` 5, `repos.misc` 5, `repos.world7` 4, and 7 in 6 more repository modules.
After: each pending entry becomes a read (a shape or `run_rule`), a game claim with a check, or a bot parameter. `trapping`'s `DAY`, `HOUR`, `SECONDS_PER_MINUTE` are units, not game values: bot parameters today.
Payoff: high. The guard exists; the list only has to shrink, and 79 is the measured backlog.
Effort: L (one task per world)
Risk: a read differing from the typed value changes a page; shown in the diff before a send.

### H3. World names typed in 8 places
Files: idleonwikibot/subjects/anvil.py, idleonwikibot/subjects/tasks.py, idleonwikibot/core/wiki/world_maps.py, idleonwikibot/subjects/bonuses.py, wiki/Module_Anvil.lua, wiki/Module_Bosses.lua, wiki/Module_Enemy.lua, wiki/Module_NPC.lua, wiki/Module_Bestiary.lua, idleonwikibot/repos/places.py, idleonwikibot/overrides/layout/places.toml
Now: `places.world_names()` reads the world titles from `places.toml`. `subjects/anvil.py:106` and `subjects/tasks.py:185` type their own `WORLDS` tuple, spelling "Yum Yum Desert" where `places.toml` has "Yum-Yum Desert"; `core/wiki/world_maps.py:46` types each world's map file; 5 Lua modules type world names (`Module:Bosses` and `Module:Enemy` hold both spellings).
After: Python reads `places.world_names()`; the maps from the picture index. The Lua modules read one list published on a data page (`Module:Worlds/data.json` or the subject that already draws worlds).
Payoff: high. Two spellings of one world are already in the code; World 8 means 8 edits.
Effort: S (Python), M (Lua)
Risk: the two subjects' rows change from "Yum Yum Desert" to "Yum-Yum Desert" if they read the shared list. **Decide** which spelling the pages show; the wiki's page title is "Yum-Yum Desert" per `places.toml`.

### H4. Game names typed in subjects
Files: idleonwikibot/subjects/tasks.py, idleonwikibot/subjects/limited_specials.py, idleonwikibot/subjects/cooking.py, idleonwikibot/subjects/coral_reef.py, idleonwikibot/subjects/windwalker.py, idleonwikibot/subjects/alchemy.py, idleonwikibot/subjects/atom_collider.py, idleonwikibot/subjects/vendors.py, idleonwikibot/repos/world3/worship_prayer_repo.py, idleonwikibot/repos/world7/menagerie_jelly_repo.py, idleonwikibot/core/wiki/omit.py, idleonwikibot/core/wiki/max_levels.py
Now: module-level collections of 3 or more game-looking names (431 literal collections scanned; 15 hold game names): `tasks.SHOP_FILES` (74 picture names), `limited_specials.PICTURES` (32), `cooking.MASTERY_INPUTS` (20), `coral_reef.CORAL_NAMES` (5; "Brain Coral" is in 1.22's `NinjaInfo` and `Spelunky`), `windwalker.CAPTIONS` (12; "Elemental Path" is in `CompassUpg`), `worship_prayer_repo.ZONES` (6; "Goblin Gorefest" is in `RANDOlist`), `alchemy.CAULDRONS` (4; see O3), `atom_collider.FEATURES` (10), `menagerie_jelly_repo.BUILDS` (4), `vendors.VENDOR_FILES`, `omit.NAMED` (22), `max_levels.UNNAMED` (10).
After: names read from the sections that hold them (coral, compass paths, worship zones, cauldrons); picture names through the picture index and `row_pictures.toml`, never a subject's own table.
Payoff: medium. Three of these were checked and found in the 1.22 sections; each is a read waiting.
Effort: M
Risk: a read name that differs from the typed one changes a row; the diff shows it.

### H5. Lua modules type the game's facts
Files: wiki/Module_Anvil.lua, wiki/Module_Bosses.lua, wiki/Module_Enemy.lua, wiki/Module_NPC.lua, wiki/Module_Bestiary.lua
Now: beyond world names (H3), `Module:Bestiary` types each world's header file and caption.
After: from the data page its subject writes.
Payoff: low. The modules are the wiki's; the bot publishes data only.
Effort: S per module, each a wiki write with a go.
Risk: page renders change only in the typed spelling.

### H6. The `850px` breakpoint in 5 rules
Files: wiki/Template_GameTable_styles.css, wiki/Template_Infobox_styles.css, wiki/Template_TOC_styles.css, wiki/Template_Changelog_styles.css, wiki/Template_Caverns_styles.css
Now: `max-width: 850px` 5 times across the stylesheets (the guide's narrow layout); `720px` twice. TemplateStyles takes no variable in `@media`.
After: needed and unchangeable in CSS; centralised by a comment naming the guide's rule at each, and a `wiki-check` line that reports a breakpoint other than 850 px.
Payoff: low
Effort: S
Risk: none.

### H7. Hex colours in stylesheets
Files: wiki/Template_Caverns_styles.css, wiki/Template_Changelog_styles.css, wiki/Template_GameTable_styles.css
Now: 11 literal hex colours (3, 5, 3) where the guide requires the skin's theme variables, beside 45 `var(--…)` uses. Some are the permitted literal fallback after a `var()`.
After: each is either the fallback of a `var()` or replaced by one.
Payoff: low
Effort: S, as part of the next edit of each sheet (each sheet is widely used: saved once).
Risk: a colour changes in a theme; checked at two widths in both themes.

## 3. Overrides

The full table of all 143 files is at the end of this section.

### O1. One README per override folder
Files: idleonwikibot/overrides/README.md, idleonwikibot/overrides/names/*, idleonwikibot/overrides/tables/*, idleonwikibot/overrides/wiki/*, idleonwikibot/overrides/layout/*, idleonwikibot/overrides/sprites/*, idleonwikibot/overrides/archive/*
Now: one README for six folders, and it is stale: it says 111 files of which 70 are written by code and `names/` holds 13 files; the folders now hold 143 files (`names/` 25 files plus 65 index files, `tables/` 25, `wiki/` 18, `layout/` 6, `sprites/` 3, `archive/` 1). Two files carry no `WRITTEN BY CODE:` line (`names/rule_directions.toml`, `wiki/asset_files.toml`).
After: `overrides/<folder>/README.md` per folder: one row per file with what it controls, who reads it, whether code writes it, and its check. The top README keeps the folder rule only. A test builds each README's table from the files' headers and fails when they differ, so the counts cannot go stale again.
Payoff: high. The README is the only map of 143 hand-kept files and is already wrong.
Effort: S
Risk: none to output.

### O2. 126 of 143 files state no check
Files: idleonwikibot/overrides/tables/*, idleonwikibot/overrides/names/*, idleonwikibot/overrides/wiki/*, idleonwikibot/overrides/layout/*
Now: 15 files carry a `CHECKED BY:` line and 2 a `NOT CHECKABLE:` line; 126 state neither. Of those, the 65 index files are written by the naming pass with evidence per entry; the other 61 files include game claims with no stated check: `tables/cauldrons`, `colosseums`, `post_offices`, `sailing_islands`, `spelunking_amber`, `hole_tables`, `dungeon_traits`, `enemy_pages`, `names/arcade_buckets`, `arcade_currencies`, `stat_names`, `named_bonuses`, `bonus_terms`, `logic_ids`.
After: every hand-written file opens with `CHECKED BY:` or `NOT CHECKABLE:` (the guide's rule: an override's claim about the game is tested against each build). The O1 test refuses a file without one.
Payoff: high. The Spelunking chapter override is the measured case of an unchecked claim reaching the wiki wrong.
Effort: M (a check per game-claim file; wiki files take `NOT CHECKABLE` with the reason)
Risk: a new check may refuse on an archived build; that is a found error, reported before the check merges.

### O3. Overrides the game now holds
Files: idleonwikibot/overrides/tables/cauldrons.toml, idleonwikibot/overrides/tables/talent_names.toml, idleonwikibot/overrides/tables/spelunking_chapters.toml, idleonwikibot/overrides/tables/gem_shop.toml, idleonwikibot/overrides/names/stat_names.toml, idleonwikibot/overrides/tables/npc_heads.toml, idleonwikibot/overrides/tables/enemy_pages.toml
Now: each file's names (strings of 3–40 characters with a space) were searched in the 1.22 sections and bundle, with spaces and underscores, ignoring case:
- `tables/cauldrons.toml`: 5 of 5. The code draws them (`this._DummyText="POWER_CAULDRON"` per `_DummyNum`). A shape can read the list.
- `tables/talent_names.toml`: 6 of 6; `spelunking_chapters.toml`: 6 of 7; `gem_shop.toml`: 9 of 11; `enemy_pages.toml`: 10 of 12. A row whose value equals the game's text may be redundant; not measured row by row.
- `names/stat_names.toml`: 128 of 188 stat names occur in the game's text.
- `tables/npc_heads.toml`: 52 of 52 names, but the file's claim is the wiki's facts about each NPC (location, type), not the name: it stays, marked `NOT CHECKABLE` (it is).
- Not in the game's text: `post_offices` 1 of 6, `sailing_islands` 4 of 17, `dungeon_traits` 1 of 9, `royal_statue_names` 0 of 7, `killroy_room_upgrades` 0 of 6, harp notes (`hole_tables`): drawn as pictures. These stay, with a count check.
After: cauldrons through a shape; the talent, chapter, gem-shop and enemy-page rows that equal the game's text dropped, the rest kept with evidence; stat names compared with the text that states each stat.
Payoff: medium. Each read removes a file a patch can silently outdate.
Effort: M
Risk: a dropped row whose game text differs in case or spacing changes a page; the diff shows it. **Decide** per file.

### O4. `repos/overrides.py`: 1,549 lines, one loader per file
Files: idleonwikibot/repos/overrides.py
Now: 60 top-level parts: the folder map (`FOLDER_OF`), the loader, and a hand reader per override file (`SaveIndex` 80 lines, `_slot_path` 50, `_recorded_save_entries` 50, `item_routes` 42, `_grid_entries` 40, ...).
After: `repos/overrides/` as a package: `loader.py` (`load`, `FOLDER_OF`), and one module per folder (`names.py`, `tables.py`, `wiki.py`, `layout.py`, `sprites.py`, `indexes.py`) holding that folder's readers. Imports stay through the package's `__init__`.
Payoff: medium. Every new override file edits this one file.
Effort: M
Risk: a move only; the touched tests and an export byte-compare prove it.

### O5. Index files no repository reads by name
Files: idleonwikibot/overrides/names/save_indexes/*, idleonwikibot/overrides/names/section_indexes/*
Now: 13 save-index files (`AnvilPA`, `Arcane`, `BribeStatus`, `CauldronP2W`, `CookMaster`, `FarmRank`, `Lab`, `PrayersUnlocked`, `StampLevelMAX`, `StatueLevels`, `Territory`, `TotemInfo`, `UpgVault`) and one section index (`MobNamesLANG`) are named by no package module; they are read only through the folder loader in `repos/overrides.py`.
After: needed (they name what the logic reads); the folder README (O1) says which pass reads them.
Payoff: low
Effort: S
Risk: none.

### O6. `wiki/wiki_pages.toml`: 1,518 hand-written entries
Files: idleonwikibot/overrides/wiki/wiki_pages.toml
Now: 1,518 entries of page titles and equipment sets the wiki chose; 195 of the 197 names with a space appear in the game's text. Not measured: how many titles equal the game's own name.
After: the fix task measures entries whose title equals the game's name and drops them (a title defaults to the name).
Payoff: medium. The largest hand-written override.
Effort: S to measure, M to drop.
Risk: a dropped title that differs by case links a different page; the render check catches it.

### Every override file

Entries as the file reads back. *Read by*: package modules naming the file, besides `repos/overrides.py`. *In 1.22's text*: of the file's names with a space, how many occur in 1.22's sections or bundle. *Evidence*: an `evidence`, `source`, `why` or `check` key in the rows.

| File | Entries | Controls | Read by | In 1.22's text | Evidence | Per-build check | Code writes it |
| --- | ---: | --- | --- | --- | --- | --- | --- |
| `archive/versions.toml` | 60 | What each archived bundle is called, keyed by the hash that identifies it. | 2: `core/store/archive.py`, `core/store/versions.py` | no names to search | — | none stated | yes |
| `layout/asset_groups.toml` | 1 | Which folder a family of pictures belongs in. | the folder loader only | no names to search | — | none stated | no |
| `layout/changelog_pages.toml` | 1 | Repositories that get no changelog page of their own. | the folder loader only | no names to search | — | none stated | no |
| `layout/changelog_systems.toml` | 3 | How the changelog makes a system's rows readable. `Changelog/<build>` is | 1: `core/wiki/changelog_page.py` | no names to search | — | none stated | no |
| `layout/placeholders.toml` | 1 | Names the game ships for rows that are not real content: unfinished upgrades, | 1: `core/wiki/changelog_page.py` | no names to search | — | none stated | no |
| `layout/places.toml` | 16 | Where every repository sits: area -> system -> subsystem. | 2: `repos/places.py`, `subjects/bonuses.py` | 14/14 names | — | none stated | no |
| `layout/scale_families.toml` | 13 | Families that are the game's second, smaller copy of art it already ships. | the folder loader only | no names to search | — | none stated | no |
| `names/arcade_buckets.toml` | 7 | The Arcade's buckets, by tier, as the wiki names them. | 1: `repos/arcade/arcade_bucket_draw_repo.py` | 0/1 names | — | none stated | no |
| `names/arcade_currencies.toml` | 2 | The Arcade Shop's currencies past its gold balls, by `OptionsListAccount` counter. | 1: `subjects/arcade.py` | 1/1 names | — | none stated | no |
| `names/asset_families.toml` | 40 | Which table an asset family's trailing number counts through. | 1: `core/naming/store.py` | no names to search | yes | none stated | yes |
| `names/bonus_fields.toml` | 235 | Which field of a repository holds the effect, and which holds a joke. | 1: `core/tools/labelling/save.py` | no names to search | yes | none stated | no |
| `names/bonus_terms.toml` | 184 | What a term of the game's stat formulas reads, by the key the game reads it by. | 2: `core/bonuses/places.py`, `core/bonuses/resolve.py` | 2/2 names | yes | none stated | no |
| `names/code_grants.toml` | 18 | What a handler in the game's code actually is, in words a player uses. | the folder loader only | 4/8 names | yes | none stated | no |
| `names/export_differences.toml` | 3 | Every way our TypeScript export differs from the 3.0 fork's, and why. | 1: `core/tools/port/declared_differences.py` | no names to search | yes | none stated | no |
| `names/item_routes.toml` | 76 | What each repository's item ids mean: a source, a use, or neither. | 1: `core/tools/labelling/save.py` | no names to search | yes | none stated | no |
| `names/kill_time.toml` | 5 | The wiki's words for the places the `kill_time` code fact reads. | 2: `core/wiki/effect_notes.py`, `facts/world4/kill_time.py` | 0/2 names | — | none stated | no |
| `names/logic_ids.toml` | 19 | What the bare numbers in the game's formulas refer to. | 1: `core/logic/annotate.py` | no names to search | — | none stated | no |
| `names/logic_inputs.toml` | 126 | What each of a logic rule's inputs is for. | 2: `core/naming/store.py`, `core/tools/reports/logic_inputs.py` | no names to search | yes | none stated | yes |
| `names/logic_kinds.toml` | 5 | Which logic functions compute how the game LOOKS rather than what it does. | 1: `core/logic/report.py` | no names to search | — | none stated | no |
| `names/logic_names.toml` | 1 | Readable names for the game's own identifiers. | 1: `core/logic/report.py` | no names to search | — | none stated | no |
| `names/named_bonuses.toml` | 9 | Bonuses the game computes but names nowhere. | 1: `repos/misc/named_bonus_repo.py` | 1/8 names | yes | none stated | no |
| `names/not_data.toml` | 8 | What the "Not yet read" lists leave out because it is not data: text the game | 2: `core/coverage/not_data.py`, `core/coverage/not_yet_read.py` | no names to search | yes | none stated | no |
| `names/port_map.toml` | 3 | Which 3.0 repositories 4.0 already has under another name, and which it will | 1: `core/tools/port/port_coverage.py` | no names to search | yes | none stated | no |
| `names/renamed.toml` | 2 | Repositories and exported fields that were renamed after a capture was stored. | 4: `core/tools/labelling/save.py`, `core/tools/port/port_coverage.py` … | no names to search | — | none stated | no |
| `names/repo_identity.toml` | 1 | Pairs of repositories whose shared *positional* key is a real identity. | the folder loader only | no names to search | yes | none stated | no |
| `names/royal_statue_names.toml` | 8 | `RoyalStatueRepo`: a glyph the code no longer draws names nothing, and a drawn glyph with no entry is a proble | 1: `repos/world7/royal_statue_repo.py` | 0/7 names | — | CHECKED BY | no |
| `names/rule_directions.toml` | 1 | Rules whose result the player wants smaller, beyond those whose name already | 1: `core/diff/structure.py` | no names to search | — | none stated | no line |
| `names/save_containers.toml` | 2 | What a `save.<Container>` attribute actually is: the player's own saved | the folder loader only | no names to search | yes | none stated | no |
| `names/save_indexes/AchieveReg.toml` | 268 | What each numbered slot of `save.AchieveReg` holds. | 1: `repos/misc/obol_rule_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/AnvilPA.toml` | 14 | What each numbered slot of `save.AnvilPA` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Arcane.toml` | 59 | What each numbered slot of `save.Arcane` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Atoms.toml` | 15 | What each numbered slot of `save.Atoms` holds. | 2: `facts/world5/divinity_blessings.py`, `subjects/divinity.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Breeding.toml` | 4 | What each numbered slot of `save.Breeding` holds. | 17: `facts/misc/stat_formulas.py`, `facts/world4/kill_time.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/BribeStatus.toml` | 41 | What each numbered slot of `save.BribeStatus` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Bubba.toml` | 15 | What each numbered slot of `save.Bubba` holds. | 7: `repos/world7/bubba_bonus_repo.py`, `repos/world7/bubba_charisma_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/CauldronP2W.toml` | 5 | What each numbered slot of `save.CauldronP2W` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/CookMaster.toml` | 1 | What each numbered slot of `save.CookMaster` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Divinity.toml` | 6 | What each numbered slot of `save.Divinity` holds. | 11: `facts/misc/max_level_rules.py`, `facts/misc/stat_formulas.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Dream.toml` | 2 | What each numbered slot of `save.Dream` holds. | 2: `core/logic/run_rule.py`, `repos/world4/cooking_meal_level_cost_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/DungUpg.toml` | 4 | What each numbered slot of `save.DungUpg` holds. | 1: `facts/dungeons/dungeon_passive_caps.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/FarmRank.toml` | 3 | What each numbered slot of `save.FarmRank` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/FarmUpg.toml` | 3 | What each numbered slot of `save.FarmUpg` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Gaming.toml` | 3 | What each numbered slot of `save.Gaming` holds. | 17: `repos/world5/gaming_box_repo.py`, `repos/world5/gaming_crown_facts.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Grimoire.toml` | 52 | What each numbered slot of `save.Grimoire` holds. | 1: `repos/misc/upgrades/grimoire_upgrade_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Holes.toml` | 24 | What each numbered slot of `save.Holes` holds. | 11: `core/bonuses/places.py`, `core/extract/indexes.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Lab.toml` | 3 | What each numbered slot of `save.Lab` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Meals.toml` | 3 | What each numbered slot of `save.Meals` holds. | 2: `repos/world4/cooking_meal_level_cost_repo.py`, `repos/world4/cooking_meal_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Ninja.toml` | 7 | What each numbered slot of `save.Ninja` holds. | 7: `core/wiki/max_levels.py`, `facts/misc/stat_formulas.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Number2Letter.toml` | 1 | What each numbered slot of `save.Number2Letter` holds. | 1: `repos/world2/island_expedition_facts.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/OptionsListAccount.toml` | 110 | What each numbered slot of `save.OptionsListAccount` holds. | 25: `core/extract/code_literals.py`, `core/extract/save_keys.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/PrayersUnlocked.toml` | 19 | What each numbered slot of `save.PrayersUnlocked` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Refinery.toml` | 6 | What each numbered slot of `save.Refinery` holds. | 5: `facts/misc/stat_formulas.py`, `facts/world3/refinery_unlocks.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Rift.toml` | 2 | What each numbered slot of `save.Rift` holds. | 7: `repos/misc/killroy_skull_shop_repo.py`, `repos/world4/rift_bonus_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Sailing.toml` | 5 | What each numbered slot of `save.Sailing` holds. | 9: `facts/misc/stat_formulas.py`, `facts/world7/table_rules.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/SaltLick.toml` | 1 | What each numbered slot of `save.SaltLick` holds. | 3: `models/enums/use_kind.py`, `models/world3/salt_lick.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/ShrineInfo.toml` | 9 | What each numbered slot of `save.ShrineInfo` holds. | 2: `repos/misc/text_mark_readout_repo.py`, `repos/world3/construction_shrine_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Spelunk.toml` | 17 | What each numbered slot of `save.Spelunk` holds. | 14: `core/extract/spelunking_auto_elixirs.py`, `core/logic/new_account.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/StampLevelMAX.toml` | 3 | What each numbered slot of `save.StampLevelMAX` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/StatueLevels.toml` | 32 | What each numbered slot of `save.StatueLevels` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Summon.toml` | 6 | What each numbered slot of `save.Summon` holds. | 1: `models/enums/component_kind.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Sushi.toml` | 1 | What each numbered slot of `save.Sushi` holds. | 3: `core/logic/new_account.py`, `repos/world7/sushi_knowledge_bonus_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/Territory.toml` | 23 | What each numbered slot of `save.Territory` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/TotemInfo.toml` | 1 | What each numbered slot of `save.TotemInfo` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/TowerInfo.toml` | 27 | What each numbered slot of `save.TowerInfo` holds. | 10: `core/extract/compared.py`, `core/extract/indexes.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/save_indexes/UpgVault.toml` | 90 | What each numbered slot of `save.UpgVault` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/ArtifactInfo.toml` | 1 | What each entry of the ragged section `ArtifactInfo` holds. | 3: `repos/misc/text_mark_readout_repo.py`, `repos/world4/cooking_meal_level_cost_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/ChipDesc.toml` | 1 | What each entry of the ragged section `ChipDesc` holds. | 1: `repos/world4/lab_chip_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/DeathNoteMobs.toml` | 3 | What each entry of the ragged section `DeathNoteMobs` holds. | 3: `facts/world6/summoning_stones.py`, `repos/misc/death_note_monster_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/EmperorBon.toml` | 3 | What each entry of the ragged section `EmperorBon` holds. | 4: `models/world6/emperor_bonus.py`, `repos/misc/text_mark_readout_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/HolesInfo.toml` | 39 | What each entry of the ragged section `HolesInfo` holds. | 22: `core/tools/reports/index_atlas.py`, `facts/world5/hole/justice_rules.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/ItemToCraftNAME.toml` | 5 | What each entry of the ragged section `ItemToCraftNAME` holds. | 1: `repos/item/anvil_recipe_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/JewelDesc.toml` | 1 | What each entry of the ragged section `JewelDesc` holds. | 4: `facts/world4/jewel_rules.py`, `facts/world4/lab_board.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/MapDetails.toml` | 6 | What each entry of the ragged section `MapDetails` holds. | 2: `repos/misc/map_portal_repo.py`, `repos/world7/royal_outpost_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/MarketInfo.toml` | 1 | What each entry of the ragged section `MarketInfo` holds. | 3: `repos/misc/text_mark_readout_repo.py`, `repos/world6/farming_market_upgrade_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/MobNamesLANG.toml` | 1 | What each entry of the ragged section `MobNamesLANG` holds. | the folder loader only | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/NinjaInfo.toml` | 31 | What each entry of the ragged section `NinjaInfo` holds. | 20: `core/store/event_shop.py`, `facts/world6/emporium_unlocks.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/NinjaUpg.toml` | 4 | What each entry of the ragged section `NinjaUpg` holds. | 5: `facts/world6/sneaking_upgrade_gates.py`, `facts/world6/sneaking_upgrade_open.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/PetStats.toml` | 3 | What each entry of the ragged section `PetStats` holds. | 1: `repos/world4/breeding_pet_stat_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/RANDOlist.toml` | 24 | What each entry of the ragged section `RANDOlist` holds. | 20: `core/logic/annotate.py`, `core/store/stated_version.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/RandoListo2.toml` | 3 | What each entry of the ragged section `RandoListo2` holds. | 6: `core/tools/reports/question_finders.py`, `repos/misc/rando_listo2_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/Research.toml` | 52 | What each entry of the ragged section `Research` holds. | 33: `facts/world7/jelly_screen.py`, `facts/world7/research_grid_fills.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/RiftStuff.toml` | 6 | What each entry of the ragged section `RiftStuff` holds. | 7: `facts/misc/killroy_shop_rules.py`, `facts/world7/table_rules.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/ShopQTY.toml` | 2 | What each entry of the ragged section `ShopQTY` holds. | 1: `repos/item/vendor_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/Spelunky.toml` | 38 | What each entry of the ragged section `Spelunky` holds. | 23: `facts/misc/tome_rules.py`, `repos/misc/text_mark_readout_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/StampDescriptions.toml` | 1 | What each entry of the ragged section `StampDescriptions` holds. | 1: `repos/item/stamp_description_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/StatueInfo.toml` | 1 | What each entry of the ragged section `StatueInfo` holds. | 1: `repos/item/statue_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/SummonEnemies.toml` | 15 | What each entry of the ragged section `SummonEnemies` holds. | 5: `facts/world6/summoning_stones.py`, `repos/world6/summoning_battle_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/TalentDescriptions.toml` | 5 | What each entry of the ragged section `TalentDescriptions` holds. | 2: `repos/misc/text_mark_readout_repo.py`, `repos/talent/talent_detail_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/TaskDescriptions.toml` | 1 | What each entry of the ragged section `TaskDescriptions` holds. | 1: `repos/misc/task_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/TaskShopDesc.toml` | 4 | What each entry of the ragged section `TaskShopDesc` holds. | 3: `repos/enemy/monster_drop_repo.py`, `repos/misc/task_shop_upgrade_repo.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/TerritoryInfo.toml` | 1 | What each entry of the ragged section `TerritoryInfo` holds. | 1: `repos/world4/breeding_territory_fight_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/TowerInfo.toml` | 1 | What each entry of the ragged section `TowerInfo` holds. | 10: `core/extract/compared.py`, `core/extract/indexes.py` … | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/section_indexes/UpgradeVault.toml` | 1 | What each entry of the ragged section `UpgradeVault` holds. | 2: `repos/misc/text_mark_readout_repo.py`, `repos/misc/upgrades/vault_upgrade_repo.py` | no (slot meanings) | yes | naming pass, per entry | yes |
| `names/stat_names.toml` | 201 | What a player calls each stat the game computes. | 1: `repos/misc/stat_bonus_repo.py` | 128/188 names | yes | none stated | no |
| `names/text_effect.toml` | 5 | Rows `core.bonuses.text_effect` reports whose text and effect a person has judged. | 1: `core/bonuses/text_effect.py` | no names to search | yes | none stated | no |
| `names/unread_bonuses.toml` | 43 | Bonus rows the game shows whose number no call in its code asks for, judged. | 1: `core/bonuses/unread_rows.py` | no names to search | yes | none stated | no |
| `names/worship_totem_names.toml` | 2 | `WorshipTotemRepo`: the name is taken only while the achievement description holds it. | 1: `repos/world3/worship_totem_repo.py` | no names to search | — | CHECKED BY | no |
| `sprites/sprite_grids.toml` | 76 | How a monster's sprite sheet is divided into frames, where the automatic | 1: `core/tools/assets/grid_check.py` | no names to search | — | none stated | yes |
| `sprites/sprite_groups.toml` | 2 | Which folder under `images/Enemies/Sprites/` a monster's animations go in, | the folder loader only | no names to search | — | none stated | no |
| `sprites/sprite_sheets.toml` | 0 | Which numbered picture a monster is drawn on, where the derived answer cannot | the folder loader only | no names to search | — | none stated | no |
| `tables/cauldrons.toml` | 1 | The six alchemy cauldrons, in the order `AlchemyDescription` lists them. | 3: `repos/item/item_usage_repo.py`, `repos/world2/alchemy_bubble_repo.py` … | 5/5 names | — | none stated | no |
| `tables/colosseums.toml` | 1 | The six colosseums, in the order `ColosseumInfo` and `ColosseumWaves` list them. | 3: `core/wiki/source.py`, `repos/misc/colosseum_repo.py` … | no names to search | — | none stated | no |
| `tables/companion_groups.toml` | 5 | `CompanionPoolRepo`: the width of the pools against the section. The glyph pictures cannot be read at run time | 1: `repos/misc/companion_pool_repo.py` | 1/4 names | — | CHECKED BY | no |
| `tables/constants.toml` | 373 | Every module-level number, range and number list in `subjects/` and `repos/`. | 2: `core/naming/subjects/save_slots.py`, `core/tools/checks/constants_scan.py` | no names to search | yes | none stated | no |
| `tables/drop_inserts.toml` | 21 | `core.wiki.override_claims.table_claims` on every update: each item is still an item of the build. | 1: `core/wiki/override_claims.py` | no names to search | yes | CHECKED BY | no |
| `tables/dungeon_traits.toml` | 9 | The dungeon trait sets: their names, the rank that unlocks them, and how many | 1: `repos/dungeons/dungeon_trait_repo.py` | 1/9 names | — | none stated | no |
| `tables/enemy_pages.toml` | 40 | The wiki's article title for a monster, where it is not the game's name. | 1: `subjects/enemy.py` | 10/12 names | — | none stated | no |
| `tables/enemy_tables.toml` | 7 | `MapRepo` (maps_per_world against the crystal rule, the worlds against the maps, ignored_enemies against the f | 2: `core/wiki/override_claims.py`, `repos/misc/map_repo.py` | no names to search | — | CHECKED BY | no |
| `tables/flurbo_keychains.toml` | 1 | `core.wiki.override_claims.table_claims` on every update: the dice item is still an item of the build. The tie | 3: `core/wiki/override_claims.py`, `facts/dungeons/flurbo_keychains.py` … | no names to search | — | CHECKED BY | no |
| `tables/gem_shop.toml` | 3 | `core.wiki.override_claims.table_claims` on every update: the groups and lists named are the shape of `MTXinfo | 3: `core/store/limited_specials.py`, `core/wiki/override_claims.py` … | 9/11 names | — | CHECKED BY | no |
| `tables/hole_tables.toml` | 1 | The Hole's hand-named tables. | 1: `repos/world5/hole/harp_note_repo.py` | no names to search | — | none stated | no |
| `tables/item_tables.toml` | 7 | these are names for positions the game stores as numbers and never spells; nothing in the build can contradict | 1: `repos/misc/card_set_repo.py` | no names to search | — | NOT CHECKABLE | no |
| `tables/killroy_room_upgrades.toml` | 10 | `KillroyRoomUpgradeFacts`, which refuses a slot the code does not read and lists a read slot with no entry as  | 1: `repos/misc/killroy_room_upgrade_facts.py` | 0/6 names | — | CHECKED BY | no |
| `tables/npc_heads.toml` | 120 | what the wiki knows about an NPC (location, type, maiden names, star signs); the game ships none of it. | 1: `repos/npc/npc_head_repo.py` | 52/52 names | — | NOT CHECKABLE | no |
| `tables/ported_rules.toml` | 28 | `core.wiki.ported_rules`, on every update: the game's text of each rule the bot ports by hand. | 1: `core/wiki/ported_rules.py` | no names to search | — | CHECKED BY | no |
| `tables/post_offices.toml` | 1 | The six post office boxes, in the order `PostOfficePossibleOrders` lays their | 1: `repos/world2/post_office_order_repo.py` | 1/6 names | — | none stated | no |
| `tables/randolist.toml` | 111 | `RandoListRepo`: each named entry is matched against its sample, and a moved entry is reported. | 2: `core/tools/reports/question_finders.py`, `repos/misc/rando_list_repo.py` | no names to search | — | CHECKED BY | no |
| `tables/randolisto2.toml` | 12 | `RandoListRepo`: each named entry is matched against its sample, and a moved entry is reported. | 2: `core/tools/reports/question_finders.py`, `repos/misc/rando_listo2_repo.py` | no names to search | — | CHECKED BY | no |
| `tables/readouts.toml` | 43 | `TextMarkReadoutRepo`: each row, mark and column reading is checked against the section on every build. | 1: `repos/misc/text_mark_readout_repo.py` | no names to search | — | CHECKED BY | no |
| `tables/sailing_islands.toml` | 1 | The sailing islands' player-facing names, in the order `IslandInfo` lists them. | 1: `repos/world5/sailing_island_repo.py` | 4/17 names | — | none stated | no |
| `tables/skill_drops.toml` | 5 | `core.wiki.override_claims.table_claims` on every update: each afk type is still one a monster has. The page a | 3: `core/wiki/override_claims.py`, `subjects/enemy.py` … | no names to search | — | CHECKED BY | no |
| `tables/spelunking_amber.toml` | 5 | The spelunking amber ladder. | 1: `repos/world7/spelunking/spelunking_amber_repo.py` | no names to search | — | none stated | no |
| `tables/spelunking_chapters.toml` | 7 | `SpelunkingChapterRepo`: the count against the section on every run. | 1: `repos/world7/spelunking/spelunking_chapter_repo.py` | 6/7 names | — | CHECKED BY | no |
| `tables/talent_names.toml` | 7 | `core.wiki.override_claims.table_claims` on every update: each talent the bot spells differently still exists  | 2: `core/wiki/override_claims.py`, `repos/talent/talent_detail_repo.py` | 6/6 names | yes | CHECKED BY | no |
| `tables/written_questions.toml` | 62 | Questions for the game's developer that nothing in this project can derive. | 2: `core/app/update_view.py`, `core/tools/reports/question_finders.py` | no names to search | — | none stated | no |
| `wiki/animation_files.toml` | 2 | The pictures the wiki names by its own words, by the exported path under | 1: `core/wiki/animation_files.py` | n/a (the wiki's claim) | — | none stated | no |
| `wiki/arcade_rotations.toml` | 1 | The first Gold Ball Shop rotation each build's arcade bonuses show from. | 1: `subjects/arcade.py` | n/a (the wiki's claim) | yes | none stated | no |
| `wiki/asset_files.toml` | 1 | Which wiki file holds each game picture, by the asset's internal path. | 1: `core/wiki/asset_files.py` | n/a (the wiki's claim) | — | none stated | no line |
| `wiki/bonus_systems.toml` | 106 | How the wiki shows a bonus from each of the game's systems. | 1: `subjects/bonuses.py` | 16/23 names | — | none stated | no |
| `wiki/doubled_pictures.toml` | 1 | Game pictures the wiki shows at twice their size, each a family by its asset's pattern. | 1: `core/store/doubled.py` | n/a (the wiki's claim) | — | none stated | no |
| `wiki/embargoes.toml` | 5 | Which extracted pictures the bot must not upload, and why. | 1: `core/wiki/files.py` | n/a (the wiki's claim) | yes | none stated | no |
| `wiki/event_editions.toml` | 26 | Which event editions are drawn from the game, from which build, and how the | 6: `core/store/event_shop.py`, `repos/item/timely_source_repo.py` … | 5/5 names | yes | none stated | no |
| `wiki/glyphs.toml` | 25 | How the wiki draws the characters the game's text writes as pictures. | 5: `core/cli/wiki_glyphs.py`, `core/extract/font_pass.py` … | n/a (the wiki's claim) | — | none stated | no |
| `wiki/number_templates.toml` | 44 | Which of the wiki's number templates a changelog field's value is written | 1: `core/wiki/numbers.py` | 7/15 names | — | none stated | no |
| `wiki/row_pictures.toml` | 57 | How each repository's rows are pictured on the wiki, by repository class name. | 1: `core/wiki/picture_index.py` | n/a (the wiki's claim) | — | none stated | no |
| `wiki/shop_cuts.toml` | 11 | The shops and Killroy, each cut from the map it stands in. | 1: `core/tools/scenes/animated_crop.py` | n/a (the wiki's claim) | — | none stated | no |
| `wiki/source_names.toml` | 6 | What the wiki calls a source the game leaves unnamed, and its page. | 1: `subjects/item_source.py` | 3/6 names | — | none stated | no |
| `wiki/table_pictures.toml` | 28 | The wiki file that pictures a row of a bot table, where it is not the file the table's rule names. | 1: `core/wiki/subject.py` | n/a (the wiki's claim) | — | none stated | no |
| `wiki/talent_enhancement_marks.toml` | 3 | What the talent screen shows in place of a mark in a talent's enhancement text. | 1: `subjects/talent.py` | n/a (the wiki's claim) | — | none stated | no |
| `wiki/talent_pictures.toml` | 6 | The wiki file that pictures a talent, where it is not `<talent name>.png`. | 1: `subjects/talent.py` | n/a (the wiki's claim) | yes | none stated | no |
| `wiki/wiki_pages.toml` | 1518 | How a thing is written on the wiki: its page title, and the prose the game | 1: `core/wiki/prose.py` | 195/197 names | — | none stated | no |
| `wiki/wiki_prose.toml` | 2005 | What the wiki says about a thing, read off the wiki itself. | 2: `core/cli/wiki_prose.py`, `core/wiki/prose.py` | n/a (the wiki's claim) | — | none stated | yes |
| `wiki/world_feature_pictures.toml` | 100 | The wiki file that pictures a feature of an area on the Worlds tables, where Module:Worlds' rule | 1: `subjects/worlds.py` | n/a (the wiki's claim) | — | none stated | no |

## 4. Long files

114 package files are over 400 lines (63 over 500) and 24 test files; 93 functions are over 60 lines. 11 of the 134 local Lua modules are over 400 lines (`Module:GameTable` 2,504, `Module:Caverns` 1,347, `Module:Bonuses` 818, `Module:ItemSources` 756, `Module:Talent` 680, `Module:Enemy` 611, `Module:Changelog` 589, `Module:Spelunking` 582, `Module:Alchemy` 541, `Module:Sneaking` 439, `Module:ItemBox` 436). The full table, every file over 400 lines with its split, is at the end of this section.

### L1. The size test and its one exception list
Files: tests/*, .claude/standards/merge_review.md
Now: the decision sets 400 lines per Python file and about 60 per function, with named exceptions in one list; no test enforces it yet.
After: `tests/test_file_sizes.py` with `EXCEPTIONS` naming today's 138 files and their current lengths; a file may not grow past its listed length, a new file may not pass 400, and a split removes its row. Functions over 60 lines are reported, not failed, until L2–L5 run.
Payoff: high. Without it the splits are undone by the next feature.
Effort: S
Risk: none.

### L2. The ten largest package files
Files: idleonwikibot/core/extract/scene_code.py, idleonwikibot/core/diff/changelog.py, idleonwikibot/core/tools/scenes/map_picture.py, idleonwikibot/core/app/views.py, idleonwikibot/core/cli/wiki.py, idleonwikibot/core/extract/rolls.py, idleonwikibot/core/wiki/changelog_page.py, idleonwikibot/core/app/server.py, idleonwikibot/core/diff/structure.py, idleonwikibot/core/store/sprites.py
Now and After, by what the parts do:
- `core/extract/scene_code.py` (1,830; 59 parts): map backgrounds, actor arrangement, the questions a scene leaves, save reads. → `scene_code/` with `backgrounds.py`, `arrangement.py`, `questions.py`, `save_reads.py`.
- `core/diff/changelog.py` (1,555; 43): row lines, nested fields, data pages, logic pages. → `changelog/rows.py`, `fields.py`, `data_pages.py`, `logic_pages.py`.
- `core/tools/scenes/map_picture.py` (1,516; 40): the `note` function alone is 180 lines; pasting actors, created actors, rendering. → `map_picture/paste.py`, `render.py`, `notes.py`; `note` split by the kind of note.
- `core/app/views.py` (1,454; 59): one module per page of the app (`views/assets.py`, `rules.py`, `updates.py`, ...), as the server routes them.
- `core/cli/wiki.py` (975; 24): `add_parser` 193 lines, `run_wiki_upload` 131. → one module per subcommand, as `core/cli/` already does for other commands.
- `core/extract/rolls.py` (974): `RollReader` is 608 lines. → its methods split by the roll shape they read, into `rolls/` modules the class composes.
- `core/wiki/changelog_page.py` (963; 53): held rows, data page, cells. → `changelog_page/cells.py`, `held.py`, `page.py`.
- `core/app/server.py` (932): `Handler` is 755 lines of routes. → a route table and one module of handlers per page group, matching `views/`.
- `core/diff/structure.py` (880): `_Reader` is 339 lines. → parsing and comparison in two modules.
- `core/store/sprites.py` (877; 31): export, sheet finding, cut checks. → `sprites/export.py`, `find.py`, `cuts.py`.
Payoff: high. These ten hold 11,956 lines; every changelog, app and map task edits one of them.
Effort: L (one task per file, each alone)
Risk: moves only; each proven by the touched tests and, for exporters, an output byte-compare.

### L3. Classes over 300 lines in the core library
Files: idleonwikibot/repos/base.py, idleonwikibot/core/wiki/subject.py, idleonwikibot/core/wiki/client.py, idleonwikibot/core/store/archive.py, idleonwikibot/core/logic/rewrite_expressions.py, idleonwikibot/core/logic/rewrite_statements.py, idleonwikibot/core/extract/evaluate.py, idleonwikibot/core/logic/annotate.py, idleonwikibot/core/wiki/rule_formula.py, idleonwikibot/core/diff/presentation.py
Now: `Repository` 522 lines, `Wiki` 452, `Expressions` 436, `Statements` 424, `Archive` 370, `Evaluator` 370, `Subject` 350, `_Writer` 338, `Annotator` 309, `RowStyle` 161 (in a 508-line file).
After: each class keeps its public face and moves groups of methods into mixins or helper modules by job (`Repository`: loading, keys, facts, refusals; `Wiki`: reads, writes, uploads, pacing; `Subject`: tables, publishing, notes).
Payoff: high for `Repository`, `Subject` and `Wiki` (every repository, subject and wiki write goes through them), medium for the rest.
Effort: M each
Risk: a moved method changes nothing; the subclass tests and an export byte-compare prove it.

### L4. Functions over 60 lines
Files: idleonwikibot/core/cli/wiki.py, idleonwikibot/core/tools/scenes/map_picture.py, idleonwikibot/core/logic/dispatch.py, idleonwikibot/subjects/item_extras.py, idleonwikibot/subjects/sneaking.py, idleonwikibot/subjects/enemy.py, idleonwikibot/core/export/run.py, idleonwikibot/core/cli/wiki_item_migrate.py, idleonwikibot/core/bonuses/places.py, idleonwikibot/subjects/bonuses.py, tests/test_item_source_repo.py
Now: 93 functions over 60 lines; the largest: `tests/test_item_source_repo.py:_repo` 241, `core/cli/wiki.py:add_parser` 193, `map_picture.py:note` 180, `dispatch.py:_scan_on` 140, `subjects/item_extras.py:item_extras_data` 134, `run_wiki_upload` 131, `subjects/sneaking.py:_payload` 124, `subjects/enemy.py:enemy_rows` 123, `export/run.py:export_all` 112, `run_wiki_item_migrate` 111, `bonuses/places.py:rule_places` 109, `subjects/bonuses.py:bonus_entries` 108.
After: split with their files (L2, L5); a subject's long builder becomes one function per table.
Payoff: medium
Effort: M
Risk: as L2.

### L5. Repository, subject and fact files over 400 lines
Files: idleonwikibot/subjects/bonuses.py, idleonwikibot/subjects/enemy.py, idleonwikibot/subjects/events/page.py, idleonwikibot/subjects/gaming.py, idleonwikibot/subjects/construction.py, idleonwikibot/repos/talent/talent_book_repo.py, idleonwikibot/repos/item/item_source_repo.py, idleonwikibot/repos/misc/asset_repo.py, idleonwikibot/repos/misc/stat_bonus_repo.py, idleonwikibot/repos/misc/text_mark_readout_repo.py, idleonwikibot/repos/item/sources/rewards.py, idleonwikibot/facts/item/anvil_recipe_unlocks.py, idleonwikibot/facts/world5/hole/justice_rules.py, idleonwikibot/facts/enemy/boss_rules.py, idleonwikibot/facts/misc/event_minigames.py, idleonwikibot/facts/world7/table_rules.py, idleonwikibot/facts/misc/event_box_drop.py, idleonwikibot/facts/dungeons/frog_cauldron.py, idleonwikibot/facts/misc/event_boxes.py, idleonwikibot/facts/misc/darts_rules.py, idleonwikibot/facts/misc/killroy_shop_rules.py, idleonwikibot/facts/misc/killroy_room_rules.py, idleonwikibot/facts/shapes/holes.py, idleonwikibot/facts/shapes/offer.py, idleonwikibot/facts/shapes/fills.py, idleonwikibot/facts/shapes/trace.py, idleonwikibot/models/base.py
Now: 5 subjects, 6 repositories, 10 hand facts, 4 shape modules and `models/base.py` over 400 lines. A subject over 400 lines is a package (`subjects/caverns/` is the model); a hand fact over 400 lines is the guide's case for a shape.
After: subjects become packages, one module per table (`bonuses/` splits into entries, places, stacks, payload); a repository holding one 300-plus-line class splits by its sources (`ItemSourceRepo` 403, `TalentBookRepo` 423, `TextMarkReadoutRepo` 341, `StatBonusRepo` 294); a hand fact first tries `/capture` for a shape, else splits by the rule it reads (`justice_rules`: atoms, cases, verdicts).
Payoff: medium
Effort: L
Risk: as L2; facts also need `facts-history` equal before and after.

### L6. Long test files
Files: tests/test_archive_inputs.py, tests/test_logic.py, tests/test_wiki_upload.py, tests/test_item_source_repo.py, tests/test_simplify.py, tests/test_changelog_pages.py, tests/test_diffs.py, tests/test_changelog_hiding.py, tests/test_sprites.py, tests/test_app_views.py
Now: 24 test files over 400 lines; the largest `test_archive_inputs.py` 1,468 (84 tests across archive inputs, the version table and the release counter), `test_logic.py` 1,388, `test_wiki_upload.py` 1,307.
After: one test file per module under test, following L2's splits (`test_archive_inputs.py` → `test_archive_inputs.py`, `test_versions.py`, `test_release_counter.py`).
Payoff: low. Tests are read when they fail; a long one is slower to find in, not harder to keep.
Effort: M
Risk: none; the same tests run.

### Every file over 400 lines

Package paths are under `idleonwikibot/`. The split groups each file's top-level parts by what they do; L2 to L6 refine the largest.

| File | Lines | Largest parts (lines) | Split |
| --- | ---: | --- | --- |
| `core/extract/scene_code.py` | 1,830 | `Arrangement` (82), `_one_edit` (60), `Question` (58), `_save_read` (54) | `scene_code/` package: `Arrangement`, `_one_edit` and `Question` each with the helpers only it calls; shared helpers in `scene_code/common.py` |
| `core/diff/changelog.py` | 1,555 | `_row_lines` (85), `_Within` (79), `data_pages` (74), `_new_fields` (61) | `changelog/` package: `_row_lines`, `_Within` and `data_pages` each with the helpers only it calls; shared helpers in `changelog/common.py` |
| `repos/overrides.py` | 1,549 | `SaveIndex` (80), `_slot_path` (50), `_recorded_save_entries` (50), `item_routes` (42) | `overrides/` package: `SaveIndex`, `_slot_path` and `_recorded_save_entries` each with the helpers only it calls; shared helpers in `overrides/common.py` |
| `core/tools/scenes/map_picture.py` | 1,516 | `note` (180), `_paste_actor` (80), `_paste_created` (68), `render` (61) | `map_picture/` package: `note`, `_paste_actor` and `_paste_created` each with the helpers only it calls; shared helpers in `map_picture/common.py` |
| `tests/test_archive_inputs.py` | 1,468 | `test_an_item_picture_is_filed_under_the_items_own_type` (39), `repository` (35), `test_the_commit_reads_as_a_subject_a_blank_line_and_the_body` (30) | one test file per module under test; the largest groups (`test_an_item_picture_is_filed_under_the_items_own_type`, `repository`, `test_the_commit_reads_as_a_subject_a_blank_line_and_the_body`) first |
| `core/app/views.py` | 1,454 | `AssetPreview` (61), `_unrenderable_preview` (59), `_asset_previews` (46), `_third_pane` (42) | `views/` package: `AssetPreview`, `_unrenderable_preview` and `_asset_previews` each with the helpers only it calls; shared helpers in `views/common.py` |
| `tests/test_logic.py` | 1,388 | `TestAFunctionWithNoChainIsOneRule` (99), `TestAStatementTheCompilerFoldedIntoAnExpression` (95), `TestSaveIndexAnnotation` (76) | one test file per module under test; the largest groups (`TestAFunctionWithNoChainIsOneRule`, `TestAStatementTheCompilerFoldedIntoAnExpression`, `TestSaveIndexAnnotation`) first |
| `tests/test_wiki_upload.py` | 1,307 | `TestACredentialInAFile` (91), `TestAPageTheBotSetsUpAndHandsOver` (90), `TestTheConfirmation` (82) | one test file per module under test; the largest groups (`TestACredentialInAFile`, `TestAPageTheBotSetsUpAndHandsOver`, `TestTheConfirmation`) first |
| `tests/test_item_source_repo.py` | 1,031 | `_repo` (241), `test_a_scene_handler_is_named_by_the_map_it_runs_in` (30), `test_a_named_route_replaces_the_code_grant_from_the_same_behaviour` (29) | one test file per module under test; the largest groups (`_repo`, `test_a_scene_handler_is_named_by_the_map_it_runs_in`, `test_a_named_route_replaces_the_code_grant_from_the_same_behaviour`) first |
| `core/cli/wiki.py` | 975 | `add_parser` (193), `run_wiki_upload` (131), `_run_backfill` (57), `_draw` (41) | `wiki/` package: `add_parser`, `run_wiki_upload` and `_run_backfill` each with the helpers only it calls; shared helpers in `wiki/common.py` |
| `core/extract/rolls.py` | 974 | `RollReader` (608), `tested_statements` (55), `Path` (36), `_merged` (29) | `RollReader` is 608 of 865 lines: its methods split by job into modules of `rolls/` that the class composes; the rest stays |
| `tests/test_simplify.py` | 972 | `TestALongReadSpelledOverAndOver` (111), `TestLoopIdiom` (72), `TestAGuardOnATemporary` (67) | one test file per module under test; the largest groups (`TestALongReadSpelledOverAndOver`, `TestLoopIdiom`, `TestAGuardOnATemporary`) first |
| `core/wiki/changelog_page.py` | 963 | `held` (60), `data_page` (53), `Cells` (48), `_row` (32) | `changelog_page/` package: `held`, `data_page` and `Cells` each with the helpers only it calls; shared helpers in `changelog_page/common.py` |
| `core/app/server.py` | 932 | `Handler` (755), `ArchiveServer` (55), `serve` (23) | `Handler` is 755 of 833 lines: its methods split by job into modules of `server/` that the class composes; the rest stays |
| `tests/test_changelog_pages.py` | 923 | `test_only_the_models_that_need_it_declare_a_title` (76), `test_a_branch_prints_its_reads_as_sub_bullets_and_no_maths_line` (30), `test_a_field_another_comparison_answers_is_counted_and_pointed_at` (27) | one test file per module under test; the largest groups (`test_only_the_models_that_need_it_declare_a_title`, `test_a_branch_prints_its_reads_as_sub_bullets_and_no_maths_line`, `test_a_field_another_comparison_answers_is_counted_and_pointed_at`) first |
| `tests/test_diffs.py` | 922 | `TestALabelThatNamesSeveralSlots` (43), `TestNotationCanonicalisation` (38), `test_the_marking_and_the_term_matcher_agree_on_how_many_places` (25) | one test file per module under test; the largest groups (`TestALabelThatNamesSeveralSlots`, `TestNotationCanonicalisation`, `test_the_marking_and_the_term_matcher_agree_on_how_many_places`) first |
| `tests/test_changelog_hiding.py` | 901 | `test_a_card_is_named_by_the_card_and_not_by_the_item_table` (26), `test_money_is_drawn_by_its_amount_and_not_by_a_name` (22), `test_the_export_never_imports_the_comparison` (21) | one test file per module under test; the largest groups (`test_a_card_is_named_by_the_card_and_not_by_the_item_table`, `test_money_is_drawn_by_its_amount_and_not_by_a_name`, `test_the_export_never_imports_the_comparison`) first |
| `core/diff/structure.py` | 880 | `_Reader` (339), `_block` (39), `_Parser` (24), `_wrapper` (23) | `structure/` package: `_Reader`, `_block` and `_Parser` each with the helpers only it calls; shared helpers in `structure/common.py` |
| `core/store/sprites.py` | 877 | `SpriteExport` (109), `export_version_sprites` (79), `find_sheets` (59), `_suspect_cuts` (45) | `sprites/` package: `SpriteExport`, `export_version_sprites` and `find_sheets` each with the helpers only it calls; shared helpers in `sprites/common.py` |
| `tests/test_sprites.py` | 875 | `TestTheOverrideFile` (81), `TestWritingTheGifs` (77), `TestTheSheetsBoundByHand` (75) | one test file per module under test; the largest groups (`TestTheOverrideFile`, `TestWritingTheGifs`, `TestTheSheetsBoundByHand`) first |
| `core/tools/reports/repo_overlap.py` | 868 | `_families` (60), `gather` (48), `embedded_repositories` (48), `_why` (41) | `repo_overlap/` package: `_families`, `gather` and `embedded_repositories` each with the helpers only it calls; shared helpers in `repo_overlap/common.py` |
| `tests/test_app_views.py` | 865 | `TestTheBrowsersDefaultToTheNewestBuild` (77), `TestTheReviewView` (57), `test_a_table_names_the_section_it_decodes_into` (53) | one test file per module under test; the largest groups (`TestTheBrowsersDefaultToTheNewestBuild`, `TestTheReviewView`, `test_a_table_names_the_section_it_decodes_into`) first |
| `core/diff/reading.py` | 814 | `_Parser` (149), `_clauses` (41), `parse` (35), `terms` (30) | `reading/` package: `_Parser`, `_clauses` and `parse` each with the helpers only it calls; shared helpers in `reading/common.py` |
| `core/store/archive.py` | 795 | `Archive` (370), `ArchivedVersion` (163), `ForgetResult` (26), `_worlds` (21) | `Archive` is 370 of 673 lines: its methods split by job into modules of `archive/` that the class composes; the rest stays |
| `core/tools/reports/question_finders.py` | 781 | `actor_pictures` (66), `unnamed_rows` (56), `unread_curves` (40), `unreached_rows` (40) | `question_finders/` package: `actor_pictures`, `unnamed_rows` and `unread_curves` each with the helpers only it calls; shared helpers in `question_finders/common.py` |
| `core/extract/indexes.py` | 777 | `Locals` (66), `_paths` (56), `find_indirect_slots` (40), `Reach` (33) | `indexes/` package: `Locals`, `_paths` and `find_indirect_slots` each with the helpers only it calls; shared helpers in `indexes/common.py` |
| `core/logic/simplify_scaffolding.py` | 775 | `_as_guarded_loop` (50), `_named_counters` (47), `_collapse` (40), `_dealiased` (35) | `simplify_scaffolding/` package: `_as_guarded_loop`, `_named_counters` and `_collapse` each with the helpers only it calls; shared helpers in `simplify_scaffolding/common.py` |
| `core/diff/logic.py` | 755 | `RuleChange` (152), `LogicDiff` (133), `TermEdit` (125), `diff_rules` (52) | `logic/` package: `RuleChange`, `LogicDiff` and `TermEdit` each with the helpers only it calls; shared helpers in `logic/common.py` |
| `core/extract/code_literals.py` | 755 | `behaviour_prototypes` (40), `branch_value` (35), `DrawEvaluator` (31), `pushed_lists` (30) | `code_literals/` package: `behaviour_prototypes`, `branch_value` and `DrawEvaluator` each with the helpers only it calls; shared helpers in `code_literals/common.py` |
| `subjects/bonuses.py` | 738 | `bonus_entries` (108), `System` (59), `_curve` (42), `_stat_list` (41) | `bonuses/` package: `bonus_entries`, `System` and `_curve` each with the helpers only it calls; shared helpers in `bonuses/common.py` |
| `facts/item/anvil_recipe_unlocks.py` | 718 | `_entered` (38), `_starts` (34), `_merit` (32), `_item` (31) | `anvil_recipe_unlocks/` package: `_entered`, `_starts` and `_merit` each with the helpers only it calls; shared helpers in `anvil_recipe_unlocks/common.py` |
| `repos/base.py` | 702 | `Repository` (522), `Loader` (62), `_reads_a_fact` (18), `_natural_key` (7) | `Repository` is 522 of 615 lines: its methods split by job into modules of `base/` that the class composes; the rest stays |
| `core/wiki/subject.py` | 699 | `Subject` (350), `_row_fields` (38), `_publish_once` (31), `computed_values` (23) | `Subject` is 350 of 573 lines: its methods split by job into modules of `subject/` that the class composes; the rest stays |
| `facts/world5/hole/justice_rules.py` | 684 | `_Atoms` (177), `read_justice_rules` (42), `_changes` (31), `_letters` (27) | `justice_rules/` package: `_Atoms`, `read_justice_rules` and `_changes` each with the helpers only it calls; shared helpers in `justice_rules/common.py` |
| `facts/enemy/boss_rules.py` | 683 | `_splices` (34), `_fights` (33), `_kills` (32), `_delay` (25) | `boss_rules/` package: `_splices`, `_fights` and `_kills` each with the helpers only it calls; shared helpers in `boss_rules/common.py` |
| `core/logic/dispatch.py` | 680 | `_scan_on` (140), `dispatch_by_function` (48), `settled_by` (46), `scan` (32) | `dispatch/` package: `_scan_on`, `dispatch_by_function` and `settled_by` each with the helpers only it calls; shared helpers in `dispatch/common.py` |
| `core/store/update.py` | 678 | `run_update` (87), `Build` (55), `UpdateResult` (42), `build_steps` (37) | `update/` package: `run_update`, `Build` and `UpdateResult` each with the helpers only it calls; shared helpers in `update/common.py` |
| `core/logic/values.py` | 665 | `_next_value` (40), `_frozen_containers` (27), `_value_name` (24), `_after_writes` (23) | `values/` package: `_next_value`, `_frozen_containers` and `_value_name` each with the helpers only it calls; shared helpers in `values/common.py` |
| `facts/misc/event_minigames.py` | 647 | `_chains` (42), `_wheel` (39), `_landed_in` (31), `_trigger_selectors` (30) | `event_minigames/` package: `_chains`, `_wheel` and `_landed_in` each with the helpers only it calls; shared helpers in `event_minigames/common.py` |
| `core/cli/sweep.py` | 646 | `_one` (84), `run` (72), `add_parser` (70), `_name` (70) | `sweep/` package: `_one`, `run` and `add_parser` each with the helpers only it calls; shared helpers in `sweep/common.py` |
| `core/export/images.py` | 645 | `ImageExport` (96), `export_images` (73), `_folders` (60), `_filenames` (48) | `images/` package: `ImageExport`, `export_images` and `_folders` each with the helpers only it calls; shared helpers in `images/common.py` |
| `tests/test_questions.py` | 641 | `test_the_public_column_bullet_is_an_address_and_the_samples_are_internal` (30), `project` (24), `test_a_ragged_index_shows_its_row_and_width` (21) | one test file per module under test; the largest groups (`test_the_public_column_bullet_is_an_address_and_the_samples_are_internal`, `project`, `test_a_ragged_index_shows_its_row_and_width`) first |
| `core/logic/layout.py` | 637 | `_deepened` (47), `_fold` (42), `_factors` (41), `_wrapped` (40) | `layout/` package: `_deepened`, `_fold` and `_factors` each with the helpers only it calls; shared helpers in `layout/common.py` |
| `core/tools/port/port.py` | 625 | `_spec` (52), `candidates` (48), `_model_source` (41), `_repo_source` (34) | `port/` package: `_spec`, `candidates` and `_model_source` each with the helpers only it calls; shared helpers in `port/common.py` |
| `core/tools/saves/save_slots.py` | 619 | `propose` (86), `Ceiling` (43), `main` (41), `_save_pass` (37) | `save_slots/` package: `propose`, `Ceiling` and `main` each with the helpers only it calls; shared helpers in `save_slots/common.py` |
| `facts/shapes/holes.py` | 617 | `Formula` (68), `Spliced` (67), `Terms` (38), `Calls` (29) | `holes/` package: `Formula`, `Spliced` and `Terms` each with the helpers only it calls; shared helpers in `holes/common.py` |
| `tests/test_save_slots.py` | 606 | `TestCorroboration` (60), `TestTheTableAnAlignmentTakesNamesFrom` (46), `TestTheOverrideKey` (35) | one test file per module under test; the largest groups (`TestCorroboration`, `TestTheTableAnAlignmentTakesNamesFrom`, `TestTheOverrideKey`) first |
| `tests/test_bonuses.py` | 605 | `test_the_talents_that_raise_a_max_level_are_a_stat_of_their_own` (15), `test_what_the_game_sums_over_what_is_worn_is_one_bonus_per_item` (14), `test_the_repositories_hold_the_bonus_curves` (14) | one test file per module under test; the largest groups (`test_the_talents_that_raise_a_max_level_are_a_stat_of_their_own`, `test_what_the_game_sums_over_what_is_worn_is_one_bonus_per_item`, `test_the_repositories_hold_the_bonus_curves`) first |
| `core/extract/mbs_pass.py` | 601 | `_map_payload` (50), `_snippet_payload` (43), `_maps` (38), `mbs_pass` (35) | `mbs_pass/` package: `_map_payload`, `_snippet_payload` and `_maps` each with the helpers only it calls; shared helpers in `mbs_pass/common.py` |
| `core/wiki/client.py` | 600 | `Wiki` (452), `_by_asked_title` (25), `_same` (10), `Revision` (7) | `Wiki` is 452 of 494 lines: its methods split by job into modules of `client/` that the class composes; the rest stays |
| `core/wiki/changes.py` | 591 | `_row` (38), `empty` (36), `_field` (36), `_sections` (35) | `changes/` package: `_row`, `empty` and `_field` each with the helpers only it calls; shared helpers in `changes/common.py` |
| `repos/talent/talent_book_repo.py` | 590 | `TalentBookRepo` (423), `_unique` (14), `_levels` (11), `_best_form` (9) | `TalentBookRepo` is 423 of 467 lines: its methods split by job into modules of `talent_book_repo/` that the class composes; the rest stays |
| `core/store/release.py` | 589 | `release` (96), `_Applied` (57), `ReleaseResult` (51), `read_fragment` (46) | `release/` package: `release`, `_Applied` and `ReleaseResult` each with the helpers only it calls; shared helpers in `release/common.py` |
| `core/wiki/rule_formula.py` | 587 | `_Writer` (338), `CostRead` (63), `RuleCost` (32), `rule_cost` (26) | `_Writer` is 338 of 497 lines: its methods split by job into modules of `rule_formula/` that the class composes; the rest stays |
| `subjects/enemy.py` | 584 | `enemy_rows` (123), `class_drops` (58), `boss_facts` (35), `_pages` (32) | `enemy/` package: `enemy_rows`, `class_drops` and `boss_facts` each with the helpers only it calls; shared helpers in `enemy/common.py` |
| `core/store/report.py` | 579 | `Changelog` (214), `write_markdown` (41), `_maps` (41), `build_changelog` (36) | `report/` package: `Changelog`, `write_markdown` and `_maps` each with the helpers only it calls; shared helpers in `report/common.py` |
| `facts/world7/table_rules.py` | 578 | `read_egg_rules` (44), `read_harvest_rules` (34), `read_breeding_rules` (22), `read_gem_cost` (17) | `table_rules/` package: `read_egg_rules`, `read_harvest_rules` and `read_breeding_rules` each with the helpers only it calls; shared helpers in `table_rules/common.py` |
| `core/export/ts_export.py` | 567 | `write_typescript` (61), `data_source` (57), `ts_type` (54), `_literal` (42) | `ts_export/` package: `write_typescript`, `data_source` and `ts_type` each with the helpers only it calls; shared helpers in `ts_export/common.py` |
| `subjects/events/page.py` | 566 | `Events` (215), `_minigame` (47), `box_lines` (27), `_shop` (22) | `page/` package: `Events`, `_minigame` and `box_lines` each with the helpers only it calls; shared helpers in `page/common.py` |
| `subjects/gaming.py` | 563 | `Gaming` (248), `fertilizer` (27), `fertilizer_formulas` (23), `palette` (19) | `Gaming` is 248 of 406 lines: its methods split by job into modules of `gaming/` that the class composes; the rest stays |
| `tests/test_rederive_is_asked_for.py` | 563 | `run_compare` (39), `update_archive` (29), `test_update_asked_for_at_the_time_says_what_that_costs` (21) | one test file per module under test; the largest groups (`run_compare`, `update_archive`, `test_update_asked_for_at_the_time_says_what_that_costs`) first |
| `core/tools/reports/question_renderers.py` | 559 | `unnamed_column_question` (52), `save_slot_question` (41), `unnamed_row_question` (38), `written_question` (35) | `question_renderers/` package: `unnamed_column_question`, `save_slot_question` and `unnamed_row_question` each with the helpers only it calls; shared helpers in `question_renderers/common.py` |
| `repos/item/item_source_repo.py` | 557 | `ItemSourceRepo` (403), `_unique` (17), `_numbered` (12) | `ItemSourceRepo` is 403 of 432 lines: its methods split by job into modules of `item_source_repo/` that the class composes; the rest stays |
| `core/coverage/not_yet_read.py` | 553 | `_code` (54), `gather` (43), `NotYetRead` (42), `_unread_sections` (28) | `not_yet_read/` package: `_code`, `gather` and `NotYetRead` each with the helpers only it calls; shared helpers in `not_yet_read/common.py` |
| `core/logic/run_rule.py` | 553 | `RuleRunner` (165), `run_rule` (33), `exact_levels` (25), `_call_name` (24) | `run_rule/` package: `RuleRunner`, `run_rule` and `exact_levels` each with the helpers only it calls; shared helpers in `run_rule/common.py` |
| `core/tools/saves/save_slot_report.py` | 545 | `_save_section` (71), `_ceiling_section` (50), `_reach_section` (48), `_agreement_section` (43) | `save_slot_report/` package: `_save_section`, `_ceiling_section` and `_reach_section` each with the helpers only it calls; shared helpers in `save_slot_report/common.py` |
| `core/wiki/update_day.py` | 543 | `render` (87), `Findings` (47), `hand_marked_padding` (24), `width_changes` (23) | `update_day/` package: `render`, `Findings` and `hand_marked_padding` each with the helpers only it calls; shared helpers in `update_day/common.py` |
| `core/logic/rewrite_expressions.py` | 540 | `Expressions` (436), `_or_arms` (24), `_is_attribute_table` (11), `_accesses_a_map` (6) | `Expressions` is 436 of 477 lines: its methods split by job into modules of `rewrite_expressions/` that the class composes; the rest stays |
| `core/tools/port/port_coverage.py` | 535 | `_Triage` (69), `verify` (56), `_summary` (50), `classify` (36) | `port_coverage/` package: `_Triage`, `verify` and `_summary` each with the helpers only it calls; shared helpers in `port_coverage/common.py` |
| `core/extract/evaluate.py` | 534 | `Evaluator` (370), `unescape` (29), `parse_number` (21), `_js_str` (11) | `Evaluator` is 370 of 454 lines: its methods split by job into modules of `evaluate/` that the class composes; the rest stays |
| `core/tools/checks/value_bundle.py` | 533 | `convert` (45), `engine_classes` (42), `_call` (40), `_membership` (34) | `value_bundle/` package: `convert`, `engine_classes` and `_call` each with the helpers only it calls; shared helpers in `value_bundle/common.py` |
| `tests/test_cli.py` | 532 | `TestLogicResolvesTheVersionThroughTheArchive` (139), `TestWithProposalsAndMarkdown` (82), `_minimal_invocations` (32) | one test file per module under test; the largest groups (`TestLogicResolvesTheVersionThroughTheArchive`, `TestWithProposalsAndMarkdown`, `_minimal_invocations`) first |
| `core/store/new.py` | 527 | `_gather_art` (41), `write_new` (36), `_logic` (34), `payload` (31) | `new/` package: `_gather_art`, `write_new` and `_logic` each with the helpers only it calls; shared helpers in `new/common.py` |
| `core/tools/reports/index_atlas.py` | 527 | `write_unknowns` (74), `used_indexes` (47), `build` (45), `main` (39) | `index_atlas/` package: `write_unknowns`, `used_indexes` and `build` each with the helpers only it calls; shared helpers in `index_atlas/common.py` |
| `core/diff/presentation.py` | 508 | `RowStyle` (161), `style_of_model` (58), `_descendants` (25), `words` (22) | `presentation/` package: `RowStyle`, `style_of_model` and `_descendants` each with the helpers only it calls; shared helpers in `presentation/common.py` |
| `core/tools/scenes/map_diff.py` | 507 | `page` (50), `main` (49), `differences` (49), `summary` (37) | `map_diff/` package: `page`, `main` and `differences` each with the helpers only it calls; shared helpers in `map_diff/common.py` |
| `core/wiki/changelog_history.py` | 504 | `History` (66), `build` (41), `write` (26), `entities` (24) | `changelog_history/` package: `History`, `build` and `write` each with the helpers only it calls; shared helpers in `changelog_history/common.py` |
| `core/wiki/upload.py` | 504 | `plan_page` (85), `read_credentials` (39), `credentials` (39), `check_safe` (34) | `upload/` package: `plan_page`, `read_credentials` and `credentials` each with the helpers only it calls; shared helpers in `upload/common.py` |
| `core/store/capture.py` | 498 | `capture` (90), `_store_inputs` (53), `_entry` (51), `check_stated_version` (48) | `capture/` package: `capture`, `_store_inputs` and `_entry` each with the helpers only it calls; shared helpers in `capture/common.py` |
| `repos/misc/asset_repo.py` | 496 | `AssetRepo` (165), `_Naming` (96), `resource_records` (39), `_row_name` (35) | `asset_repo/` package: `AssetRepo`, `_Naming` and `resource_records` each with the helpers only it calls; shared helpers in `asset_repo/common.py` |
| `tests/test_cost_formula.py` | 496 | `test_every_coral_cost_formula_is_the_games_rule` (36), `test_every_tome_points_formula_is_the_games_rule` (23), `test_every_arcade_curve_is_the_games_scaling` (22) | one test file per module under test; the largest groups (`test_every_coral_cost_formula_is_the_games_rule`, `test_every_tome_points_formula_is_the_games_rule`, `test_every_arcade_curve_is_the_games_scaling`) first |
| `core/tools/port/ts_values.py` | 488 | `compare` (68), `Verdict` (49), `_match` (37), `_levelled` (36) | `ts_values/` package: `compare`, `Verdict` and `_match` each with the helpers only it calls; shared helpers in `ts_values/common.py` |
| `core/logic/simplify_hoists.py` | 483 | `_name_repeats` (54), `_worth_naming` (30), `_units` (27), `_entry_name` (26) | `simplify_hoists/` package: `_name_repeats`, `_worth_naming` and `_units` each with the helpers only it calls; shared helpers in `simplify_hoists/common.py` |
| `tests/test_scene_code.py` | 483 | `test_a_created_actor_carries_the_settings_pushed_for_it` (23), `test_a_portal_takes_its_colour_from_its_map_and_its_own_id` (20), `test_a_type_that_resizes_only_certain_pictures_is_read_by_name` (18) | one test file per module under test; the largest groups (`test_a_created_actor_carries_the_settings_pushed_for_it`, `test_a_portal_takes_its_colour_from_its_map_and_its_own_id`, `test_a_type_that_resizes_only_certain_pictures_is_read_by_name`) first |
| `core/logic/rewrite_effects.py` | 482 | `Effects` (270), `_first_assignment` (31), `_captured` (21), `_and_operands` (15) | `Effects` is 270 of 401 lines: its methods split by job into modules of `rewrite_effects/` that the class composes; the rest stays |
| `core/extract/maps.py` | 481 | `Actor` (109), `read_map` (76), `Map` (59), `_actor` (29) | `maps/` package: `Actor`, `read_map` and `Map` each with the helpers only it calls; shared helpers in `maps/common.py` |
| `core/tools/checks/oracle.py` | 477 | `Game` (116), `main` (44), `_Sections` (32), `check` (27) | `oracle/` package: `Game`, `main` and `_Sections` each with the helpers only it calls; shared helpers in `oracle/common.py` |
| `facts/shapes/offer.py` | 477 | `chain_offer` (41), `_fills_of` (39), `pieces_offer` (35), `fills_offer` (32) | `offer/` package: `chain_offer`, `_fills_of` and `pieces_offer` each with the helpers only it calls; shared helpers in `offer/common.py` |
| `core/bonuses/resolve.py` | 474 | `Source` (137), `Resolver` (112), `bonus_terms` (31), `Total` (19) | `resolve/` package: `Source`, `Resolver` and `bonus_terms` each with the helpers only it calls; shared helpers in `resolve/common.py` |
| `core/app/publish.py` | 468 | `changelog_drafts` (45), `write_sandbox` (34), `change_list_text` (29), `write_plan` (23) | `publish/` package: `changelog_drafts`, `write_sandbox` and `change_list_text` each with the helpers only it calls; shared helpers in `publish/common.py` |
| `core/logic/rewrite_statements.py` | 467 | `Statements` (424), `_receiver_assignment` (16) | `Statements` is 424 of 440 lines: its methods split by job into modules of `rewrite_statements/` that the class composes; the rest stays |
| `tests/test_enemy_group.py` | 467 | `TestMaps` (59), `TestEnemyNav` (57), `TestSubTables` (55) | one test file per module under test; the largest groups (`TestMaps`, `TestEnemyNav`, `TestSubTables`) first |
| `core/diff/whole.py` | 464 | `runs` (35), `_spans` (35), `changes` (33), `plain` (31) | `whole/` package: `runs`, `_spans` and `changes` each with the helpers only it calls; shared helpers in `whole/common.py` |
| `core/naming/subjects/save_slots.py` | 463 | `collect` (66), `_write_route` (40), `_aligned_names` (40), `_routes` (37) | `save_slots/` package: `collect`, `_write_route` and `_aligned_names` each with the helpers only it calls; shared helpers in `save_slots/common.py` |
| `core/tools/saves/save_spans.py` | 460 | `survey` (56), `Dossier` (53), `_dossier` (41), `main` (38) | `save_spans/` package: `survey`, `Dossier` and `_dossier` each with the helpers only it calls; shared helpers in `save_spans/common.py` |
| `core/wiki/columns.py` | 460 | `Spread` (50), `Picture` (39), `List` (33), `Template` (29) | `columns/` package: `Spread`, `Picture` and `List` each with the helpers only it calls; shared helpers in `columns/common.py` |
| `repos/misc/stat_bonus_repo.py` | 458 | `StatBonusRepo` (294), `stat_stores` (16), `stat_names` (16), `stat_views` (15) | `StatBonusRepo` is 294 of 392 lines: its methods split by job into modules of `stat_bonus_repo/` that the class composes; the rest stays |
| `tests/test_archive.py` | 457 | `test_the_comparisons_run_from_the_archive_with_no_live_tree` (32), `extract` (30), `test_a_capture_holds_everything_the_four_comparisons_read` (28) | one test file per module under test; the largest groups (`test_the_comparisons_run_from_the_archive_with_no_live_tree`, `extract`, `test_a_capture_holds_everything_the_four_comparisons_read`) first |
| `core/extract/mbs_types.py` | 453 | `Typedefs` (39), `_place` (36), `_gather` (34), `MbsType` (34) | `mbs_types/` package: `Typedefs`, `_place` and `_gather` each with the helpers only it calls; shared helpers in `mbs_types/common.py` |
| `core/tools/port/ts_changelog.py` | 452 | `_only_theirs` (51), `_preamble` (49), `main` (47), `_values_changed` (36) | `ts_changelog/` package: `_only_theirs`, `_preamble` and `main` each with the helpers only it calls; shared helpers in `ts_changelog/common.py` |
| `core/bonuses/places.py` | 451 | `rule_places` (109), `place_of` (36), `_subject` (31), `_atoms` (24) | `places/` package: `rule_places`, `place_of` and `_subject` each with the helpers only it calls; shared helpers in `places/common.py` |
| `core/logic/highlight.py` | 448 | `Kind` (38), `cut` (35), `classify` (30), `to_document` (27) | `highlight/` package: `Kind`, `cut` and `classify` each with the helpers only it calls; shared helpers in `highlight/common.py` |
| `core/bonuses/stacking.py` | 445 | `_kinds` (80), `_reaches_store` (23), `term_stacking` (19), `_transparent` (19) | `stacking/` package: `_kinds`, `_reaches_store` and `term_stacking` each with the helpers only it calls; shared helpers in `stacking/common.py` |
| `core/tools/checks/statements.py` | 438 | `Draws` (69), `resolver` (35), `Store` (31), `_slot` (28) | `statements/` package: `Draws`, `resolver` and `Store` each with the helpers only it calls; shared helpers in `statements/common.py` |
| `facts/shapes/fills.py` | 438 | `Fills` (131), `_bare` (24), `_test` (21), `_replaced` (21) | `fills/` package: `Fills`, `_bare` and `_test` each with the helpers only it calls; shared helpers in `fills/common.py` |
| `tests/test_wiki_changed_only.py` | 435 | `_map` (18), `test_a_page_whose_fact_is_missing_is_refused_by_name_and_another_still_builds` (14), `_Good` (13) | one test file per module under test; the largest groups (`_map`, `test_a_page_whose_fact_is_missing_is_refused_by_name_and_another_still_builds`, `_Good`) first |
| `tests/test_layout.py` | 434 | `TestGoingDeeper` (80), `TestATernaryValueBreaksAtItsOwnJoins` (41), `TestAnApostropheInTheGamesOwnProse` (30) | one test file per module under test; the largest groups (`TestGoingDeeper`, `TestATernaryValueBreaksAtItsOwnJoins`, `TestAnApostropheInTheGamesOwnProse`) first |
| `facts/misc/event_box_drop.py` | 430 | `_terms` (51), `read_event_box_drop` (42), `_tokens` (32), `_after_drop` (23) | `event_box_drop/` package: `_terms`, `read_event_box_drop` and `_tokens` each with the helpers only it calls; shared helpers in `event_box_drop/common.py` |
| `core/app/capture_view.py` | 429 | `Loaded` (38), `save_payload` (32), `function_name` (30), `page_context` (27) | `capture_view/` package: `Loaded`, `save_payload` and `function_name` each with the helpers only it calls; shared helpers in `capture_view/common.py` |
| `core/extract/writes.py` | 429 | `SlotWrite` (49), `write_at` (31), `find_slot_reads` (29), `written_together` (27) | `writes/` package: `SlotWrite`, `write_at` and `find_slot_reads` each with the helpers only it calls; shared helpers in `writes/common.py` |
| `core/logic/handlers.py` | 429 | `records_of_handlers` (33), `find_handlers` (31), `HandlerRecord` (28), `tables_read` (26) | `handlers/` package: `records_of_handlers`, `find_handlers` and `HandlerRecord` each with the helpers only it calls; shared helpers in `handlers/common.py` |
| `core/wiki/update_checks.py` | 429 | `affected` (37), `readers_of` (28), `would_break` (24), `table_changes` (24) | `update_checks/` package: `affected`, `readers_of` and `would_break` each with the helpers only it calls; shared helpers in `update_checks/common.py` |
| `models/base.py` | 428 | `Model` (211), `column` (47), `held` (28), `RowWidthError` (15) | `Model` is 211 of 301 lines: its methods split by job into modules of `base/` that the class composes; the rest stays |
| `facts/dungeons/frog_cauldron.py` | 426 | `_stages` (38), `_counts` (38), `_spawns` (32), `_chops` (29) | `frog_cauldron/` package: `_stages`, `_counts` and `_spawns` each with the helpers only it calls; shared helpers in `frog_cauldron/common.py` |
| `core/wiki/picture_index.py` | 425 | `PictureIndex` (66), `WikiFiles` (53), `Rule` (44), `build` (42) | `picture_index/` package: `PictureIndex`, `WikiFiles` and `Rule` each with the helpers only it calls; shared helpers in `picture_index/common.py` |
| `core/tools/labelling/existing.py` | 424 | `open_repository` (56), `_columns` (34), `field_edits` (33), `repository_text` (32) | `existing/` package: `open_repository`, `_columns` and `field_edits` each with the helpers only it calls; shared helpers in `existing/common.py` |
| `core/logic/annotate.py` | 422 | `Annotator` (309), `Resolver` (26), `resolvers` (17), `_tidy` (8) | `Annotator` is 309 of 360 lines: its methods split by job into modules of `annotate/` that the class composes; the rest stays |
| `core/tools/reports/unnamed_columns.py` | 421 | `unnamed_columns` (54), `UnnamedColumn` (34), `section_of` (28), `nested_placeholders` (28) | `unnamed_columns/` package: `unnamed_columns`, `UnnamedColumn` and `section_of` each with the helpers only it calls; shared helpers in `unnamed_columns/common.py` |
| `repos/misc/text_mark_readout_repo.py` | 421 | `TextMarkReadoutRepo` (341), `_entries` (13), `_cell` (11), `_counted` (8) | `TextMarkReadoutRepo` is 341 of 380 lines: its methods split by job into modules of `text_mark_readout_repo/` that the class composes; the rest stays |
| `core/extract/grants.py` | 420 | `Grant` (49), `_bounds` (37), `_as_grant` (29), `_modules` (25) | `grants/` package: `Grant`, `_bounds` and `_as_grant` each with the helpers only it calls; shared helpers in `grants/common.py` |
| `facts/misc/event_boxes.py` | 420 | `_boxes` (55), `read_event_boxes` (30), `_rare` (26), `_counter` (26) | `event_boxes/` package: `_boxes`, `read_event_boxes` and `_rare` each with the helpers only it calls; shared helpers in `event_boxes/common.py` |
| `core/tools/assets/asset_families.py` | 418 | `main` (69), `Family` (63), `find_sites` (51), `match_repositories` (46) | `asset_families/` package: `main`, `Family` and `find_sites` each with the helpers only it calls; shared helpers in `asset_families/common.py` |
| `core/bonuses/terms.py` | 417 | `Formulas` (76), `_in_percent` (29), `_save_indexes` (28), `term_nodes` (27) | `terms/` package: `Formulas`, `_in_percent` and `_save_indexes` each with the helpers only it calls; shared helpers in `terms/common.py` |
| `core/naming/verdicts.py` | 417 | `Row` (61), `judge` (58), `Route` (30), `Tally` (26) | `verdicts/` package: `Row`, `judge` and `Route` each with the helpers only it calls; shared helpers in `verdicts/common.py` |
| `repos/item/sources/rewards.py` | 416 | `code_grants` (73), `worship` (40), `level_up_gift` (37), `arcade` (33) | `rewards/` package: `code_grants`, `worship` and `level_up_gift` each with the helpers only it calls; shared helpers in `rewards/common.py` |
| `tests/test_app_server.py` | 412 | `served` (35), `test_find_answers_from_a_builds_index` (32), `test_a_decision_takes_one_key_and_there_is_no_route_that_takes_a_list` (30) | one test file per module under test; the largest groups (`served`, `test_find_answers_from_a_builds_index`, `test_a_decision_takes_one_key_and_there_is_no_route_that_takes_a_list`) first |
| `subjects/construction.py` | 411 | `Construction` (202), `_tiny_cogs` (22), `_tiny_cog_start` (21), `_salts` (14) | `Construction` is 202 of 305 lines: its methods split by job into modules of `construction/` that the class composes; the rest stays |
| `facts/misc/darts_rules.py` | 410 | `_wind` (40), `_shown` (25), `_guard` (24), `_scope_of` (18) | `darts_rules/` package: `_wind`, `_shown` and `_guard` each with the helpers only it calls; shared helpers in `darts_rules/common.py` |
| `facts/shapes/trace.py` | 409 | `_shape_marks` (36), `trace` (34), `_spread` (32), `_functions` (23) | `trace/` package: `_shape_marks`, `trace` and `_spread` each with the helpers only it calls; shared helpers in `trace/common.py` |
| `facts/misc/killroy_shop_rules.py` | 408 | `_shown` (35), `_candy` (33), `_offer` (28), `_tier_first_offers` (26) | `killroy_shop_rules/` package: `_shown`, `_candy` and `_offer` each with the helpers only it calls; shared helpers in `killroy_shop_rules/common.py` |
| `core/cli/resolve.py` | 407 | `sections_for` (65), `bundle_for` (57), `Resolution` (33), `resolve` (32) | `resolve/` package: `sections_for`, `bundle_for` and `Resolution` each with the helpers only it calls; shared helpers in `resolve/common.py` |
| `core/logic/rewrite.py` | 407 | `Rewriter` (250), `_uses_of` (18), `_Uses` (16), `Rewritten` (14) | `Rewriter` is 250 of 331 lines: its methods split by job into modules of `rewrite/` that the class composes; the rest stays |
| `facts/misc/killroy_room_rules.py` | 407 | `_shape` (46), `_choice` (46), `_drops` (30), `_first_slot` (25) | `killroy_room_rules/` package: `_shape`, `_choice` and `_drops` each with the helpers only it calls; shared helpers in `killroy_room_rules/common.py` |
| `tests/test_wiki_prose.py` | 405 | `TestNoValueLosesItsFirstCharacter` (66), `TestReadingIsOneRequestForFiftyPages` (57), `TestAbsentAndEmptyAreDifferentAnswers` (46) | one test file per module under test; the largest groups (`TestNoValueLosesItsFirstCharacter`, `TestReadingIsOneRequestForFiftyPages`, `TestAbsentAndEmptyAreDifferentAnswers`) first |
| `core/diff/canonical.py` | 404 | `_engine_noise` (40), `_first_argument` (39), `_flip_comparisons` (29), `_primary_start` (28) | `canonical/` package: `_engine_noise`, `_first_argument` and `_flip_comparisons` each with the helpers only it calls; shared helpers in `canonical/common.py` |
| `core/diff/data.py` | 403 | `diff_keyed` (47), `ExportDiff` (42), `RepoDiff` (40), `diff_repo` (38) | `data/` package: `diff_keyed`, `ExportDiff` and `RepoDiff` each with the helpers only it calls; shared helpers in `data/common.py` |
| `tests/conftest.py` | 403 | `pytest_terminal_summary` (52), `fake_overrides` (48), `extracted` (42) | one test file per module under test; the largest groups (`pytest_terminal_summary`, `fake_overrides`, `extracted`) first |
| `core/cli/archive.py` | 402 | `_add_capture` (65), `run_capture` (52), `run_rederived` (50), `_capture_label` (34) | `archive/` package: `_add_capture`, `run_capture` and `run_rederived` each with the helpers only it calls; shared helpers in `archive/common.py` |

## 5. Layout

### E1. The target tree: `<layer>/<area>/<system>/`
Files: idleonwikibot/repos/**, idleonwikibot/models/**, idleonwikibot/overrides/layout/places.toml, idleonwikibot/repos/places.py, idleonwikibot/repos/registry.py
Now: 529 repositories resolve to 101 area/system places in 16 areas (World 7 100, World 5 69, World 2 52, World 6 40, Account 38, World 4 38, World 3 37, World 1 32, Plumbing 27, Items 19, Talents 18, Enemies 17, General 14, Events 13, NPCs 8, Cards 7). Today's folders disagree with them: `repos/misc` (105 files) holds repositories of at least 6 areas (Account 30, General 12, Events 11, Plumbing 11, World 6 9, World 2 8, ...); `repos/item` holds 14 that are not Items (World 1 8, World 2 2, World 3 2, Cards 1, Events 1); `repos/world7` holds a World 3 and a World 4 repository; `repos/world6` a World 7; `repos/world1` a General and a World 7; `repos/world3` 2 Account. 43 repositories are declared in `facts/`: 33 by shapes (`facts/shapes/pieces.py` alone across 7 areas, `join.py` across 3, `variants.py` across 2) and 10 by hand facts.
After:
```
idleonwikibot/repos/<area>/<system>[/<subsystem>]/<repo>.py     e.g. repos/world_5/the_caverns/the_bell/...
idleonwikibot/models/<area>/<system>/<model>.py                 a model sits with its repository
idleonwikibot/subjects/<area>/<system>/<subject>.py             (E2)
idleonwikibot/repos/_core/   base.py, overrides/, places.py, registry.py, ... (the 30 files with no repository)
idleonwikibot/models/_core/  base.py, types.py, enums/, common/ (the 57 model files no repository owns)
```
Folder names are `places.folder` (the export already uses it), so one function names both.
Payoff: high. One rule for where anything goes; the wiki already groups this way.
Effort: L
Risk: **Decide:** whether repositories declared in `facts/` move to their places or stay with their facts. A move touches every key that names a moved module's path: up to 373 `constants.toml` keys, `_reads.json` (every page reads as code-changed once on the next `--changed-only`), `port_map.toml`, `renamed.toml`. Proof per step: the export byte-identical (folders already come from places), the touched tests, `test_constants_guard` with the rewritten keys.

### E2. Subjects have no declared place
Files: idleonwikibot/subjects/*, idleonwikibot/subjects/caverns/*, idleonwikibot/subjects/events/*, idleonwikibot/subjects/royal_armory/*, idleonwikibot/subjects/spelunking/*
Now: 121 subject files, 104 in one folder; a subject's place is computed from the repositories its page read (`places.subject_place`), so it is known only after a build.
After: the move reads each subject's place from the newest build's `_reads.json` once and files it; a subject reading many systems goes to `subjects/all_systems/`. **Decide:** a subject declares its place (as a repository does), or the computed place stays the rule and the folder follows it.
Payoff: medium
Effort: M
Risk: as E1.

### E3. Move order
Files: idleonwikibot/repos/**, idleonwikibot/models/**, idleonwikibot/subjects/**
After, each step one task, merged alone, proven by identical output:
1. A `move-places` command in `core/tools/` (lasting: the next new system uses it): computes each file's target from `places.toml`, moves it with `git mv`, rewrites imports and every module-path key (constants, port map, renamed). Dry run prints the plan.
2. `repos/_core` and `models/_core` (no behaviour; imports only).
3. One area per task, smallest first (Cards, NPCs, Events, General, Enemies, Talents, Items, Plumbing, Account, then Worlds 1–7): repositories and their models together.
4. Subjects, after E2's ruling.
5. The size test's exception paths and the merge review's "Placed where it belongs" check follow each step.
Payoff: high (it makes E1 safe)
Effort: M for the command, S per area after it
Risk: a missed import fails at import time, not silently; the touched tests import every moved module.

## 6. Folders

### F1. `item-pages/` and `.claude/scratch/`: no reader
Files: item-pages/*, .claude/scratch/*
Now: `item-pages/` holds 2 tracked files (`notes.json`, `pages.json`, 956 KB), a snapshot of 2,094 item pages and 54 notes taken 2026-09-07; no Python module reads it, one note in `.claude/notes/` names it. `.claude/scratch/` holds 31 tracked files (564 KB) of two finished tasks' scratch work; no module reads it.
After: **Decide** for each: drop (git history keeps them), or move `item-pages/` under `.claude/context/state/` as a dated snapshot.
Payoff: medium. Two folders a new reader has to ask about.
Effort: S
Risk: none to output.

### F2. `reports/`: one generated file
Files: reports/*, idleonwikibot/core/tools/reports/questions.py, idleonwikibot/paths.py
Now: `reports/questions-for-the-developer.md` is the public question list, written by `core/tools/reports/questions.py`. `paths.REPORTS_ROOT` is a different folder (`idleonwikibot/reports/`, the tools' Markdown reports, 26 entries).
After: **Decide:** keep `reports/` as the one public output, or move the question list into `idleonwikibot/reports/` beside the other reports, leaving one reports folder.
Payoff: low
Effort: S
Risk: a moved file changes the path the question list is shared from.

### F3. `outside_data/`: read by 10 modules and 2 tests
Files: outside_data/*, idleonwikibot/paths.py
Now: 34 tracked files (2.6 MB): `oracle/` (the game's own answers) and `saves/`, read through `paths.ORACLE_ROOT` and `SAVES_ROOT` by 10 package modules (the oracle checks, the save-slot tools, the question list, the index atlas) and 2 test files.
After: needed. **Decide:** keep at the root (it is data from outside the game's bundle), or fold under `tests/fixtures/` where only tests read it; the oracle checks are commands, so it stays.
Payoff: low
Effort: S
Risk: none.

### F4. `wiki/`: needed, and its rule is already enforced
Files: wiki/*, idleonwikibot/core/wiki/handover.py
Now: 468 tracked files (3.3 MB): 320 `.wiki`, 134 `.lua`, 9 `.css`, 4 `.json`, 1 `.md`; read by `handover.save_local`, `wiki-pages`, `wiki-sandbox` and `wiki-check folder`, mapped by `wiki/_pages.json`.
After: no change. The guide's rule (handed-over pages only) and `wiki-check folder` already hold it.
Payoff: low
Effort: none
Risk: none.

## 7. The bot docs

### G1. No `CLAUDE.md`; a knowledge index
Files: .claude/standards/*, .claude/context/*, docs/*, README.md
Now: no `CLAUDE.md` exists in the repository or the user's home. The project's knowledge sits in: the standards (4 files, 1,087 lines; `wiki_editing.md` 645), `.claude/context/` (380 files, 18 MB, of which `drafts-W62` is 13 MB, in 13 `drafts-<task>` folders), 106 decision files, `docs/` (14 files, 6,719 lines), `README.md` (184 lines), and the session memory index outside the repository (66 lines; at least 6 pairs say one rule twice: lean usage, worktree removal, names outside, repositories first, module styling, agent messages).
After: `CLAUDE.md` at the root, at most 80 lines: what the package does; where each layer lives; **the seams** (the shared mechanism to extend, one line each: game text → `GameText`; numbers → `core/wiki/numbers.py`, `Numdisplay`; code facts → shapes and `code_literals.py`; rules → `run_rule`; places → `places.toml`; tables → `Subject`, `Module:GameTable`; wiki I/O → `core/wiki/client.py`; overrides → `FOLDER_OF` and a check; tests → cuts and `newest`); the rules files by area; where decisions are.
Payoff: high. The seams are what the copies in section 1 missed.
Effort: S
Risk: none. **Decide** the shape.

### G2. Area rules that name their seams
Files: .claude/standards/wiki_editing.md, .claude/standards/coding_style.md, .claude/standards/architecture_patterns.md, .claude/standards/merge_review.md
Now: `wiki_editing.md` mixes three kinds of text: rules for a wiki task, the wiki's own behaviour (Cargo, Scribunto, TemplateStyles quirks), and the bot's commands. A worker reads all 645 lines for any task.
After: `standards/wiki_rules.md` (permission, publishing, numbers, cards: the rules), `docs/wiki-behaviour.md` (how Cargo and Scribunto behave here: reference), and per-area rules (`standards/facts.md`, `standards/subjects.md`, `standards/repositories.md`), each opening with its seam and its check.
Payoff: medium
Effort: M
Risk: a rule lost in the move; the split is checked line by line against the old file.

### G3. Finished tasks' context
Files: .claude/context/*
Now: 13 `drafts-<task>` folders (W58 to W88), 3 `handoff-*` files and the `W*` inventories in `context/state/`, most of them tasks on the finished list.
After: **Decide:** move a finished task's drafts to `.claude/archive/` (kept, out of the reading path) or drop them (git history keeps them).
Payoff: low
Effort: S
Risk: none.
