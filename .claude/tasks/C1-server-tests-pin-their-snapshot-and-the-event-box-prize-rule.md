# Task C1 — Main's checks green: server tests, old builds, stale citations

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** L
`tests/test_friend_bonuses.py`, `tests/test_export.py`, `core/extract/server_pass.py`,
`repos/server/`, `facts/misc/event_boxes.py`, the box rules repository

Two findings filed by Task 36, one brief. Part 1 first: it turns main's tests green.

## Five server-snapshot tests fail on main

**Touches:** `tests/test_server_data.py`, `tests/test_friend_bonuses.py`, `tests/test_export.py`, the server pass

### Measured

On main `78400fe5` (2026-10-15), run in the main checkout with `-m "not slow"`:

- `test_server_data.py::test_the_pass_writes_each_document_read_and_nothing_refused`:
  the pass writes `_server_tournament_history` (1), `_server_leaderboard_history`
  (6) and two more sections before `_server_vars` (78); the test expects only
  `_server_vars`.
- `test_server_data.py::test_a_bundle_no_snapshot_was_taken_against_gets_no_section`:
  a bundle with no snapshot still gets `_server_tournament_history`.
- `test_server_data.py::test_server_variables_are_a_repository_keyed_by_name`:
  `GameVERSION` was taken `2026-10-14T06:11:46Z`; the test expects
  `2026-09-28T23:20:33Z`.
- `test_friend_bonuses.py::test_each_bonus_is_dated_by_the_builds_that_offered_it`:
  `KeyError: 'from'` on Total Damage.
- `test_export.py::TestRegistry::test_every_registered_repository_builds[1.22]`:
  `TournamentSeasonRepo` built empty on 1.22 and recorded no problem naming
  `_server_tournament_history`.

The tournament sections arrived with the Pet Mart and Tournament pages; the
snapshot time follows the newest snapshot in the server archive.

### What to build

The server tests pin what they read (a fixed snapshot, not the archive's
newest), the pass's expected sections include the tournament ones or a bundle
with no snapshot gets none, and `TournamentSeasonRepo` names its missing
section when it builds empty.

## The event box's replacing prize is read on no build

**Touches:** `facts/misc/event_boxes.py`, `repos/` (the box rules), the Events tables

### Measured

The `event_boxes` fact's `rare` rule (a prize replacing the roll on every Nth
box below a count, or on 1 in M others, at K-1 in max(A - B x opened, F)) is
`null` for every box on all 53 archived builds, and the old reader's pattern
matched nothing in the 171 pre-1.00 bundles either. It was written for the
Easter egg's Bunny Ears, the 2021 Summer Cooler's Summer Shell and the Phone
Box's Apple Launch Hat.

On 1.22 the counted roll is still compiled into two boxes' branches, with no
prize after it:

    (0 == OptionsListAccount[25] % 5 && 1e3 > OptionsListAccount[25] || 1 == randomInt(1, 3e3))
      && randomInt(1, 0 | Math.max(500 - 3 * OptionsListAccount[25], 1))

(the other: `400 - 2 x opened`, at least 30, 1 in 1e3). Its result is
discarded: the box gives its rolled item whatever the draw.

### What to build

Find on which builds, if any, a box's code awards the replacing prize, from
the bundles. Where none does, the rule is not the game's: drop `rare` from the
fact and every table line drawn from it. Where some do, read it on those
builds and check the tables state the builds it applies to.

## Merged in

This task also does these briefs' work; each is done when its own acceptance holds.

- **W126**, [Fix the checks the item-templates branch shipped red](parts/W126-fix-the-checks-the-item-templates-branch-shipped-red.md): its brief is part of this task, acceptance included.
- **W129**, [State the rule, not the task or decision number](parts/W129-state-the-rule-not-the-task-or-decision-number.md): its brief is part of this task, acceptance included.
- **W133**, [Build StatBonusRepo, AssetRepo and TalentLibraryVipRepo on builds older than the tables they read](parts/W133-stat-bonus-and-asset-repos-build-on-builds-before-their-tables.md): its brief is part of this task, acceptance included.

## Added 2026-11-04: `event_pet_gambles` refuses 1.09 to 1.18c

