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
