# The 3.0 port gap

Read for porting repositories or touching the coverage tracker.

Decision numbers are global across every file
in this directory, so they never collide and never need renumbering.


53. **The port source is the fork at
    `C:/Users/AJZul/Downloads/IdleonWikiBot3.0-master/IdleonWikiBot3.0-master`,
    165 repositories, and it is the denominator coverage is measured against.**
    There are two 3.0 trees on disk and the brief measured the wrong one.
    `Desktop/IdleonWork/IdleonWikiBot3.0` is the maintainer's own, 120 repositories, stopped
    at the 2.28 era; the fork is a **strict superset** -- `set(own) - set(fork)`
    is empty -- and carries the World 6 and 7 tables the game has since added.

    The choice was already made in practice and only needed stating: eight 4.0
    repositories exist *only* in the fork (`BubbaUpgradeRepo`,
    `ZenithMarketRepo`, `LegendTalentRepo`, `CoralReefUpgradeRepo`,
    `OrionUpgradeRepo`, `ResearchGridBonusRepo`, `BigFishBonusRepo` and the
    spelunking `UpgradeRepo`), so they were ported from it. Measuring against the
    120 would report those eight as having no source at all and would hide 45
    real targets. The cost accepted is that the fork is someone else's work and
    its newer repositories have not been checked by the maintainer; the triage answers that
    by evidencing each row rather than trusting the fork's shape.

    This corrects the brief's headline: the gap is **111 fork repositories with
    no same-named 4.0 class**, not 78, and 4.0 has 61 repository classes, not 59
    -- two files hold two repositories each, which is also how three already-ported
    repositories went on being reported as outstanding.

54. **The tracker measures coverage over every fork repository; the triage that
    lets it do so is hand-maintained in `overrides/port_map.toml` and is
    machine-verified on every run.** `docs/still-to-port.md` answered "what did
    the generator choke on", which is a different question from "what is
    missing" and a much smaller one. Measured: of 165 fork repositories the
    generator recorded 38 and dropped **127 before any record** -- 51 as already
    ported and 76 through six unrecorded `continue`s. It also listed three
    repositories that had since been ported, because its already-ported test
    matched model-module stems rather than repository classes.

    Renames and deliberate drops are a human's judgement, so they go in TOML with
    `overrides/`'s usual `evidence` field, not into Python. What is *not* left to
    prose is the check: a claimed rename must name a 4.0 repository that exists
    and that reads at least one section the fork repository read, or the report
    raises. Name similarity is not evidence, and this is the failure the brief
    called the worst outcome available -- `EnemyRepo` -> `MonsterRepo` and
    `PostOfficeRepo` -> `PostOfficeUpgradeRepo` were both plausible and both
    wrong. Verified renames: `DungItemRepo` -> `DungeonItemRepo`,
    `DungEnhanceRepo` -> `DungeonEnhancementRepo`, `EnemyDetailsRepo` ->
    `MonsterRepo`, `TalentNameRepo` -> `TalentRepo`.

55. **`tools/port.py` is no longer throwaway, which answers Task 08's first open
    question.** It was excluded from the refactor on the grounds that it was a
    one-off with 39 repositories left in it. There are 111, the generator can now
    emit none of them without help, and it is the only thing that knows what the
    fork contains -- so it is the instrument the coverage number is measured
    with, and it has to be readable. Its silent `continue`s are the defect, not
    its length.

56. **The three aggregators are ported as real 4.0 repositories.** `ItemRepo`,
    `EnemyRepo` and `SourceRepo` join other repositories into one nested model.
    4.0 already has the mechanism -- annotated dependency attributes resolved
    topologically -- so an aggregator is an ordinary repository whose sections
    tuple is empty. Leaving the join to whoever consumes the export was rejected:
    it would move a decision about what an item *is* out of the place that can
    fail loudly about it. They are late work regardless: `SourceRepo` alone has
    **16** dependencies, not the eight the brief says, and 347 lines. `ItemRepo`
    will be built without `notes` and without the wiki `itemSet`, because both
    come from repositories decision 3 drops; the absence is recorded on the row
    rather than filled with an empty value.

57. **`SpecificItemRepo` keeps its 20 subtypes.** The fork dispatches on
    `typeGen` into `ArmourItem`, `WeaponItem`, `ObolItem`, `StampItem` and 16
    others. One model with every field optional would be a much smaller port and
    is exactly the widening `coding_style.md` forbids -- and it would flatten the
    TypeScript interfaces decision 2 keeps deliberately. One model per file, a
    discriminated union on `typeGen`.

58. **The next batch after the item repositories is the enemy group**, and the
    NPC group waits. Eight repositories -- `DropTableRepo`, `EnemyTableRepo`,
    `SubTableRepo`, `BossDetailRepo`, `EnemyNavRepo`, `MapDataRepo`,
    `DungEnemyRepo`, `DetDropsRepo` -- plus `MapNameRepo` and `MapPortalsRepo`,
    which `MapDataRepo` needs. It has a foundation the NPC group does not:
    `MonsterRepo` is already ported and is what all eight key off.

69. **The 3.0 fork moves to `Desktop/IdleonWork/`, beside this project.** Settled
    2026-08-25, closing the question Task 09 raised. It had been in `Downloads/`,
    which is not a place things are kept, while being both the port source and
    the denominator of the coverage number -- clear it and
    `tools/port_coverage` cannot run at all.

    No Python hardcodes the path: `survey` and the coverage report take it as an
    argument. So this is a move plus the paths quoted in `tech_stack.md`,
    `current_state.md` and the Task 09 brief, not a code change.

72. **`NpcHeadRepo` keeps 3.0's rolled values as overrides; only NPCs added later
    are rolled fresh.** The maintainer, 2026-08-25: *"make overwrites for the
    ones that exist already, but all new ones should be randomly generated."*

    This closes the question decision 4 left open. 3.0's `doMMM` and `doStarsign`
    called `random.choice` on an unseeded global, once, only for NPCs with no
    wiki page -- so the values were rolled once and are not reproducible from the
    code. They survive in the 3.0 tree's exported `NpcHeadRepo.json`: **95 NPCs,
    94 with a maiden name and star sign, 95 with a birth weight.**

    Lifting that table into `overrides/` keeps every value the wiki already
    shows, which reseeding would have changed. A new NPC has nothing to preserve,
    so it gets a fresh assignment seeded from its name, stable thereafter, as
    decision 4 describes.