After the full `facts-history` run on main (the run following T2's path change), `test_a_fact_that_read_a_build_reads_every_later_one[event_pet_gambles]` fails. The `pet` piece needs `Event_SpectacularPetType` and `Event_SpectacularPetCost` together in one function, and those builds have neither, then read again from 1.19. Read what those builds hold: the spectacular pet gamble absent or written another way. Make the fact read every build from 1.00 on, or state the gap as the game's with a check. Never edit the expected list.

## Added 2026-12-16: main's remaining red tests, then move-places

Start only after W115b and W21 have both merged to main, and merge main into this branch first.
- **Failing on main:**
  - `test_tournament` (the Tournament page);
  - `test_friend_bonuses` (its 1.22 cut lacks `_server_vars_history`, which main's 1.22 never had);
  - `test_places` and `test_move_places` (they read main's run trace);
  - `test_item_routes::test_no_source_is_mined_from_a_repository_that_only_mentions_an_item`;
  - `test_item_source::TestEndToEnd::test_a_bundle_read_from_an_archive_extracts` (expects 1 extracted section, gets 5 since extraction also writes server sections).

  Fix each one's cause; never edit an expected value to follow a build.
- **move-places:** `test_every_module_sits_in_its_place` lists the modules out of place (78 on main before W115b, about 266 after). Run `move-places` once no other branch has files in flight, in one commit with nothing else. Then check that ruff, mypy and the guards pass and that the exported pages are byte-identical.
- **Parallel fact workers race on the query cache:** `core/extract/code_literals.py` `_keep_asked` replaces `generated/cache/whole_bundle_queries.json` with `os.replace` from several workers at once, and on Windows one fails with PermissionError (seen in an output-compare run). Make the write safe under parallel workers.
- **wiki-update's reach finder reports 0 reached** for sends whose changed rows are read by live pages (Skilling and Bonuses data on 1.26: 57 and 51 readers, 0 reached). Find why the changed rows match no reader, and test it with a cut.
- **LimitedSpecials shows build labels instead of dates:** since the history relabel, 8 rows of Module:LimitedSpecials/data.json show the early-access label ("0.1.60") where readers need the date the special appeared ("2022-07-12"). The page reads the capture's date from the history, not its label. Hold the page until then; test with a cut.

- `tests/test_places.py::test_a_subject_page_reads_a_repository_of_its_declared_system` fails on main: its `_reads.json` trace is stale; regenerate the trace or make the test read the current one.
- `wiki-upload` treats a build's changelog hub as created once (`Ownership.CREATED`, `wiki_upload._planned`): a hub sent whole and later split keeps its single-page call, which overruns the include and Lua limits and renders blank. Let the hub's invoke line move between `page_text` and `split_text`, keeping notes an editor added, or split before the first send.
- An offline `wiki-changes` never measures, so a large build is drawn whole. Make `wiki-upload` refuse a changelog data page over the include size before it sends.
- 1.26 changelog rows: the Card Sets bonus is named "{% Skill Exp (Multi)" because its number isn't filled into the text. The Tournament leaderboard places are player names from the server, not game content, so mark them plumbing. The Daily Gifts misc reward is named by its key, "Misc".
- The changelog cell's id rule (`_ID` in `core/wiki/changelog_page/cells.py`) needs a digit, so an item id with none (`PremiumGem`) is shown raw instead of as its item. Draw any key the item table holds as that item.
- 1.26 changelog rows that still show internal names: the Celestial Skull task monster `mushG` (draw it as the enemy), the gift sets' `Plushie4`, and the plushie text `+{ $` (not filled).
- `library` run in a worktree writes `repos/world_1/ore_muncher/index.py`, because Ore Muncher is placed in World 1 while its repositories are under `world_7/`. Move the repositories (and models) to `world_1/` to match the place, or make `library` follow the folder.
- `BossRules.heal` (`models/enemies/bosses/boss_rules.py`) is typed `Numeric`, but 1.26 gives a list (`[1.5, 2.0, 2.0]`), so pydantic warns while serializing during `sprites` and `extract`. Type it like `BossEntry.heal` (`list[Numeric] | Numeric`) and check the readers.
- The export cache served a stale empty `MineheadOpponentFightRepo` on 1.27 after `_server_vars.json` appeared in the sections. A repository that builds nothing because a declared section is missing must key that section as missing, or skip the cache, so the section appearing rebuilds it. Until then, `export --no-cache` clears it.
- The generated `Module:Changelog/builds.json` disagrees with the live list. It names the early-access builds `0.1.x`/`0.2.x` where the live list has `EA …` labels, and its counts for 1.00–1.08 differ. Uploading it would rewrite 225 entries, so 1.27 was added to the live list by hand on 2026-12-19. Make the generated list match the live labels (the archive relabel) and recount, so `wiki-upload --tree changes` adds only the new build. It also plans 100 History pages with every changelog send; those need their own go.
- Spelunking held on 1.27: `TextMarkReadoutRepo`, where `readouts.toml` says `ResGridSquares[5]` carries `}` on 21 rows and 1.27 has 23. Check the two new rows are read, update the count, then send `Module:Spelunking/data.json`.
- `wiki-update` exits 1 after a clean send when an unrelated page is held. Exit 0 when everything asked for was sent.
- 1.27 history records were written at capture with `"edition": null`, because `event_screen` and `event_pet_gambles` read nothing then. The Giftmas 2026 event-pet row has `"from": null` (no start date). Re-derive the 1.27 history now that both facts read, which needs `archive history --redo <label>` (T5), and resend `Module:EventPets/data.json`.
- The 1.27 → 1.27a changelog has 0 tables, though `SpecificItemRepo` changed the Wreath Nametag's Misc 1 from "100% Total Damage" to "100% Damage Bonus" (both rows, `EquipmentNametag46` and `EquipmentNametagReplica46`). On 1.27 the same repository published as Items › Worn Item, so the field is hidden from the changelog or the comparison dropped it. A stat a player reads must reach the changelog. Fix it, then publish Changelog/1.27a (with a go) and add 1.27a to the live builds list.
