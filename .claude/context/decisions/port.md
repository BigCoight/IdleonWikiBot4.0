# The 3.0 port gap

Read for porting repositories or touching the coverage tracker.

Decision numbers are global across every file
in this directory, so they never collide and never need renumbering.


53. **The port source is the fork at
    `C:/Users/AJZul/Desktop/IdleonWork/IdleonWikiBot3.0-master`,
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

78. **This run ports the six item leaves and `SpecificItemRepo`; `ItemRepo`
    waits.** Settled 2026-08-25. The brief said `ItemRepo` has ten dependencies.
    Measured through the closure it has far more: `SourceRepo` brings 16 of its
    own and `DetDropsRepo` brings `DropTableRepo`, `EnemyTableRepo` and
    `SubTableRepo`, which pull in the whole enemy group. **About 30 repositories
    stand between here and `ItemRepo`**, so promising it in one run would mean
    either a commit nobody can review or a repository built on guesses.

    What is delivered instead is the part that is self-contained: the six leaves
    -- `CardDropChanceRepo`, `FishingToolkitRepo`, `RecipeRepo`,
    `StampDescriptionRepo`, `StorageOrderRepo`, `TrapBoxRepo` -- and then
    `SpecificItemRepo`, which is the repository the maintainer actually named and
    which needs nothing outside that set. `ItemRepo` stays on the tracker with
    its real closure written down, so the next run starts from a measured number
    rather than the brief's ten.

79. **An item whose `typeGen` no subtype handles is exported as a `BaseItem`, and
    the unhandled type is recorded as a problem.** 3.0 collected them in a local
    `havntDone` set and printed it. Measured against 1.19 that loses **41 items**:
    `aError` 23, `aRecipe` 7, `aTalentBook` 5, `NothingERROR` 5, `dExpOrb` 1 --
    which is exactly the gap between the 2,441 items the game ships and the 2,400
    rows in 3.0's published `SpecificItemRepo.json`.

    Both halves matter. The item still reaches the export, because its `common`
    block is real data and dropping it is the silent loss decision 6 exists to
    prevent; and one `version.problem(...)` per unhandled `typeGen` says plainly
    that it was not classified. Raising instead was rejected: a `typeGen` the
    game invents in a patch would take the whole export down, and the point of
    the problem list is that one bad row does not lose the other 2,440.

80. **The TypeScript emitter learns discriminated unions.** `SpecificItemRepo`
    is one table of 20 different models. The emitter wrote one interface from
    `repo.model_class()` and asserted every row as that type, so a `WeaponItem`'s
    `reach` would have been an excess property and `tsc` would have rejected the
    file.

    So a repository whose rows are of mixed classes now emits every subtype's
    interface plus a union aliasing them, discriminated on `typeGen`. The two
    alternatives were both worse: one flat model with every field optional is the
    widening `coding_style.md` forbids and throws away the interfaces decision 2
    keeps deliberately, and splitting into 20 repositories turns one export file
    into 20 and diverges from 3.0 for no gain.

81. **`Card` gains `category` and `order`.** 3.0's `CardData` carries the set a
    card belongs to and its position within that set; 4.0's `CardRepo` flattened
    the 13 sets and kept neither, because at the time nothing read them. The
    ported `CardItem` embeds the card's data, so without these two the wiki loses
    what it shows today.

    `CardRepo` already iterates the sets, so both are free where it stands.
    Computing them a second time inside `SpecificItemRepo` was rejected: the same
    derivation in two places drifts, and it would leave `CardRepo`'s own export
    poorer than 3.0's for no reason. `CardRepo.json` gains two fields; that is a
    deliberate change to an already-exported repository, not a diff to explain
    away.

82. **3.0's `miscUp2` bug is fixed, not reproduced.** `StatItem.getMisc2` reads
    `if not item.UQ2val == 0 and item.UQ2txt == "0"`, where its sibling
    `getMisc1` reads `if item.UQ1val == 0 and item.UQ1txt == "0"`. The `not` is
    on the wrong operand, so the guard fires for items that *have* a second bonus
    and misses the ones that do not.

    Measured: 996 of 1,180 equipment items carry `UQ2val == 0` and
    `UQ2txt == "0"`, and **744 rows of 3.0's published `SpecificItemRepo.json`
    carry `miscUp2: "00"`** as a result. This is the same class of thing as the
    `SaltLickRepo` bug already recorded, and is handled the same way: 4.0 emits
    an empty string, and the difference is listed as intended rather than
    investigated again at the next comparison.

83. **The five hand-authored item tables live in one
    `overrides/item_tables.toml`.** `skillNames` (7), `toolSkills` (7),
    `pouches` (8), `stampTypes` (3) and `cardNames` (13) come out of 3.0's
    `helpers/Constants.py`, which is exactly the Python-holds-hand-data pattern
    `repos/overrides.py` was written to end.

    One file rather than three because all five are item-side lookups read by one
    repository, and a patch that adds a skill or a card set should have one
    obvious place to be added. They are small enough that splitting them by
    subject would scatter five short tables across three documents without making
    any of them easier to find.

84. **A card's drop chance is the highest any source gives, and a card with no
    source has none.** Two halves of the same question, both settled by the
    maintainer on 2026-08-26.

    Three tables list card drops -- the overworld monster's, the dungeon
    version's, and the fishing pools -- and they disagree on **38 cards** in
    1.19. 3.0 kept whichever it read last, which was the dungeon pass, and
    **20 cards were therefore published at a drop chance of 0** while the
    monster they actually come from drops them normally. Taking the highest is
    both what a player wants to know and independent of read order, which the
    old answer was not.

    The second half: **51 card items appear in no drop table at all**, and 3.0
    gave them a chance of 1 -- a hundred per cent. That is right for a
    guaranteed quest card and fabricated for a card whose source simply is not
    modelled yet, and the two are indistinguishable in the output. So
    `dropChance` is optional and those 51 carry nothing, which says the thing
    that is true.

    A related correction fell out of the same reading: 3.0 tested a drop's name
    against the first *four* characters, so `CardPack6` -- a card pack, not a
    card -- got a drop-chance row that nothing ever looked up. The prefix is
    `Cards`.
