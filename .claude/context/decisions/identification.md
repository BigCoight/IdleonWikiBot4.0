# Naming things the game does not name

Read for asset families, section indices, or the developer question list.
Decision numbers are global across this directory.

67. **What the bundle cannot settle goes to `docs/questions-for-the-developer.md`,
    with its evidence.** The developer holds the master documentation, so the list
    is asked in one go rather than a question at a time. The bar is `overrides/`':
    a question carries what is already known, so the answer is a confirmation and
    not an explanation from scratch.

74. **The scene table is a fourth naming route for `AssetRepo`, and it wins over
    the family route.** `extract/scenes.py` writes `sections/<v>/_scenes.json`,
    read through the ordinary section mechanism.

    Ordering is the point: `scene-15` also splits into the family `scene-` at
    index 15, and the game's own table must beat a hand-written binding. Binding
    `scene-` through `overrides/asset_families.toml` was rejected for inverting
    that evidence order.

75. **Twenty proposals per review round, and only from real evidence.** A family
    enters a round only if the bundle builds its filename by name. Padding a round
    out with the next-best size matches would fill it with the coincidences
    decision 24 exists to exclude, so the tool prints fewer than twenty rather
    than reaching. 53 of 325 qualify, so rounds run out of evidence before they
    run out of families.

76. **The 372 numbered save-state slots are a dead end, recorded as a settled
    limit in `docs/architecture.md`.** Measured: of the three containers sharing a
    name with a shipped section, the slots the logic uses fall *inside* the
    shipped table's row count 13 times in 14 -- so matching by name produces
    confident wrong labels on well-behaved-looking data and trips a bounds check
    only once. Naming these needs the game's *writes*, a different analysis over a
    different part of the bundle. That is where a future attempt starts.

77. **The three suspected off-by-ones stay bound and stay open.** The maintainer:
    *"leave them for now, lets come back to it."* `Spelunky[34]`, `Spelunky[37]`
    and `HolesInfo[52]` keep `evidence = "rule"`. Recorded so the next worker
    knows it was deferred, not missed.

## Task 15 — landed, 2026-08-25

`tools/questions.py` ships. The rules that outlived the build:

- **It generates the save-slot and ragged-index sections only.** Asset families
  have their own generator; nothing measures the "small confirmations" section.
- **Verdicts persist in `overrides/save_containers.toml`** (`name`, `verdict`,
  `evidence`); ragged indices persist in `overrides/section_indexes.toml`. The
  generator reads both live rather than trusting a report to be fresh.
- **A shared section name never silently resolves a save container.**
  `save.Research[12]` is the player's research levels, unrelated to entry 12 of
  the shipped `Research` table (decision 76). The shared name is reported as a
  caveat, never used to drop a question.
- **`docs/questions-internal.md` shares the same analysis pass** and carries the
  internal consequences the public document must never contain. Regenerating one
  regenerates the other, so they cannot drift.
- **The public document is checked for this project's vocabulary before it is
  written, and the check is a test.** Enforced at generation, not by proofreading.

109. **Internal ids are resolved to the display names the game already ships.
     This is a lookup, not a proposal.** The maintainer, 2026-08-26, on companions
     having a display name the repository never reads.

     Seven tables key an internal id to a name, in two shapes:
     `scripts.MonsterDefinitions` at `.Name` (410) and `scripts.ItemDefinitions`
     `2`-`6` at `.common.displayName` (2,460). **2,796 ids carry one.**
     `babaMummy` -> `King_Doot`, `slimeB` -> `Glunko_The_Massive`.

     **The firewall matters more than the join.** Task 10's other half is
     inference and only ever proposes; this half is provable and is applied
     directly. Same split Task 11 carries between rewrites and inferred names.

     Measured gap: **899 rows across six repositories** -- 6,300 rows have a
     nameable key, but `ItemDetailRepo` and `MonsterRepo` already resolve theirs.
     The first probe said 724 because it only looked one level into each value and
     missed every nested `displayName`, undercounting 3.9x. **Re-measure before
     building**; a differently-shaped table would be invisible to that probe too.

     Build one resolver repositories opt into, not six copies, and **report the
     rows it cannot name** -- six companions and nine `StorageOrderRepo` rows have
     no shipped name, and hiding them turns a visible gap into an invisible one.

