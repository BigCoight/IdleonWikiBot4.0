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

111. **A drop is one model with a `kind` enum, not six classes.** Every row in
     `DropTables` and `MonsterDrops` is exactly four columns -- measured, 2,087
     of 2,087 -- and 3.0's six subclasses (`ItemDrop`, `RecipeDrop`,
     `TalentDrop`, `CoinDrop`, `CardDrop`, `SubTableDrop`) declare the same four
     fields between them. Only the wikitext they render differs, and rendering
     is not the model's job in 4.0.

     This is deliberately the opposite answer to decision 57, and for the same
     reason: there the 20 item subtypes carry genuinely different fields, so one
     flat model would have been the widening `coding_style.md` forbids. Here six
     identical classes would be ceremony, and would emit six identical
     TypeScript interfaces. `DropKind` is a `StrEnum` derived from the item
     name, so the classification is still stated rather than left to the
     consumer.

112. **The 26 drops the game splices in at runtime are carried, in
     `overrides/drop_inserts.toml`.** They are in no extracted section, because
     the game adds them to `CustomMaps.DropTables` and `CustomMaps.MonsterDrops`
     after load. Each entry cites the byte offset in the 1.20 bundle where the
     engine does it, which is the evidence an override needs.

     Eighteen obols go into `DropTable1`-`8`, `14`-`16` and `SuperDropTable1`-`3`;
     `Crystal1` and `Crystal2` are guaranteed drops from the World 1 and 2
     bosses; two `SmithingRecipes4` rows are spliced onto `pincermin` and
     `thermostat`. Leaving them out would publish drop tables that disagree with
     the game by 26 rows.

     **The obol chances scale by `(1 + Tasks[2][1][0]/20)`, a save value**, and
     the whole block is gated on it exceeding 0. So there is no unscaled truth
     to publish: at T=0 the obols do not drop at all. T=1 is the lowest value at
     which they do, is what 3.0 baked in, and is what the wiki shows; the
     assumption is stated on the file rather than hidden in a constant.

     **Two 3.0 defects are corrected.** It attached `Crystal1` to `wolfA` and
     `Crystal2` to `Boss2A` only; the bundle splices them for all three
     difficulties, so `wolfB`/`wolfC` and `Boss2B`/`Boss2C` get them too.

113. **A boss attack keeps its damage whether or not anyone knows its name.**
     `BossDetails` ships 122 damage values across 18 boss/difficulty rows. 3.0
     named them from a hand table and keyed the attacks *by name*, so its 20
     `filler` entries collided and **19 of the 122 values were silently
     discarded** -- `Boss4A` publishes 2 attacks where the game ships 7. Another
     21 are published under invented names, `Attack1` to `Attack7`.

     So attacks are an ordered list carrying `index` and `damage` always, and
     `name` only where a real one is known -- 25 names in
     `overrides/enemy_tables.toml` covering 75 of the 122. This is decision 22 applied to a second table: a name the wiki
     invented is worse than an admitted blank, because it looks like an answer.
     Keeping 3.0's shape was rejected -- it trades 19 real numbers for 20 labels
     that say nothing.

114. **`MapDataRepo` keeps 3.0's keying, and says nothing about the repeats.**
     327 maps, 119 distinct enemies. The ordered view holds every map in the
     game's order; the keyed view holds the first map each enemy appears on,
     which is what the wiki looks up. Repeats go through `append` rather than
     `add`, so the base class's duplicate-key reporting stays quiet -- an enemy
     living on two maps is ordinary, not a fault in the game's data, and ~200
     problems on a clean build would drown the ones that matter. Same shape as
     `CardDropChanceRepo`'s gather-first pass.

     `MapNameRepo` has the same collision from the other end: 161 of its 327
     internal names are the game's padding `Z`. That is what
     `is_placeholder` is for, overridden as `CardRepo` does -- kept in the
     ordered export, where position is an index the other map tables use, and
     out of the keyed one.

154. **Three repositories that differ only by section name share one base, and
     one model.** Task 09, 2026-08-26. `CardBonusRepo`, `CardSetBonusRepo` and
     `EtcBonusRepo` read `IDforCardBonus`, `IDforCardSETbonus` and
     `IDforETCbonus`; in the fork their three `generateRepo` bodies are
     byte-identical apart from the section, each running the same regular
     expression over section text.

     4.0's extractor hands all three over as a mapping of id to text, so nothing
     is left to differ. `repos/bonusmap/base.py` holds the loop and each
     subclass declares only its section; the module is called `base.py` because
     the registry skips that name, which is how an abstract repository stays out
     of discovery.

     One model, not three, for decision 111's reason: identical fields do not
     earn separate classes, and three would emit three identical TypeScript
     interfaces. Which table an entry came from is the repository, not the row.

     **The id is read, never counted.** `IDforCardBonus` and `IDforETCbonus`
     start at 1 and `IDforCardSETbonus` at 0, and every card in the game points
     at these by number, so numbering by position would shift two tables of the
     three. The sort is numeric for the same reason -- the section arrives as a
     JSON object, and `"10"` sorts before `"2"` as text.

