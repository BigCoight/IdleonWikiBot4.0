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

76b. **Decision 76 is reopened, 2026-08-27, on two stated grounds.** It closed
    the numbered save slots as a dead end and was right on its evidence. What
    changed:

    - **The fallback is gone.** The maintainer: the developer has no
      documentation on the save indexes. Decision 67's "ask the developer" has no
      answer waiting, so inference is the only route rather than the lazy one.
    - **76's own proposed route was mis-measured.** It said naming these needs the
      game's *writes*. Measured: the deciphered rules corpus holds **22** indexed
      writes across 2 containers, because it holds formulas, which read. The
      bundle holds **8,138**, across **949 distinct slots**. Anyone starting from
      76's sentence would have looked at the 22, found nothing, and closed it
      again.

    What 76 got right still binds and is repeated in Task 24: a container's
    shipped namesake must never name its slots -- `save.Research[12]` is the
    player's research levels, not row 12 of the `Research` table, and that route
    produced confident wrong labels 13 times in 14.

    Task 24 carries it. It proposes and does not bind (decisions 22, 24), and
    reports the ceiling: slots written only with constants cannot be named this
    way, and slots read but never written cannot be touched by it at all.

76c. **`idleon-efficiency` is a second opinion on the save indexes, not a
    source.** The maintainer supplied it 2026-08-27 -- a working site that reads
    the cloud save, in `Downloads/idleon-efficiency-main`.

    Measured on a crude first pass: **170 named (save key, index) bindings across
    28 keys**, machine-extractable from `const x = data.get("KEY")` followed by
    `field = x[N]`, where the field's name is the index's meaning.

    **It reads 160 save keys, and they are not the engine's attribute names** --
    `OptLacc` is `OptionsListAccount`. That mapping is a deliverable this project
    lacks, and without it the same slot is counted twice under two names.

    **Their names are inference too**, from the same bundle and with no
    documentation either. Agreement with our own write-inference is strong
    evidence; disagreement is a finding to report rather than a tie to break in
    their favour; a name taken only from them is still a proposal. Where a name
    came from is recorded, never blended.

    **It does not touch the shipped sections.** Their `Holes` and `Spelunk` are
    player state -- `Holes[1]` is a level, `[3]` is opals. Our `HolesInfo` and
    `Spelunky` are shipped tables of bonus definitions. The similar names are the
    exact confusion decision 76 closed on, so the three deferred off-by-ones are
    not answered by that project.

    **Permission is explicit.** The maintainer, 2026-08-27: its author gave
    express permission to use the source, and was also a maintainer of WikiBot
    3.0. So the licence question is closed -- use it, and attribute each name to
    it in the override file, which the evidence trail requires anyway.

    **Permission does not change what is true.** It settles what we may copy, not
    whether a name is right; the corroboration rule above stands. What does move
    is the weight: a 3.0 maintainer has read this data professionally, so their
    naming is a well-informed inference rather than a stranger's guess. It is
    still not documentation.

    **Checked, and the agreement is genuinely independent.** The worry would be a
    shared lineage -- the same hand naming things in both 3.0 and that project,
    making "two sources agree" one source counted twice. Measured: 3.0 never
    named a save index. Its only use of `getGameAttribute` is a regular
    expression in `TypeCastRemover.py` for stripping type casts. Nothing we hold
    shares an origin with their atlas.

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

129. **A display name that is the id repeated back, or the game's own
     `DONTFILL`, is not a name.** The maintainer, 2026-08-26, choosing to reject
     both and let the next route answer. Decision 22, in the one place it had
     not reached.

     `AssetRepo`'s item route returned `"CardsA0"` for `CardsA0.png` -- the id,
     spelled back -- while `SpecificItemRepo` had held `Green Mushroom Card` all
     along. Measured on 1.20a: **10** image display names are the internal name
     repeated back and **278** are `DONTFILL`, the game's own marker for an
     unused item slot.

     Rejecting them is what lets the family route reach the cards. `DONTFILL`
     could have been kept -- it is the game genuinely saying "nothing here"
     rather than a name that failed to arrive -- but 278 pictures sharing one
     name is 278 disambiguating suffixes, and `Unnamed` is the honest word for a
     slot the game says is unused.

130. **The card families bind to `CardRepo`, and `CardRepo` owns what a card is
     called.** Task 18, 2026-08-26.

     The multi-hop the brief asked for was already built. `2CardsA0.png` resolved
     to `Green Mushroom` before this task: the family binding reaches
     `CardRepo["A0"]` and reads `display_name`, which `CardRepo.build` had
     already filled from `MonsterRepo`. Decision 109's resolver plus decision
     99's family route *is* an id reaching a name through another repository's
     field. What was missing was bindings for `CardsA`-`CardsZ` and `Ccards`,
     and decision 129's guard to stop the item route shadowing them.

     So no new mechanism was built. Thirteen bindings were added, and the naming
     rule moved.

     **`Card.display_name` is the card's name, not the monster's** -- `Green
     Mushroom Card`, which is what the field's own docstring always claimed it
     was for. The rule that builds it moved from `SpecificItemRepo._card_name`
     into `CardRepo`, so there is one implementation rather than a second one in
     the asset layer, and `SpecificItemRepo` reads the field it used to compute.
     Moving it is what exposed decision 132's three wrong names.

     The names come through `ShippedNames` rather than a declared
     `ItemDetailRepo` dependency. That was tried first and made `CardRepo`
     unbuildable without the item table, which broke three unrelated
     repositories' tests; the resolver already answers "no item table, no
     names", which is the true answer.

     The monster's spaced name is not stored any more and nothing wanted it:
     `Card.monster` keys `MonsterRepo` directly, and the field's only reader was
     the fallback this replaces.


131. **The `Cards*` families are 1x copies and are left out of the export.**
     The maintainer, 2026-08-26, mid-task: *"only keep the 2Cards, as the other
     cards are the 1x version, just bad naming on the developer."*

     Nothing in either filename says so, so this cannot be a rule over names --
     it is written down, in `overrides/scale_families.toml`, and it is the one
     override file whose evidence is a person rather than the bundle: both
     families exist, both are real files, and the game never says one is a copy
     of the other.

     They stay in the **catalogue** and are named, which is the same split the
     2,244 `_x1` files get and for the same reason (decision 126): the asset
     diff reads the catalogue to say what a patch redrew. 293 pictures leave
     the export, 15,196 -> **14,914**, and the index records which of the two
     spellings left each one out -- "1x copy" against `CardsA0.png` would
     otherwise read as a claim about its name.

     Exact prefixes, no wildcards. `Cards*` would take `CardsBorder` and
     `CardsBlank` with it, and pictures missing from an export look exactly
     like pictures the game does not ship.