117. **The shipped-name resolver is scoped to a namespace, and never falls
     back.** Task 10, 2026-08-26, from the re-measurement decision 109 asked for.

     **52 internal ids exist in both definition tables and mean different
     things** -- `Copper` is a mining node and `Copper_Ore`; `Crystal1` is
     `Crystal_Crabal` and `Desert_Topaz`; `OakTree` is `Oak_Tree` and
     `Oak_Logs`. All 52 are monster-vs-item; none are item-vs-item. **Six are
     live in `CompanionRepo`**, so the obvious flat `id -> name` map, built
     items-first, names six companions after gemstones -- confidently, on data
     that looks perfectly well behaved.

     So a repository states which namespace its keys live in
     (`names_from = NameSource.MONSTER`), and there is no "try one, then the
     other" mode: a fallback is exactly how the wrong answer gets in. It is
     decision 24's failure in a new place, with the same fix.

     The resolver reads `ItemDetailRepo` and `MonsterRepo` rather than the raw
     sections. That costs two of 2,460 item names -- padding those repositories
     drop -- and buys the guarantee that a resolved name is one the data layer
     agrees exists. Two parses of the same table can disagree.

118. **Fifteen repositories, not six, and the wider scope was the maintainer's
     call.** Re-measured on 1.20a: nine more have a nameable key and no display
     name -- `DetDrops` 780, `EnemyTable` 353, `EnemyNav` 146, `MapData` 115,
     `DungeonEnemy` 48, `FishingToolkit` 28, `KeychainBonus` 25, `BossDetail`
     18, `RefineryCost` 9. **2,455 of 2,715 rows named.**

     `EnemyNav`'s docstring refuses name resolution, and that stands: it refuses
     the *model* reaching into a repository. The resolver sits at repository
     level and hands the model a plain value, so the stage boundary holds.

119. **Names are stored spaced, in a field called `display_name`.** Settled by
     precedent rather than asked: `ItemDetail.display_name` and `Monster.name`
     already store `DisplayText`, which despaces. A second convention would make
     the same name compare unequal depending on which repository it came from.

     A row the game names nothing is `None`, never the id repeated back --
     decision 22 again. 260 rows are `None` and
     `tools/shipped_names.py` lists every one, because a resolver that hides
     them turns a visible gap into an invisible one.

120. **`Companion.id` is an internal id, not display text.** It was typed
     `DisplayText`, which despaces, so `fm_frog` was stored and keyed as
     `fm frog` and joined nothing. Decision 109's "six companions with no
     shipped name" was **four**; `Abacus_Frog` and `Bin_Goosey` were lost to the
     type, not to the game.

     Retyped to `str`, on the maintainer's approval, knowing it changes two
     exported keys. Verified: across 156 JSON exports of 1.20a, that and the new
     `displayName` field are the *only* differences.

121. **`slimeB`'s duplicate is reported, not fixed.** Both rows resolve to
     `Glunko_The_Massive`, so naming does not explain it. Row 96 is the game's
     own unreleased entry (`Not_officially_in_the_game_and_may_never_be`) and
     row 160 is the real companion; because `add()` keeps the first, the keyed
     export publishes the placeholder and drops Glunko.

     The maintainer's call was to say so and change nothing: it is a
     placeholder-detection question, and folding it into a provable lookup would
     put an inferred judgement behind decision 109's firewall.

122. **A family every file of which another route already names is not
     proposed.** Task 10, 2026-08-26. Measured on 1.20a: **ten of the round's
     twenty slots** were families at 100% named -- `EquipmentKeychain`,
     `InvStorage`, `CardsZ`, `NPCtoken` and six more -- because the filename
     *is* an item's internal name and `AssetRepo` had already answered.

     The round is capped at twenty (decision 75), so a settled family in it
     displaces a real one. 72 of 353 gathered families are excluded this way,
     and the count is reported **apart from** the 23 confirmed by hand: the two
     are settled by different things, and one number would hide which.

     Asked of `AssetRepo`, not recomputed from the item table, for decision
     117's reason. A partly-named family stays in -- `StampB` at 57 of 58 still
     has a question.