155. **A transformation 3.0 applied for the wiki's benefit is not ported.** Task
     09, 2026-08-26, settling the same question in three places at once.

     `ArenaBonusRepo` called `.title()` on every description. That capitalises
     the first *character* of a word, so `UNLOCKS_3RD_MOB|BATTLE_SLOT` was
     published as `Unlocks 3Rd Mob Battle Slot` -- the exact failure
     `types.titlecase` already documents. The game writes these in capitals and
     4.0 keeps them, because casing is presentation and belongs to whatever
     renders it.

     The same answer removes two wrapper models. 3.0's `DungTrait` held one
     `name` field and `QtylessComponent` held one `item` field, so a trait list
     exported as `[{"name": "+5 Max HP"}]` and a slab row as
     `{"item": {"item": "Copper"}}` -- a tree to carry a string. A trait has no
     second property in the game's data, so it is a string; if one ever gains a
     field it becomes a model again.

     Keeping 3.0's output byte-identical was rejected: it would mean publishing
     `3Rd` forever to avoid a diff explained in one line, and decision 82 already
     settled that a 3.0 defect is corrected and listed as intended rather than
     reproduced.

156. **A source repository is matched by its file stem *or* its class name.**
     Task 09, 2026-08-27. `tools/port_coverage` keys its rows on the fork's file
     stems, because that is what `overrides/port_map.toml` names and what a
     human reading the tracker sees; but every dependency edge in the fork is
     written in *class* names, and **8 of its 165 files disagree** --
     `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`, `NPCNoteRepo.py` holds
     `NpcNoteRepo`, and six more in the spelunking package.

     Testing only the stem was wrong twice over. It reported
     `TaskDescriptionsRepo` as outstanding while counting the 4.0
     `TaskDescriptionRepo` as a repository with no source at all, which is a
     point of coverage in each direction; and it left two dependency edges
     pointing at nothing, so `TunnelRepo` read as unblocked when it waits on
     `DiscoveryRepo`.

     A candidate now carries both names. The stem stays the identity -- renaming
     the override keys would be a migration for no gain -- and the class name is
     an alias tested alongside it. Renaming the fork's eight files was rejected:
     it is someone else's tree and the port source has to stay comparable.

157. **A column whose values are mostly numeric and sometimes a word is a
     string, not a coerced blank.** Task 09, 2026-08-27.

     Two turned up in one batch. `SpelunkRocks` column 7 holds a number on the
     first rock of each tunnel -- 1, 50, 1500, up to 1.75e28 -- and the letter
     `f` on the other 105. `TaskShopDesc` column 6 holds a number on all 43
     finished rows and the word `cost` on the five the game has not written yet,
     whose other columns read `IDK_YET`, `Descline2` and `Blank`.

     Making either `None` means adding `f` and `cost` to `types.BLANK_WORDS`,
     which **every model in the tree shares**. A bare `f` appears 196 times
     across 8 sections and four of those are read by repositories that already
     export, so widening the blank vocabulary is a measured change of its own
     with its own `format` question -- not a detail of porting two tables.

     Refusing the row instead was rejected for the usual reason: it would drop
     105 of 115 rocks from the ordered export and shift every index into it. The
     string keeps what the game actually shipped, and the column is on the
     developer question list where the answer will settle its type.

158. **A repository that reads several sections names the one its unnamed
     columns are in.** Task 09, 2026-08-27. `Repository.columns_from`.

     `tools/unnamed_columns` refused a multi-section repository outright, and it
     was right to: "column 6" does not say column 6 of *what*, and picking the
     first declared section would address a column of whichever happened to be
     written first. But that left `IslandInfoRepo` -- the first such repository
     with an unnamed column -- unable to ask its question at all, which is the
     opposite of what the sweep is for.

     So the repository says. `columns_from` is checked against `sections` and a
     name it does not read is refused, because a wrong section is exactly the
     confident wrong answer the guard existed to prevent. Left `None` by the
     repositories reading one section, where there is nothing to disambiguate.

159. **A ragged index may be named by its contents, and the atlas says so.**
     Task 09, 2026-08-27. `evidence = "content"` in
     `overrides/section_indexes.toml`.

     Five indices were read by a repository and by no logic rule at all:
     `Research[30]` and `[36]`, `Spelunky[6]`, `[7]` and `[14]`. `rule` evidence
     was never going to arrive for them -- `_rules.json` does not mention any of
     the five -- so the choice was to name them from what they hold or to leave
     two repositories unported forever.

     `Spelunky[6]` is fifteen place names beside fifteen ascending numbers and
     fifteen unlock sentences, read where the game lists tunnels. That is not
     the coincidence decision 24 refuses: a size match says two tables are the
     same length, and this says a list *is* a list of places. Every such entry
     carries a `note` saying what the contents are, so the reasoning is on the
     row rather than in a commit message.

     Weaker than `rule` and recorded as such. If the game's logic ever reads one
     of these, the stronger evidence replaces the weaker.

160. **An aggregator carries references, not copies.** Task 09, 2026-08-27,
     settling for `UsesRepo` and `SourceRepo` what decision 56 left open.

     3.0's `UsesRepo` stored a rendered display name beside every reference --
     `"Boxing Gloves Recipe"`, `"Copper Ore Detailed Recipe"` -- so a name lived
     in the recipe repository and again in every use of it. Two copies of a name
     drift, and the second one is the one nobody updates.

     So a use says which repository and which row, and a source says which kind
     and which reference. The reader already has the repositories; what it does
     not have, and cannot compute, is the join. The exception is where the
     source's name exists nowhere else -- an event box, a contest prize -- and
     those carry it because there is nothing to look up.