132. **A card's name comes from the namespace the game's own `Type` field
     names.** The maintainer, 2026-08-26: *"check the enemies that are
     technically ore piles for cards too, that's an odd one the developer
     does."* Checking it found three published names wrong.

     `MonsterDefinitions` gives every registration a `Type`: **`Ore` 23, `Tree`
     19, `Fish` 19, `Bug` 15, `Monster` 334**. A card of one of the first four
     is named after what the node yields -- the copper vein registers as a
     monster called `Copper` and its card is the `Copper Ore` card. Every other
     card is named after the monster.

     What this replaces was "ask the item table first, then the monster table",
     which is decision 117's forbidden fallback wearing a reason. **58 of 273
     card subjects exist in both namespaces**; it got 52 right and six wrong,
     and a hand-written table of three crystal ids was patching the difference.
     That table went stale: `Crystal4`, `Crystal5` and `Crystal6` arrived later
     and were published as **`Magma Geode Card`, `Spirit Diamond Card` and
     `Gem to W7 Card`** -- gemstones that merely share an id with them.

     Verified by re-deriving all 273 names both ways: exactly **three** change,
     and all three are the crystals. The hand-written table is deleted; the
     comment that justified it (*"MonsterRepo has no entry for them"*) is no
     longer true, and `MonsterRepo` now holds all six.

     The lesson is decision 24's: a table of exceptions cannot cover a
     collision the game keeps adding to, and it fails silently when the game
     adds one. A field the game ships can.

133. **The sweep separates "nothing can name this" from "nobody has".** Task
     18. `tools/unnamed_images.py` writes `docs/unnamed-images.md`.

     Four verdicts, each a measured fact: `bound` 308 (a binding covers the
     family and the table has fewer rows than it has pictures), `keyed` 14 (the
     filename is an exact repository key and no route asks it), `resource` 238
     (the game's own table holds the entry and its name is blank), `family`
     6,964 (a family of 8+ that nobody has bound), `none` **3,409**.

     The first draft had one bucket for the last two and called it "the game
     ships no data about these", which was 10,373 and **overclaimed**. A family
     of 330 `FarmCrop` pictures is not unnameable; it is unnamed because the
     table it counts through is one of the 85 repositories still to port. The
     ceiling is 3,409 -- the pictures with no family to count through at all.

     `WORTH_BINDING` is `tools.asset_families.MIN_MEMBERS` rather than a number
     of its own, so this report cannot call a family bindable that the proposer
     never offers.


134. **Pillow, and only Pillow.** The maintainer, 2026-08-26, approving the
     project's first dependency taken by decision rather than by necessity.

     `IdleonSprite` uses Pillow, OpenCV and numpy. Measured before asking:
     `Image.getchannel("A").getbbox()` does everything the OpenCV contour pass
     did -- whether a cell has art in it, the bounding box to crop to, the width
     to trim -- so two of the three were shown unnecessary rather than assumed
     to be. numpy was offered for speed and refused: a dependency for seconds.

     `save_transparent_gif` is **vendored**, ~150 lines, from
     python-pillow/Pillow#4644. Pillow paints transparent pixels black when it
     saves an animated GIF (#4640), so without it every monster stands on a
     black rectangle. Vendoring is the smaller cost than a second dependency for
     one function, and the algorithm is a palette remap -- exactly the kind of
     code that is easy to "tidy" into a colour shift, so only the signatures
     were touched, to make `mypy --strict` cover it like everything else.

135. **`resources.mbs` says which sprite sheet is which monster, and that is a
     sixth naming route.** Task 18 phase 4, 2026-08-26.

     A sprite record carries its animations -- a name, a frame count, a literal
     1, then that many frame durations -- and **sprite 2's animation names are
     the monsters' own registration keys**. That is the link `IdleonSprite`
     hardcoded 135 times by hand, and all 135 come back out of the parse with no
     mismatches.

     **The correspondence is ordinal, not positional.** 11 of sprite 2's 249
     slots ship no picture, and the filenames close over the gaps, so the *k*th
     animation belongs to the *k*th sheet that **exists**. Worked out in
     `AssetRepo`, where the whole manifest is in hand, rather than in the
     extractor.

     The scan under-reads on purpose: it recovers 231 of sprite 2's animations
     and skips any whose shape it does not recognise, so the tail goes unnamed
     rather than being named by a shifted list. Short is recoverable; shifted is
     a wrong name on every file after the gap.

     **219 sheets named**, and the sweep's `resource` verdict falls 238 -> 19.
     `Asset.frames` records the count, because the sheets are cut from the
     archive and a capture's sections are long gone by then -- and it is the
     field a patch moves when it redraws an animation with more frames, which is
     what the asset diff exists to notice. That is the one key this adds, and it
     is why this release is `format: true`.

136. **The frame grid is inferred, and the same measurement both chooses it and
     checks it.** The maintainer, 2026-08-26: detect, let an override win,
     report the rest.

     The grid is the one thing about a sheet the game does not ship. Searched
     for exhaustively against twenty known grids -- as `fw`, `fh`, `2fw`, `2fh`,
     `cols`, `rows` -- and it is not in the record at any offset.
     `HeightOfMonster` looked like the answer and gives the right frame height
     for **140 of 223**, failing quietly on the rest, so it only ever breaks a
     tie.

     What makes detection work is the **frame count**, which the game does ship:
     the sheet must divide evenly, the grid must hold the frames with no empty
     trailing row, and **every cell after the last frame must be transparent**.
     A grid one column out puts half of frame 5 in cell 6, so its padding stops
     being empty and it is refused.

     Where several divisions survive, the one chosen is the one whose cut looks
     most like the cuts **known** to be right -- the envelope of those twenty:
     art running off at most 0.24 non-bottom cell edges per frame, no empty
     frames, a frame 0.83 to 1.75 times as wide as it is tall, and no frame more
     than 1.6x the median. **20 of 20** under that rule.

     **Selecting and checking share one envelope**, deliberately. Two sets of
     thresholds would drift, and the pair that disagreed would be the one nobody
     noticed. It also means a "clean" verdict is a real statement: 101 of 198
     cuts are inside the envelope on every measure, 97 are not, and 21 sheets
     have no possible grid at all and are **cut into nothing**.

     A verdict is not proof. Twenty samples is a narrow base and all of them are
     world-6 and rift monsters, so a genuinely long monster falls outside the
     shape band while being cut perfectly -- 25 of the 97 are flagged on shape
     alone. `docs/sprite-grids.md` ranks by how far outside, and
     `overrides/sprite_grids.toml` always wins.

     **A suspect cut is not written**, added after the maintainer looked at the
     first run: *"there are still broken sprite sheets"*, with two of them. It
     is the pillar applied to pictures -- a monster sliced down the middle is a
     plausible-looking file in place of a real one, and it is indistinguishable
     from a good one until somebody opens it. 549 GIFs become **284**, and the
     97 that are not written are counted, listed and one override line each away
     from being written. `--include-suspect` writes them for looking at.

     Three other things were tried against the twenty and dropped, which is
     worth recording so they are not tried again: **column-major** frame order
     (explains 1 sheet of 231), **connectedness** -- one blob per frame, which
     is what the OpenCV tool tested -- (`rift1` is 0% single-blob and correct,
     so it is not a signal at all), and **`HeightOfMonster` as the frame
     height** (140 of 223).

     Column-major frame order was measured as an alternative and explains
     exactly **one** sheet of 231 while row-major explains all twenty known
     ones, so it was dropped rather than carried as a second interpretation of
     every sheet.

137. **Every route that reads a name out of another table is guarded, not just
     the item route.** Task 18 phase 4, found by building it.

     Decision 129 guarded the item route. Phase 4 then produced four sprite
     sheets all called `Error` and silently overwrote three of them, because
     `MonsterRepo` calls seven of its registrations `Error`, `Filler` or worse,
     and a family binding can land on a row reading `UNDER CONSTRUCTION`. The
     guard now sits on the monster, sprite and family routes as well.

     Eight names left the catalogue: 4 `Error`, 3 `UNDER CONSTRUCTION`, 1
     `Filler`. `tests/test_asset_repo.py` changed with it -- `NjJupg49` used to
     assert that a bound family member has a name, and it lands on an unfinished
     upgrade; it now asserts against `NjJupg46`, and pins that 47-49 are
     honestly unnamed for a different reason than 50, which runs off the end of
     the table.

     Two silent overwrites were found the same way and both now raise: two
     sheets wanting one GIF filename, and the per-monster report maps dropping a
     monster's second sheet. The GIF names disambiguate the way decision 99's
     filenames do -- `Ghost (sprite-2-63) Walking.gif`.


138. **Where a monster's sheet and its animations go is one rule in one place,
     and the order is the whole design.** The maintainer, 2026-08-26, across
     four corrections.

     `sprites/grouping.py` answers for both the image export, which files the
     sheet, and the sprite export, which files the GIFs cut out of it. Written
     twice they would drift, and a sheet in `_other/` whose animations are in
     `Companion/` is the reading nobody wants.

     **A monster is usually several things at once.** 94 of 219 sheets are both
     a world monster and a companion -- Green Mushroom is a Blunder Hills
     monster you can also own -- and all five Rift monsters are companions too.
     Each sheet is written **once**, so:

     | | | on 1.20a |
     | --- | --- | ---: |
     | 1 | a group in `overrides/sprite_groups.toml` -- `Rift`, `Miniboss` | 9 |
     | 2 | the world `MapDataRepo` gives | 112 |
     | 3 | `Companion`, where `CompanionRepo` has the monster | 68 |
     | 4 | `_other` | 30 |

     The world beats the companion table on the maintainer's call: a Blunder
     Hills monster belongs under Blunder Hills. The two named groups beat both,
     because there the derived answer is true and unhelpful -- every Rift
     monster is in the companion table, and the Rift is still where you look.

     **`CompanionRepo` is the roster, and the wiki proves it.** It was rejected
     first, on the reasoning that it lists rift monsters and so cannot be
     companions-only. The maintainer pointed at `idleon.wiki/wiki/Pets`, which
     settles it: Rift Slug, Crystal Custard and Green Mushroom *are*
     companions. Checked name by name -- **all 65 companions the wiki lists are
     in the table, none missing**. The 104 it holds beyond the wiki are ones
     that page, last updated four months ago, has not caught up on. So the
     folder is derived and there is no hand-written companion list to go stale.

     Two labels were got wrong before being got right, and both were the same
     mistake: guessing at game knowledge. A `Miniboss` folder over
     `mini3a`-`mini6a` was built, withdrawn when the maintainer said titans and
     minibosses are different things, and restored when they confirmed the four
     are minibosses. Recorded so the next worker asks first.

     Measured while looking, and worth keeping: **no titan and no world boss has
     a sprite sheet.** `TitanRepo`'s 35 names appear nowhere in
     `MonsterDefinitions`, and none of `BossDetailRepo`'s 18 keys has a sheet in
     sprite 2. Neither folder would hold anything. The six `T1`/`T2` champions
     are in the companion table and land there.

     One bug worth the line it takes: the sprite branch reassigned `key`, the
     loop variable holding the asset's **path**, to the monster's registration
     key -- so 219 categories were filed under `mushG` rather than under a
     picture and every sheet quietly lost its folder while the export still
     reported success. Pinned by a test that asserts the category dictionary is
     keyed by path.

139. **A scan that names by position must stop where it loses count, not carry
     on.** Measured 2026-08-26, after the maintainer said "Armadillo is 6x6, and
     has 34 frames, so theres something wrong with your algorithm that thinks
     its 25 frames."

     They were right about the sheet and it was not the algorithm.
     `sprite-2-239.png` is not Armadillo. It is the **Gold Champion Troll**, and
     `sprite-2-238` beside it -- filed as Magician Grub -- is the Silver one:
     the same creature in two metals, both 372x360, both 6x6, both 34 frames,
     and `T2a`/`T2b`/`T2c` all declare exactly 34.

     Decision 135's sixth naming route matches the *k*th animation in the
     resource record to the *k*th sheet that ships. `_animations()` scanned for
     a signature and skipped any record it could not read, and the docstring
     said that made the list "short rather than wrong". It did not. **A skipped
     record in the middle is not one name missing; it is every name after it
     moved along by one.** Some records carry two names in a row::

         00 00 00 04 "w7b2"  00 00 00 05 "w7b12"  00 00 00 1d  00 00 00 01 ...

     The scan walked past `w7b2` (Boomy Mine) and `MotherlodeFISH` (Trench
     Fish), and sprite 2's list came out seven short of its 238 sheets. **58 of
     1.20a's 219 named sheets carried another monster's name**, from
     `sprite-2-180` to the end, and their GIFs shipped in 4.6.0 through 4.6.2.

     Nothing failed and no count could see it. What saw it was the picture: for
     sheets whose grid can be read off the pixel bands independently of the
     record, the declared frame count matched what is drawn **90 times in 95**
     before sheet 180 and **11 times in 31** after it. All 21 sheets the export
     could find no grid for at all were index 183 or higher.

     So the scan now **stops at the first record whose shape it cannot hold**,
     and everything after keeps its internal name. Deliberately narrow: binary
     that reads as a name is common, binary that reads as a name *followed by
     another name* did not occur once on 1.20a, and the five sprites this stops
     on all stop on a real name. It costs 130 of 663 animations across the
     catalogue and 58 of sprite 2's, taking 1.20a from 219 named sheets to 161.

     The pictures then agree, which is the check that matters: **every named
     sheet now admits a grid** -- unresolved went 21 to 0 -- where before the
     failures were all in the region the names had slipped.

     Two things were ruled out and are recorded so they are not retried. A
     best-fit re-alignment against the pictures scores 122 of 133 against the
     old 53, and it is a *fit*: binding a name to it is decision 22 with a
     plausible answer in front of it. And refusing only the sheets whose count
     admits no grid catches 21 of the 58, because a wrong count often still
     fits -- `fm_rat`'s 31 frames sit happily in the Bronze Champion Troll's
     6x6.

     What is still owed: reading those records properly. The layout is legible
     -- a per-animation trailer in two shapes, an eight-byte one and an
     eighty-five-byte one carrying what looks like collision data, and a
     pre-name block -- and sprite 2 holds 233 names for 238 files, so five
     sheets need explaining beyond the two the parse drops.

140. **The sheet a monster is drawn on can be written down, and an entry always
     wins.** The maintainer, 2026-08-26, holding out a hand-written
     `monster_map` from `IdleonSprite`: "we have to somehow incorporate it and
     add to it with the missing names."

     Decision 139 stopped the naming where the reader loses count, which was
     right and left 58 monsters without a sheet. `overrides/sprite_sheets.toml`
     is where they come back: `monster` is the registration key, `sheet` is the
     file stem, `note` is the evidence. Same precedence as `sprite_grids.toml`
     beside it -- **an entry always wins**, because the bindings worth writing
     are the ones the derived answer gets wrong, and a file that could only fill
     gaps could never have corrected the 58.

     Refused when the file is read: two entries for one monster, and two
     monsters claiming one sheet. The second is the shape of the bug itself, so
     it is caught at the file rather than found later in a wrong animation.

     **The frame count is looked up by name, not by position.** That is the part
     that was never in doubt -- what the scan lost was which file an entry
     belongs to, not what the entry says -- so `_animations` now keeps reading
     past the stop and `Resource.aligned` records how far the *positions* can be
     trusted. Sprite 2 has no two animations sharing a name, so the lookup is
     unambiguous. Without this the 60 would have names and folders and no GIFs.

     **How the 60 were worked out.** The order is not negotiable: animations and
     files both run one way, so the assignment is a monotone alignment and the
     evidence scores it. 35 of the 60 the picture confirms outright -- the
     declared frame count equals the number of cells actually drawn in, on a
     grid measured off the pixel bands without consulting the record. The other
     25 sit between confirmed neighbours with nowhere else to go. **None is
     contradicted by its picture**, and moving any single one elsewhere and
     re-optimising the rest costs at least four points of that evidence. Two
     were checked by eye against the row that started it: `sprite-2-246` is an
     armadillo and `sprite-2-245` is a grub in a wizard's hat.

     **All 238 of sprite 2's files are now accounted for**: 233 animation names
     and 5 copies. `sprite-2-188` and `sprite-2-221` are two more of the
     Balloonfish sheet `w7a5` takes, `sprite-2-208` copies Mantaray's,
     `sprite-2-228` copies Glimbo's, and `sprite-2-240` is the same 95-byte
     blank as `sprite-2-176` -- found by thumbnail difference, all under 1% of
     full scale. They stay unnamed, the same call decision 131 made for the 1x
     card copies.

     **What pins it.** `tests/data/monster_sheets.toml` holds all 135 hand-worked
     pairings and `tests/test_monster_sheets.py` holds the route to them -- 135
     of 135. Be clear what that does not cover: its highest sheet is
     `sprite-2-172` and the slide began at 180, so **it would not have caught
     decision 139**. The check that would have is in the same file and is the
     one that did: every named sheet's frame count must divide its own picture
     into a grid. Arithmetic only, 219 sheets in half a second, and 21 failures
     the day the names were wrong.

     On 1.20a: 161 sheets named to 221, GIFs 278 to **407**, and still nothing
     unresolved.

141. **A grid somebody wrote down is a vouching, not just a number -- and the
     way to write it down is to look at the sheet and type it.** The
     maintainer, 2026-08-26: "Make it as easy as possible for me to manually
     check every sheet", then "can you write a script that will present me the
     sprite sheets and I can enter the rowxcol instead".

     Three things were wrong with the worklist before it was one.

     **An override did not release the GIFs.** `sprite_grids.toml` set the grid
     and the audit then measured that grid against the twenty-sample envelope
     and withheld it anyway -- measured, not argued: `ratB` written down as 5x5
     stayed withheld. So the file could not rescue the very cuts it exists for.
     An `overridden` grid is no longer re-judged. It is still audited and still
     listed, so a stale entry is visible, but the entry is the vouching.

     **A monster can have two sheets and the file could not say which.** `ghost`
     ships two on 1.20a -- decision 99 already handles it for the filenames --
     and keying on the monster alone made the second entry read as a duplicate.
     Entries are keyed `(monster, sheet)` now, the stem optional and only needed
     where a monster has more than one.

     **A grid of `0 x 0` means nobody has looked yet.** Every sheet the audit is
     unsure about is written out as a stub, skipped when the file is read, so
     the file loads and the export runs exactly as if it were absent. That turns
     an empty file into a worklist with a count on it, and `unfilled_grids`
     puts that count in the report.

     `tools/grid_check.py` is how they get filled. It shows the sheet with the
     grid drawn over it and the cells past the last frame in a second colour --
     those are the ones that have to be empty, so the check is looking rather
     than counting -- redraws as the answer is typed, refuses a grid that does
     not divide the picture or cannot hold the frames, and writes the entry.
     The file is edited **as text**, so the comments above each entry survive:
     they carry what the detector chose and why it was unsure, which is the
     context for anybody re-reading the decision later.

     Nothing here infers a grid. The number written down is one a person read
     off a picture of the thing it describes, which is exactly what this file
     asks for and cannot check.

     Two measurements that shape the work, both in the report: of the 76 cuts
     outside the envelope, **44 have only one grid that divides the sheet at
     all**, so for those the question is only whether that grid is right; and
     **32 are flagged on frame shape alone**, the weakest of the four signals,
     because the twenty samples are all world-6 and rift monsters and a long
     monster falls outside the band while being cut perfectly. `ratB` is left
     filled in as the worked example: five across, five down, all 25 cells
     drawn, and the only complaint was that a rat is 2.81 times as wide as it
     is tall.

142. **The strip's two markers are not the same kind of number, and a GIF's
     fade has to take pixels away.** The maintainer, 2026-08-26, holding out
     the tool this replaces: "it seems the moving frame has one extra frame it
     shouldnt... We are also missing the fade out frame."

     Both were true, and both had been wrong since the animations first landed.

     **`movingFrame` is the last frame of the idle; `deathFrame` is the first
     frame of the death.** `split()` read both as starts, so the walk began one
     frame early and took a frame belonging to the idle -- on every one of the
     219 sheets. The asymmetry is the game's own and it is what the earlier tool
     did: `cropped_images[moving_frame + 1:death_frame]`.

     The cost was worse than one frame. **`movingFrame` is 0 for 89 monsters**,
     which under the old reading left the idle with no frames at all, and the
     code papered over that by labelling the walk as the idle -- so those
     monsters had no walking animation and an idle that was the walk. Fixed,
     1.20a writes 629 animations rather than 610.

     **A GIF has one bit of transparency.** `save_transparent_gif` keeps a pixel
     unless its alpha is exactly zero, and `_fade` ramped the alpha linearly, so
     five of the six fade frames were pixel-identical to the frame before them
     and the sixth was a hard cut. Measured on `Rat Death.gif`: 693 opaque
     pixels in every frame of the "fade". The decision note that said this
     matched the six masks the earlier tool composited was wrong -- compositing
     masks *removes pixels*, which is the only fade one bit can hold.

     It dissolves now, by **ordered dither**: a threshold repeating every four
     pixels, so what goes is spread evenly over the sprite rather than eaten
     from a corner, and is the same every run. No mask files and nothing random.
     Rat's death now reads 693, 564, 470, 349, 218, 125, 0.

     Worth keeping, because it is the shape of both mistakes: neither could be
     seen in a count. The export reported six fade frames and wrote six fade
     frames; they just all looked the same. The walk had the right number of
     frames; it was the wrong ones. Only somebody who knew what the animation
     should look like could tell, which is why the tool this replaces was worth
     reading rather than only its output.

143. **The unnamed columns are asked per column of a section, not per field of
     ours.** Task 19, 2026-08-26. A field name is this project's word and
     `check_vocabulary` refuses a document that uses one (decision 67); a
     section name and a column number are the game's own, so the question
     becomes *"in `CardStuff`, what are columns 2 and 4?"* -- answerable with no
     translation step.

     It also stops the same question being asked three times. Measured on 1.20a:
     **80 placeholder fields across 23 repositories, on 74 distinct columns of
     21 sections.** `Owlz` is read by `Feather` and by `OwlUpgrade` (twice, for
     Orion and for Poppy) and their placeholders sit on the *same three
     columns*. The repository and field behind each column are kept, in
     `docs/questions-internal.md`, which exists for exactly that.

144. **A placeholder field must declare which column it reads, and the sweep
     raises rather than skipping one that does not.** Task 19. Eight of the 80
     were built by keyword in the repository instead of through `from_row`, so
     the position lived in the repository and not on the model. Skipping them
     would be a question the developer never gets asked with nothing to say it
     went missing.

     `Prayer` and `OwlUpgrade` now declare their columns and their repositories
     build through `from_row(row, **extra)`, which also removes the second
     statement of each layout -- `PrayerRepo` had a row of index constants
     saying the same thing as the field list. The export is byte-identical
     either way, verified by exporting 1.20a with both.

     **`BigFishBonusRepo` needed something else**, and it is why
     `Repository.row_path` exists: its rows are the comma-separated pieces of
     `Spelunky[18]`, so *"`Spelunky` column 2"* names a column that section has
     not got. With the path declared the question reads *"`Spelunky[18]`,
     comma-separated, value 2"*. A plausible-looking wrong address is worse than
     an admitted one, which is this project's first principle applied to a
     document that leaves the building.

     Six more placeholders sit on models no repository declares as its own --
     `StampData` unpacks a comma-packed description line and
     `PostOfficeUpgrade` is one slot of a group repeating three times along its
     row. Neither is a column of a section, so both are counted in the internal
     notes rather than given an address that would have to be invented.

161. **`MovingFrame` is a count of idle frames, the same kind of number as
     `DeathFrame`, and the game's own code says so.** Task 22, 2026-08-27,
     reversing the first half of decision 142.

     Decision 142 read `movingFrame` as the *last* frame of the idle and called
     the asymmetry the game's own. It is not. The idle is
     `frames[:movingFrame]` and the walk starts *at* `movingFrame`, so the two
     markers are the same kind of number and no frame belongs to nothing.

     **Sourced in the bundle rather than fitted to a frame count**, because this
     boundary has now been moved twice and two counts agreeing is not proof.
     `ActorEvents_1`::

         0 == getXVelocity()
           ? (getCurrentFrame() > _MovingFrame - 1 && 0 != _MovingFrame
                ? setCurrentFrame(0) : ...)
           : (getCurrentFrame() < _MovingFrame
                || getCurrentFrame() > _DeathFrame - 2) && setCurrentFrame(_MovingFrame)

     Standing still it wraps to 0 once the frame reaches `_MovingFrame`; moving,
     it jumps to `_MovingFrame` whenever the frame is below it. The
     `0 != _MovingFrame` guard says outright that a monster whose marker is 0
     has no idle loop.

     Corroborated twice more. The resource table's per-frame durations: `ratB`
     holds 85ms across frames 9 to 17 where its markers are 9 and 18, and over
     the corpus a duration run starts at `movingFrame` **6 times and at
     `movingFrame + 1` never** -- the same score in the same direction as the
     `deathFrame` nobody disputes. And by eye: the last frame of Rat's old idle
     is visibly the crouched running pose.

     **What the reference tool got right and wrong.** `IdleonSprite` slices
     `[:movingFrame]` and `[movingFrame + 1:deathFrame]`, so the frame at
     `movingFrame` goes nowhere. Its idle is right and its walk is one frame
     short, and it cannot be both -- which is why matching its counts would
     have installed the next off-by-one. Measured after the fix: of 239
     comparable animations the idle now agrees **109 of 109**, and the walk is
     one longer on 113 -- exactly the frame the reference drops.

     **Two comparisons do not resolve and should not.** `Bunny`: the reference
     reads `Pet6`'s markers for `sprite-2-124` where our sprite-name route
     reads `CritterCard7`'s -- two monster rows, one sheet. `Cool Bird`:
     identical markers and totals on both sides, but the reference splits
     7/9/17 where its own rule gives 8/8/17.

162. **A monster that never stands still gets no `Idle` file.** Task 22,
     2026-08-27, the maintainer choosing this over writing the walk under the
     idle's name.

     43 of the 219 sheets have `movingFrame == 0`, so `frames[:0]` is empty.
     The reference tool writes their walk out as `<name> Idle.gif` and the
     module docstring still described doing the same; decision 142 had already
     called that papering over, and it stands. The walk is a walk.

     The cost is stated rather than hidden: 40 `Idle` files stop being written,
     33 `Walking` files appear in their place, 617 animations become **610**,
     and the game does loop that same stretch while the monster is standing
     still. A file under a name that is not what it holds is worse than a file
     that is not there.

## Task 24's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 24, 2026-08-27, reopening decision 76 on 76b's grounds.

**The save-key table is extracted, not inferred.** The maintainer's answer, and
the finding behind the question: the game ships the mapping itself. Its
serialiser calls `addSaveEntryList("OptLacc", getGameAttribute("OptionsListAccount"))`,
and **199 such calls yield 175 entries across 174 keys** -- 118 literal, 57
per-character prefixes. So `OptLacc` *is* `OptionsListAccount` because the game
says so, not because another project's parser implies it.

It is written as a section, `_savekeys.json`, beside `_assets`, `_resources` and
`_scenes`. The reason is versioning: a key added or renamed in a patch has to
show up in the patch report like everything else, and that only works if each
capture keeps its own copy. Deriving it on demand would read whatever Steam last
overwrote.

This displaces the brief's route. It expected the mapping to be worked out from
`idleon-efficiency`, which reads 156 `data.get` keys -- but **only 69 of those
are real save keys**; the other 87 are that project's own domain-model names.
Working the mapping out from their side would have inherited that confusion.

**The atlas was harvested by hand, and no TypeScript parser was added.** The
maintainer's answer. Measured first: **759 of `idleon-efficiency`'s 774 `.ts` and
`.tsx` files fail to parse under our JavaScript grammar**, so the existing parser
cannot read it, and a regular expression over their source is the failure the
coding style bans wearing a different language. The remaining routes were a new
dependency or a person; the maintainer chose the person.

**135 entries transcribed**, across `OptionsListAccount` (109), `Holes` (16),
`Divinity` (5), `Spelunk` (3) and `Rift` (2). Every one cites the file and line
it came from. Reading them by hand is also what caught what a harvester would
have swallowed: `OptLacc[230]` is read as a podium count *and* as a boolean
unlock in the same file, so it was left out rather than bound to either.

**A slot's name lives in `overrides/save_indexes.toml` with a verdict, and only
`confirmed` binds.** This is a deliberate reading of the brief's "nothing reaches
`overrides/` unconfirmed": nothing *binds* unconfirmed. The alternatives were
worse -- a generated document cannot hold hand-transcribed data without being
overwritten, and a second file would split one subject in two. A `proposed` entry
is read by the report and refused by the annotator, and confirming one is a
one-word edit. `tests/test_save_slots.py` asserts the confirmed set is empty, so
a later bulk promotion has to change a test on purpose.

**The logic prints confirmed save-slot names, and this task built that half.**
The maintainer's answer, against the brief's proposal-only shape. `Annotator
.annotate_save_indexes` is the mirror of `annotate_indexes`, which deliberately
skips `save.` reads: that one refuses because a shipped table of the same name
would mislabel a slot (decision 76), this one has names that came from the
writes and no table involved.

**No formula changed in this commit**, because nothing is confirmed yet. The
logic-diff baseline moves on the first confirmation, not on this merge, which is
the property that let both answers hold at once.

**The whole round is reported, not twenty of it.** The maintainer's answer,
against decision 75's cap. **595 proposals** grouped by evidence kind rather than
listed flat, so the 167 with the strongest evidence are not buried under the 118
that only know which function wrote them.

**Counter-shape outranks a value-write.** Not asked; measured while checking the
brief's two named slots. `OptionsList[1]` is incremented in `_event_Attacks` and
*also* assigned `OptionsListAccount[0] - 1`, and ranking value-writes first named
it "OptionsListAccount" -- the place a starting number came from. A slot the game
steps up from its own contents is a running count and stays one.

**A slot written only with a literal is counted, never proposed.** 368 of the 949,
282 of them only ever 0 or 1. Their enclosing functions and neighbours would earn
them a row apiece and the row would say nothing. Reporting the count is what makes
"unnameable this way" a measurement instead of a shrug.

**Scratch state is never offered as a name.** `x[211] = DNSM.something` says the
value was computed and cached before being stored (decision 65). That is worth
knowing and is not a name; five of the transcribed slots would otherwise have
been proposed as "DNSM".

**Where the two routes disagree, the report raises it and decides nothing.** 15 of
the 135 transcriptions share no four-letter word with what the game writes there.
The test is deliberately weak and most of what it raises is compatible -- the
container a value came from is often the *system* a slot belongs to rather than
the slot's own meaning, so "Highest snail level" sits in that list beside
`GamingSprout` agreeing with it.

## Task 25's decisions, awaiting numbers

Task 25 Part A, 2026-08-27.

**A proposed save-slot name is opt-in, per-index, and marked in the rendering
itself.** `logic --with-proposals` shows a save-slot name nobody has confirmed,
written `save.OptionsListAccount[71 ?Dungeon XP]` rather than the confirmed
shape's `[71 = Dungeon XP]`. Off by default -- verified byte-identical against
the installed 1.20a build, 60 pages plus `_rules.json` and `_residue.json`,
before and after this change. The `?` is plain text so it survives a
copy-paste; colour alone would not have.

**The flag can be combined with `--markdown`, on the maintainer's word.**
First built refusing the combination outright -- `_write_markdown` was not
offered `with_proposals` at all, and the run failed up front. The maintainer
asked for the export directly the same day, and on being shown the risk this
had been written to avoid, chose to allow the combination everywhere,
including the pipeline's own default `generated/exported/<version>/logic/`,
rather than restrict it to an explicit non-default directory.

So `_write_markdown` now prints a loud `WARNING` naming the destination
whenever `with_proposals` is set, because the risk is real and unremoved:
`_rules.json` is exactly what `archive capture` reads verbatim into a capture
that can never be regenerated, so a version captured before being regenerated
*without* the flag bakes a marked proposal into one for good. The mark itself
still holds -- a reader who does see it in an archived capture sees `?`, not a
confirmed fact -- but nothing stops it landing there any more, on purpose.
The pipeline callers (`store/update.py`, `store/rederive.py`) still never pass
the flag, so an ordinary patch-day capture is unaffected; only a person
running `logic --markdown --with-proposals` by hand touches this.

**A run with the flag on reports both counts.** `save-slot names shown: N
confirmed, M proposed` prints after the underlying command runs, so a reader
can calibrate how much of what they saw was somebody's word against how much
is still a guess. Counted on `Annotator`, which is constructed fresh per
`Decipherer` and per CLI invocation, so the counts belong to one run.

## Task 27's decisions, awaiting numbers

Task 27, 2026-08-27, extending Task 24's atlas.

**A save slot is keyed by a path of any depth, and `index = N` still means
`path = [N]`.** `overrides/save_indexes.toml` could only say `index = 11`, so
`save.Breeding[2][4]` -- the read the maintainer asked about -- was not
expressible at all, and the annotator put `Holes[11]`'s row name on the wrong
bracket: `save.Holes[11 ?Bell extra calculations][37]` over a jar count.

Depth is a list rather than a pair because the corpus needs it: of **1,051
two-dimensional reads across 486 distinct paths and 45 containers**, 1,009 are
two deep, 35 are three and 7 are four. Keeping `index = N` as a synonym leaves
all 135 existing entries untouched and keeps the common flat case short to
hand-write. A shorter path still names its own bracket, so a row name and a slot
name coexist: `save.Holes[1 ?Villager levels][3]`.

**`find_slot_writes` and `find_slot_reads` walk the chain, and that is where the
depth earns its keep.** They required the subscript's object to be
`getGameAttribute("X")` directly, so every deep write was invisible. Walking down
a chain of numeric subscripts to the base finds **8,867 writes across 1,420
distinct slots**, from 8,077 across 949 -- **471 of the new ones are deep**, and
2,687 deep reads across 711 distinct slots. `Holes[11]` alone has 40+ deep slots
written, which is the row with no honest name at depth 1 turning out to be
nameable one level down.

**`docs/save-slots.md` is regenerated and says what moved.** Task 24's
949-written / 648-read-never-written ceiling was a depth-1 measurement, and a
reader comparing the two would otherwise find two ceilings and nothing
explaining the gap.

**`Holes[11]` is removed from the atlas and `Holes[9]` is narrowed.** The brief
asked whether any of the 16 transcribed `Holes` entries name a *row* as though
it were a slot. Fourteen do not -- `Holes[1]` really is villager levels, one per
villager. Two do:

- **`Holes[11]` is a grab-bag.** `idleon-efficiency` reads it as `ownedJars`
  [37], `gloomieKills` [28], `golemKills` [63], `bestScore` [8], `highestRound`
  [73/74/75], `maxTime` [index + 65], and a cavren layer and resource at
  `[index * 2 (+ 1)]`. `schematic.extraCalculations = holeData[11]` is one
  consumer taking the whole row, not the row's meaning. No name belongs on it at
  that depth, so the entry goes and the finding is written into the file's
  header as the worked example.
- **`Holes[9]` is half right.** `schematic.wellSediment = holeData[9]` and
  `noteData = holeData[9].slice(10, 20)` -- two blocks in one row. Narrowed to
  the slots it is true of.

**Two of the brief's stated reasons were wrong, and the conclusions survive
anyway.** `GemItemsPurchased` is written at **39 indices, not 0-7** -- but not at
125, so that read is still read-and-never-written. `Breeding` does have deep
writes, at `(0,0) (0,1) (1,0) (1,1) (1,2) (1,3) (3,8)` -- but not at `(2,4)`, so
`save.Breeding[2][4]` becomes *expressible* without becoming *known*. That is
Task 24's ceiling, not a gap this key change closes.

## Task 29's decisions, awaiting numbers

Task 29, 2026-08-28.

**The write inference has no name to write down, and the atlas records its
agreement instead.** The brief asked for Task 24's 595 write-derived proposals
to be written into `overrides/save_indexes.toml` so `--with-proposals` could
show them. Measured first, on 1.20a, where the count is now **813** rather than
595 (Task 27 made a slot a path):

| of the 813 proposals | |
| --- | ---: |
| no name at all -- a counter, a function, a neighbour | **508** |
| named | 305 |

And of the 305, the shape of the name decides everything:

| | |
| --- | ---: |
| an English phrase -- **every one of them from the transcription** | 117 |
| a bare identifier | 87 |
| **a save container's name** | 67 |
| a shipped section's name | 8 |

`Proposal.name` prefers the transcription wherever there is one, so the **write
inference never produces an English phrase on its own**. Its 162 `write only`
names are exactly the 87 + 67 + 8, and each names *the container the value was
read from*, not the slot: `UserInfo[0]` comes out "OptionsList" on a slot that
holds the player's username, `DummyList[2]` comes out "PlayerDATABASE",
`NodeX[9]` comes out "SceneEvents_n". Task 24 already knew this -- it recorded
that "the container a value came from is often the *system* a slot belongs to
rather than the slot's own meaning" -- and kept them in a report a person reads.
Printing them inside a formula is a different act, and it is decision 22's
failure with a plausible answer in front of it.

So nothing new is named. What *was* being thrown away is the agreement: of the
143 transcribed slots, **106 are reached independently by a write**, 26 are
never written at all, and **11 share no word with what the write says**. That
was recomputed on every report run and recorded nowhere, so no reader of the
file and nothing downstream could see it.

Each entry now carries `corroborated_by`, `write_evidence` and `unmatched`
beside the name. **`source` stays unblended** -- it says where the *name* came
from, and a name transcribed from another project is a different kind of claim
from one read off the game's own code. The 11 are kept as a finding with both
readings side by side; neither is preferred, and `unmatched` is documented as
the weak test it is, because Task 24 measured that most of what it raises is
compatible rather than contradictory.

**The file's own header no longer claims a proposal cannot reach the logic.**
It said a `proposed` entry *"never reaches the deciphered logic"*; Task 25 made
that untrue and the file went on asserting it for a fortnight. It now states
what is the case: behind `--with-proposals` only, marked `?` only, and never in
a capture, because `archive capture` reads the default output.

**`logic --with-proposals` prints the atlas's reach, not only its own count.**
A count of marks says how much was shown and not how much there is to show.

**An `app.asar` handed over as the bundle is opened, not hashed.**
`extract <path>/app.asar` is the natural thing to type when a build is a depot
download rather than an install, and `load_bundle` took the explicit-path branch
and hashed the container. The `sha256` is the archive's identity (decision 27),
so that files a real build under a name nothing else will ever agree with.

It did. Two builds recovered from Steam on 2026-08-28 were extracted that way and
reported as unrecorded; one of them hashes to `25daf0ee63c5`, which is `1.20` and
had been in the version table all along. Both hashes are 64 hex characters and
neither looks wrong on its own — the only thing that gave it away was `source`,
which read `app.asar` where a correct extraction reads
`app.asar!/distBuild/static/game/N.js`.

Recognised by header shape rather than by suffix, so a bundle somebody renamed is
still read as a bundle and a truncated file is read as given rather than guessed
at.

**`false` in the version table reads back as nothing, not as `"False"`.** A row
writes `steam_build = false` when nobody knows the id, so that the field shows in
a row a person can fill in. `str(False)` is a five-character truthy string that
reads as a real build id right up to the moment something tries to use it. Both
optional fields go through one reader now.

## Task 26's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 26, 2026-08-28.

**The frame at `DeathFrame - 1` is the walk loop's repeated closing frame, and
it belongs to nothing.** The maintainer, 2026-08-28, choosing this over the
brief's own instruction to append it to the death.

The brief derived `dying = death_frame - 1` from our GIF frame counts agreeing
with `IdleonSprite`'s. That agreement is not evidence: the reference's
`fade_out_frame` composites six masks **and appends a blank**, so its death GIF
carries **seven** appended frames where ours carried six. Measured over the 114
comparable deaths, `reference GIF - (total - DeathFrame)` is 7 on 111 of them.
The "-1 on 111" the brief measured was our fade being one frame shorter, and the
death slices already agreed.

Sourced in the bundle instead, and it says something neither earlier reading
did. Ten sites, one constant:

    walking: getCurrentFrame() < _MovingFrame || getCurrentFrame() > _DeathFrame - 2
                 -> setCurrentFrame(_MovingFrame)
    dying:   setCurrentFrame(0 | this._DeathFrame)
    and:     runLater(round(getNumFrames() - this._DeathFrame + 1) / 10 * 1e3, ...)

So a walking monster shows `_MovingFrame .. _DeathFrame - 2` and a dying one
starts **at** `_DeathFrame`. Frame `_DeathFrame - 1` is displayed in neither.

It is not a frame lost, either. **On 170 of 219 sheets it is pixel-identical to
frame `MovingFrame`** -- median distance 0.00, and under half a walk's own
frame-to-frame step on 159 of the 195 sheets where that can be measured. It is
the strip's way of closing the loop, and including it played the same pose twice
running at the seam. That is the stutter the maintainer saw.

**Both earlier readings were half right and this is the third.** Decision 142
called the two markers different kinds of number and moved the *idle* boundary.
Decision 161 measured that asymmetry away and moved it back, and did not read
the `- 2` in the clause beside it. The asymmetry is real; it is at the other end.

**The fade appends an empty frame, so a death is six dissolve steps and then
nothing.** The comment in `sprites/animate.py` claimed the six matched the six
masks the tool this replaces composites; it did not, because our sixth step
*was* the empty frame. Rat's death now reads 693, 564, 470, 349, 218, 125, 0
across seven appended frames rather than six, which is what the comment always
said it did.

## Task 35's decisions, awaiting numbers

Recorded under a heading rather than claimed as numbers, per the hazard note in
`MASTER_STATE.md`. Task 35, 2026-08-29, absorbing Task 36 (decision 94).

**The saves and the game's recorded answers are committed, in `outside_data/`.**
The maintainer's answer, given the consequence in full: git keeps the account's
eleven character names, and other players' names inside a leaderboard record,
for good. The dispatch said not to commit them and was overruled on the
maintainer's own data. What it buys is a fixed path every tool and the suite can
read with no argument, and a clone that behaves the same as this one.

The reports are unaffected by that choice, because of the separate one below.

**A save value refutes on its own. It supports only beside something the code
already said.** The brief's recommendation, confirmed. Measured on both halves:
the saves refute **148** slots -- 138 the write-inference calls flags that hold
something else, and 10 it calls counters that hold text -- and they name
**none**. A value cannot name anything; only the code that put it there can.

The refutations are printed **first**, before the ceiling and before the
proposals, because they are the half that cannot turn into a confident wrong
name (decision 22).

**A refutation is judged on the newest save alone.** Not asked; found while
counting. The oldest save was served `GameVERSION` 111 against the newest's 136,
so a slot that held something else in 2025 may not have been the same slot.
**19 slots** differ between that reading and the all-four-saves one, and the
cautious reading is taken. The older three are printed beside each row and are
not allowed to refute anything by themselves.

**The 493 constant-written flags get refutations and flips printed, and their
zeros counted.** The maintainer's answer, against the brief's narrower question
of whether "0 for this account" was worth printing at all. 138 refuted, 41
moving between 0 and 1 as corroboration, 144 always 0 and 134 always 1 counted
without a row apiece, 36 unreachable. A zero says nothing: one account that has
never reached the content behind a slot reads 0 exactly as one that has reached
it and left it off does.

**A length correlation prints only where the container's name and the section's
share a word.** The maintainer's answer. The test is doing the work rather than
tidying the output: **96** save slots hold a list, **78** of them are the same
size as some shipped section, and **six** share a word with one. `save.Spelunk[6]`
holds 82 entries and so does `SummonUPG`, which is what the other 72 look like.

`docs/unknown-indexes.md` gains the same column from the other direction and it
fills **3 rows of 46**. A word shorter than four letters is dropped and so are
`info`, `list`, `data`, `stuff` and `bonus`: without that, `BugInfo` matched
`RefineryInfo` on being information.

**A report prints a number in full and a string only by its shape.** Raised by
this task, not anticipated by the brief, and answered by the maintainer.
`save.OptionsListAccount[476]` holds a leaderboard record carrying five other
players' account names, and nothing tells a string like that apart from the
other 69 by looking. `text, 109 characters` costs nothing -- a name cannot be
read off a string value anyway.

**The page's statement language stops at assignment, `if`/`elif`/`else`,
`for … in range`, `break` and `return`, and the rest is its own task.** The
maintainer's answer. That set covers 185 of the 279 multi-statement rules; the
39 whose loop the renderer could not put in the counted shape, and the rules
that construct objects or push onto lists, are Task 37.

**The recorded answers are checked offline first, and a live oracle is its own
task.** The maintainer's answer to "recorded, live, or both" was *both, offline
first*. The offline half is built and reports **87 agreements with the game's own
answers and 2 disagreements**, both of which rest on save state recorded 16
hours before the save was taken. The live half -- attaching to the running client
over the Chrome DevTools Protocol and calling `_customBlock_*` directly -- is
specified in Task 38 and deliberately not built here: it cannot be run, and so
cannot be verified, without the maintainer starting the game under a debugging
port.

**Nothing was promoted to `confirmed`.** That stays the maintainer's edit.

## Task 38's decisions, awaiting numbers

Task 38, 2026-08-29. The task the maintainer asked for, and it changed shape
twice while being built.

**The live client is not the oracle. The game's own code, run offline, is.**
The maintainer, mid-build: *"Can we not create our own dummy save loader?"* The
CDP route had been built by then -- a WebSocket client and a debugger scope-walk
-- and was deleted rather than kept, because it loses on every axis that matters:
it needs the account logged in, it claims the player's idle time on every run, it
cannot go in the suite, and two runs of it are not the same experiment.

`websocket-client` was added for it and removed with it. The dependency set is
four again.

**`__idleon_cheats__` does not exist, and the brief rested on it.** Measured:
zero occurrences in the shipped bundle. It is injected by a cheat loader into a
patched client, so `idleon-efficiency`'s debug tool -- and the brief written
around it -- assumed a modded game. The vanilla bundle assigns to `window`
fourteen times, all `requestAnimationFrame` and audio.

**Exactly one line is added to the game's source, and it is an accessor rather
than a change.** `function (n) { return eval(n) }`, spliced into the module
scope, makes every closed-over variable reachable by name. Nothing else is
touched, so what runs is the shipped code.

**Where it goes is found by the parser, and the rule is not "the nearest
enclosing function".** From any `X._customBlock_Y = function`, it is the nearest
enclosing function that *declares X*. Two functions enclose the assignment and
only the inner one declares the receiver; injecting into the outer one puts the
accessor where it can see nothing, and every lookup then returns `undefined`,
which reads as an empty game rather than as a bad offset.

**A stub engine could manufacture agreement, so the harness is validated before
it is used.** Against the 431 answers recorded from a live client:
**130 of 353 reproduce one exactly.** The rest are classified and not hidden --
105 threw, 50 read a cache the game fills during its load sequence, 26 needed a
read nothing can supply, 42 differ. A difference here is never about one of our
rules, because no rule of ours takes part; it says the environment is not the
one the client had.

**The caches are warmed by the game and never by us.** The maintainer:
*"Can we not create our own DNSM and populate it ourselves?"* Populating it
would make the harness agree with whatever was put in, which checks nothing. So
the batch is run twice and the first pass discarded: a rule that memoises fills
the cache itself, from the save, with its own code. Measured, that is worth
**eight more agreements and nine fewer cold-cache answers**.

What it cannot reach is stated rather than worked around. `DNSM.CompanionBon` is
written inside a scene `init` handler, which needs the game's load sequence and
actors nothing here can credibly stub; `Companions` therefore answers 0, exactly
as the game does on a cold cache, and the bonuses multiplying by it come out
three times small. Those are counted, not compared.

**A call that had to invent a read is not a check**, unchanged from Task 35's
rule and applied the same way.
