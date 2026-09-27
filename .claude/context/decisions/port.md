# The 3.0 port gap

Read for porting repositories or touching the coverage tracker. Numbers are
global across this directory.

---

## The source and the denominator

**53. The port source is the fork at `Desktop/IdleonWork/IdleonWikiBot3.0-master`, 165 repositories.**
- **Two 3.0 trees are on disk and the brief measured the wrong one.** The
  maintainer's own is 120 repositories, stopped at the 2.28 era; **the fork is a
  strict superset** (`set(own) - set(fork)` is empty) and carries the World 6 and
  7 tables.
- Eight 4.0 repositories exist *only* in the fork, so they were already ported
  from it. Measuring against the 120 would report those eight as having no source
  and **hide 45 real targets.**
- **Cost accepted:** the fork is someone else's work and its newer repositories
  are unchecked by the maintainer. The triage answers that by evidencing each row
  rather than trusting the fork's shape.
- Corrects the brief's headline: the gap is **111 fork repositories with no
  same-named 4.0 class, not 78**, and 4.0 has **61** repository classes, not 59 —
  two files hold two repositories each, which is also how three already-ported
  repositories went on being reported as outstanding.

**69. The fork lives beside this project**, not in `Downloads/`. No Python
hardcodes the path — `survey` and the coverage report take it as an argument.

**54. The tracker measures coverage over every fork repository; the triage is hand-maintained in `overrides/names/port_map.toml` and machine-verified on every run.**
- `reports/still-to-port.md` answered *"what did the generator choke on"*, which is a
  different and much smaller question than *"what is missing"*. Measured: of 165
  fork repositories the generator recorded 38 and **dropped 127 before any
  record** — 51 as already ported and 76 through six unrecorded `continue`s.
- **Name similarity is not evidence.** A claimed rename must name a 4.0 repository
  that exists **and** reads at least one section the fork repository read, or the
  report raises. `EnemyRepo → MonsterRepo` and
  `PostOfficeRepo → PostOfficeUpgradeRepo` were both plausible and both wrong.
- Verified renames: `DungItemRepo → DungeonItemRepo`,
  `DungEnhanceRepo → DungeonEnhancementRepo`, `EnemyDetailsRepo → MonsterRepo`,
  `TalentNameRepo → TalentRepo`.

**55. `core/tools/port/port.py` is no longer throwaway.** It is the instrument the coverage
number is measured with, so it has to be readable. **Its silent `continue`s are
the defect, not its length.**

**156. A source repository is matched by its file stem *or* its class name.**
- The tracker keys on file stems (what `port_map.toml` names and a human reads),
  but **every dependency edge in the fork is written in class names, and 8 of its
  165 files disagree** — `DiscoveryRepo.py` holds `SpelunkingDiscoveryRepo`.
- Testing only the stem was wrong twice over: it reported `TaskDescriptionsRepo`
  as outstanding *while* counting 4.0's `TaskDescriptionRepo` as having no source
  — a point of coverage in each direction — and left two dependency edges pointing
  at nothing, so `TunnelRepo` read as unblocked when it waits on `DiscoveryRepo`.
- The stem stays the identity; the class name is an alias tested alongside it.
  **Renaming the fork's eight files was rejected** — someone else's tree, and the
  port source has to stay comparable.

---

## Model shape

**57. `SpecificItemRepo` keeps its 20 subtypes.** One model with every field
optional would be a much smaller port and is **exactly the widening
`coding_style.md` forbids** — and it would flatten the TypeScript interfaces
decision 2 keeps deliberately. One model per file, a discriminated union on
`typeGen`.

**111. A drop is one model with a `kind` enum, not six classes.**
- Every row in `DropTables` and `MonsterDrops` is exactly four columns —
  **measured, 2,087 of 2,087** — and 3.0's six subclasses declare the same four
  fields between them. Only the wikitext they render differs, and rendering is not
  the model's job in 4.0.
- **Deliberately the opposite answer to 57, for the same reason:** there the 20
  subtypes carry genuinely different fields; here six identical classes would be
  ceremony and would emit six identical TypeScript interfaces.
- `DropKind` is a `StrEnum` derived from the item name, so the classification is
  still stated rather than left to the consumer.

**154. Three repositories that differ only by section name share one base, and one model.**
- `CardBonusRepo`, `CardSetBonusRepo`, `EtcBonusRepo`: in the fork their three
  bodies are **byte-identical apart from the section**. 4.0's extractor hands all
  three over as a mapping of id to text, so nothing is left to differ.
- `repos/bonusmap/base.py` — **called `base.py` because the registry skips that
  name**, which is how an abstract repository stays out of discovery.
- **The id is read, never counted.** `IDforCardBonus`/`IDforETCbonus` start at 1
  and `IDforCardSETbonus` at 0, and every card points at these by number, so
  numbering by position would shift two tables of the three. The sort is numeric
  for the same reason — the section arrives as a JSON object, and `"10"` sorts
  before `"2"` as text.

**80. The TypeScript emitter learns discriminated unions.** The emitter wrote one
interface from `repo.model_class()`, so a `WeaponItem`'s `reach` would have been
an excess property and `tsc` would have rejected the file. A repository with mixed
row classes now emits every subtype plus a union discriminated on `typeGen`.

**160. An aggregator carries references, not copies.**
- 3.0's `UsesRepo` stored a rendered display name beside every reference, so a name
  lived in the recipe repository **and again in every use of it. Two copies of a
  name drift, and the second is the one nobody updates.**
- A use says which repository and which row. The reader already has the
  repositories; what it does not have, and cannot compute, is the join.
- **Exception:** where the source's name exists nowhere else — an event box, a
  contest prize — it is carried, because there is nothing to look up.

**56. The three aggregators are ported as real 4.0 repositories.**
- An aggregator is an ordinary repository whose sections tuple is empty; 4.0
  already resolves annotated dependencies topologically.
- **Leaving the join to whoever consumes the export was rejected**: it would move a
  decision about what an item *is* out of the place that can fail loudly about it.
- They are late work: `SourceRepo` alone has **16** dependencies, not the eight the
  brief said, and 347 lines.

**78. `ItemRepo`'s closure was measured, and it is not ten.**
- `SourceRepo` brings 16 of its own and `DetDropsRepo` brings the whole enemy
  group: **about 30 repositories stand between here and `ItemRepo`.** Promising it
  in one run means either a commit nobody can review or a repository built on
  guesses.
- The tracker carries the real closure, so the next run starts from a measured
  number rather than the brief's ten.

**58. After the item repositories comes the enemy group; the NPC group waits.**
Eight repositories plus `MapNameRepo` and `MapPortalsRepo`. It has a foundation the
NPC group does not: `MonsterRepo` is already ported and all eight key off it.

---

## Where 3.0 was wrong, and what replaces it

**82. 3.0's `miscUp2` bug is fixed, not reproduced.**
- `getMisc2` reads `if not item.UQ2val == 0 and item.UQ2txt == "0"` where its
  sibling reads `if item.UQ1val == 0 and …`. **The `not` is on the wrong operand**,
  so the guard fires for items that *have* a second bonus and misses those that do
  not.
- Measured: **744 rows of 3.0's published `SpecificItemRepo.json` carry
  `miscUp2: "00"`.** 4.0 emits an empty string and lists the difference as
  intended rather than investigating it again at the next comparison.

**79. An item whose `typeGen` no subtype handles is exported as a `BaseItem`, and the unhandled type is recorded as a problem.**
- 3.0 collected them in a local set and printed it, losing **41 items** — exactly
  the gap between the 2,441 the game ships and the 2,400 in 3.0's published JSON.
- **Both halves matter.** The item still reaches the export, because its `common`
  block is real data. One `version.problem(...)` per unhandled `typeGen` says
  plainly it was not classified.
- **Raising was rejected:** a `typeGen` invented in a patch would take the whole
  export down, and the point of the problem list is that one bad row does not lose
  the other 2,440.

**84. A card's drop chance is the highest any source gives, and a card with no source has none.**
- Three tables list card drops and they **disagree on 38 cards**. 3.0 kept
  whichever it read last — the dungeon pass — so **20 cards were published at a
  drop chance of 0** while the monster they come from drops them normally. Taking
  the highest is what a player wants to know **and independent of read order**.
- **51 card items appear in no drop table at all**, and 3.0 gave them a chance of
  1 — right for a guaranteed quest card, **fabricated** for a card whose source is
  not modelled yet, and the two are indistinguishable in the output. `dropChance`
  is optional and those 51 carry nothing.
- Fell out of the same reading: 3.0 tested a drop's name against the first *four*
  characters, so `CardPack6` got a drop-chance row nothing looked up. The prefix is
  `Cards`.

**113. A boss attack keeps its damage whether or not anyone knows its name.**
- `BossDetails` ships 122 damage values across 18 rows. 3.0 named them from a hand
  table and keyed the attacks **by name**, so its 20 `filler` entries collided and
  **19 of the 122 values were silently discarded** — `Boss4A` publishes 2 attacks
  where the game ships 7. Another 21 are published under invented names.
- Attacks are an ordered list carrying `index` and `damage` always, and `name` only
  where a real one is known (25 names covering 75 of 122).
- **Decision 22 applied to a second table.** Keeping 3.0's shape trades 19 real
  numbers for 20 labels that say nothing.

**155. A transformation 3.0 applied for the wiki's benefit is not ported.**
- `ArenaBonusRepo` called `.title()`, which capitalises the first *character* of a
  word, publishing `UNLOCKS_3RD_MOB` as **`Unlocks 3Rd Mob`** — the exact failure
  `types.titlecase` already documents. **Casing is presentation** and belongs to
  whatever renders it.
- Same answer removes two wrapper models: `DungTrait` held one `name` field and
  `QtylessComponent` one `item` field, exporting `{"item": {"item": "Copper"}}` —
  **a tree to carry a string.** A trait has no second property, so it is a string;
  if one ever gains a field it becomes a model again.
- **Keeping 3.0 byte-identical was rejected:** it means publishing `3Rd` forever to
  avoid a diff explained in one line.

**112. The 26 drops the game splices in at runtime are carried, in `overrides/tables/drop_inserts.toml`.**
- They are in no extracted section — the game adds them to `CustomMaps.DropTables`
  after load. Each entry cites the byte offset in the 1.20 bundle where the engine
  does it. Leaving them out publishes drop tables that disagree with the game by 26
  rows.
- **The obol chances scale by `(1 + Tasks[2][1][0]/20)`, a save value**, and the
  block is gated on it exceeding 0. **So there is no unscaled truth to publish**: at
  T=0 the obols do not drop at all. T=1 is the lowest value at which they do, is
  what 3.0 baked in, and is what the wiki shows — **stated on the file rather than
  hidden in a constant.**
- **Two 3.0 defects corrected:** it attached `Crystal1`/`Crystal2` to one
  difficulty each; the bundle splices them for all three.

**72. `NpcHeadRepo` keeps 3.0's rolled values as overrides; only NPCs added later are rolled fresh.**
- 3.0 called `random.choice` on an **unseeded** global, once, so the values are not
  reproducible from the code. They survive in its exported JSON: **95 NPCs, 94 with
  a maiden name and star sign, 95 with a birth weight.**
- Lifting that table into `overrides/` keeps every value the wiki already shows,
  which reseeding would have changed. A new NPC gets a fresh assignment seeded from
  its name, stable thereafter.

**81. `Card` gains `category` and `order`.** 4.0's `CardRepo` flattened the 13 sets
and kept neither. `CardRepo` already iterates the sets, so both are free where it
stands; **computing them again inside `SpecificItemRepo` was rejected** — the same
derivation in two places drifts.

**83. The five hand-authored item tables live in one `overrides/tables/item_tables.toml`.**
`skillNames`, `toolSkills`, `pouches`, `stampTypes`, `cardNames` — out of 3.0's
`helpers/Constants.py`, **exactly the Python-holds-hand-data pattern
`repos/overrides.py` was written to end.** One file, because all five are item-side
lookups read by one repository.

---

## Data shape edge cases

**114. `MapDataRepo` keeps 3.0's keying, and says nothing about the repeats.**
- 327 maps, 119 distinct enemies. Ordered view holds every map in the game's order;
  keyed view holds the first map each enemy appears on.
- Repeats go through `append` rather than `add`, so duplicate-key reporting stays
  quiet — **an enemy living on two maps is ordinary, not a fault**, and ~200
  problems on a clean build would drown the ones that matter.
- `MapNameRepo` has the same collision from the other end: **161 of its 327 internal
  names are the game's padding `Z`.** Kept in the ordered export, where position is
  an index other map tables use, and out of the keyed one.

**157. A column whose values are mostly numeric and sometimes a word is a string, not a coerced blank.**
- `SpelunkRocks` column 7 holds a number on the first rock of each tunnel and the
  letter `f` on the other 105. `TaskShopDesc` column 6 holds the word `cost` on the
  five rows the game has not written yet.
- **Making either `None` means adding `f` and `cost` to `types.BLANK_WORDS`, which
  every model in the tree shares.** A bare `f` appears **196 times across 8
  sections**, four of them read by repositories that already export — so widening
  the blank vocabulary is a measured change of its own with its own `format`
  question, not a detail of porting two tables.
- **Refusing the row was rejected:** it drops 105 of 115 rocks from the ordered
  export and shifts every index into it.

**158. A repository reading several sections names the one its unnamed columns are in.**
- `tools/unnamed_columns` refused a multi-section repository outright, and it was
  right to — *"column 6"* does not say column 6 of **what**, and picking the first
  declared section addresses whichever happened to be written first. But that left
  `IslandInfoRepo` unable to ask its question at all.
- `columns_from` is checked against `sections` and a name it does not read is
  refused. Left `None` where there is nothing to disambiguate.

**159. A ragged index may be named by its contents, and the atlas says so.**
- `evidence = "content"`. Five indices were read by a repository and **by no logic
  rule at all**, so `rule` evidence was never going to arrive — the choice was to
  name them from what they hold or leave two repositories unported forever.
- **This is not decision 24's coincidence.** A size match says two tables are the
  same length; `Spelunky[6]` being fifteen place names beside fifteen ascending
  numbers and fifteen unlock sentences says a list **is** a list of places.
- Every such entry carries a `note` saying what the contents are, so the reasoning
  is on the row rather than in a commit message. **Weaker than `rule` and recorded
  as such** — stronger evidence replaces it if the game's logic ever reads one.

---

## Tables the game ships that 3.0 never saw

**199. A table is worth porting when the game's own rules name its columns, and the neutral names go to the developer.**
- The rules that settled four of this round's tables, quoted because they are the
  evidence and not a summary of it::

      Fountain_UpgUnlocked  HoleFountUPG[g][i][1] == -1
                            || Holes[31][g][ HoleFountUPG[g][i][1] ] >= 10
      Cost_FountainUPG      HoleFountUPG[g][i][4] * pow(...[5], Holes[31][g][i])
      CanWeAfford           Holes[9][30 + HoleFountUPG[g][i][3]] >= cost
      Task                  RiftStuff[4][ Rift[0] % 100 ]
      RiftCompleted         Rift[1] >= RiftStuff[5][Task]
      EmperorBon            DNSM.EmperorBon[e] += EmperorBon[1][e],
                            e = EmperorBon[2][n]

- **A column whose meaning changes between rows gets no name at all.** `NjEQ`
  column 3 is a sentence on a hat and a number on a charm, and column 5 is a
  number on a gemstone and the bonus text on a pristine charm. Four of its six
  columns keep `x1`-`x4` and reach
  `reports/questions-for-the-developer.md`, which is where they now appear.
- **A constant column is not carried.** `CosmoUpgrades` column 1 is the literal
  `0` on all 33 rows and nothing reads it — the same answer `IslandInfo`'s
  `Sahara` column got, for the same reason: repeating it would look like data.
- `where_used` answers this question in one command and answered it for all 13:
  only `EmperorBon` is read by the deciphered corpus, so the rest were read out
  of the bundle at the offsets `grep -b` gave.

**200. Most of these sections are parallel lists, not tables of rows.**
- `EmperorBon` is text, value and order; `RiftStuff` is seven unrelated lists;
  `HoleFountUPG` and `CosmoUpgrades` are one list per group. A model with
  `column()` fields cannot express any of them, so the repository assembles a row
  from the *n*th entry of each -- the shape `FishPoolRepo` already had.
- **The transposition is carried, not dropped.** `EmperorBonus.awarded_at` and
  `RiftTask.levels` are the order list read the other way round, which loses
  nothing and is the only statement of when a bonus is granted or a task set.
  Verified against the reference's independent reading of `EmperorBon`: its
  `levelMappings` for bonus 0 is `[0, 2, 6, 11, 15, 19, 25, 32, 44]`, ours is the
  same list.
- **A neutral name needs a `column()` or the sweep refuses it.** `field_sites()`
  raises `UnaddressableColumn` for an `x<n>` field with no column, so a
  parallel-list model cannot carry one: the honest option is to leave that list
  unread and say so. `RiftStuff`'s seventh list -- 14 hues indexed by
  `floor(Rift[0] / 5)` -- is left for that reason.

---

## The export a consumer can still read

*Unnumbered: Task A63 is running in a worktree of its own and may record
decisions of its own. The numbers are the architect's to assign at the sweep.*

**The baseline is the consumer's own vendored copy, and the report stamps which tree it read.**
- **Three 3.0-side trees are on disk and they are eighteen months apart.**
  `../IdleonWikiBot3.0` is 202 models and 114 repositories, newest file
  2025-04-02. `../IdleonWikiBot3.0-master` is 255 and 159, newest 2026-08-23.
  **`../idleon-efficiency-main/data/domain` is 257 and 161, newest 2026-08-27**,
  and is a strict superset of the fork: exactly `FountainCurrencyRepo` and
  `FountainUpgradeRepo` more, nothing missing.
- The consumer's copy is the baseline because it is what the consumer reads.
  Measured against it the counts are **117 shared, 51 only ours, 44 only
  theirs**; against the fork they are 116 / 52 / 43, and the difference is those
  two repositories.
- **A report that does not say which tree it read cannot be checked.** The first
  attempt at this comparison was generated against the April 2025 tree and says
  202 where the answer is 257, and nothing in it says so. The source path and
  the date of its newest file are now the second and third lines of the page.

**Rows are joined by the key each side declares them with, and a name beats a number.**
- Pairing the *n*th row of one export against the *n*th of the other reports
  every field of every row as changed. **We key `ItemRepo` by row number and the
  fork keys it by item name**, and 15 repositories differ that way, so the join
  has to try every name each side gives its rows and take the pairing that
  reaches most of them.
- A column of unique integers matches another column of unique integers by
  arithmetic. A text key is preferred outright and a numeric one used only when
  neither side has one; four repositories reach neither and are reported as
  unpaired rather than pretended to match -- which is itself the finding,
  because the fork nests its bubbles under six cauldrons where we emit 244 flat
  rows.

**A value match on fewer than four distinct values is counted, not published.**
- `bronzeNode` against `x7`, and `x1` against `x3`, match on columns holding
  nothing but zeroes and ones. **19 such matches**, every one of which looks
  right and none of which is evidenced. They are listed as the edge of the
  measurement.
- A second pass matches columns after the differences this project made on
  purpose are levelled away -- a number the game wrote as a string, a sentinel
  standing in for a blank, the fork's stripping of the game's placeholder.
  **25 renames are found only that way**, and reporting them as a field lost and
  another gained would hide the one fact a consumer needs.

**Every difference that is not a rename is declared with a reason, and a stale declaration fails too.**
- Renames need no help: they are found from the values. **A field that keeps its
  name and changes what it holds is the dangerous case** -- no compiler and no
  test on either side catches one, and `BuildingRepo.bonus` was an empty string
  in 27 of 27 rows for as long as nobody looked.
- `overrides/names/export_differences.toml` holds **94 changed and 91 with no
  counterpart**, each with prose saying what differs and why ours is the answer
  we mean. Three kinds of answer are legitimate -- theirs was wrong, ours is
  deliberate, the game changed -- and **"not sure" is not one**.
- The check runs both ways. A declaration nothing measures is as much a failure
  as a difference nobody declared: a difference that was fixed leaves its reason
  behind, and a stale reason reads exactly like a live one.

**Display text carries both forms, and the rule that relates them crosses into TypeScript.**
- The game ships underscore-separated text. The fork publishes the underscores
  on some tables and spaces on others; we published spaces and threw the
  original away, so a consumer wanting to split on the game's own separator
  could not.
- `DisplayText` is now a `GameText`: **a `str` subclass, so everything that
  worked on a string still works**, carrying `raw` beside it. The exported data
  holds the raw text and a `GameText` class derives the readable form by the
  same rule. **The class is what crosses rather than two strings** -- two
  strings drift the first time either side reformats one.
- **The JSON exports are unchanged, byte for byte.** They held the readable form
  before and hold it now; the second form is a TypeScript concern.
- Measured: this settles **101 of the differences** outright. The cost is a
  strict equality against a text field, which compares object identity; loose
  equality, template interpolation, `replace` and `String(...)` all work.
  **17 strict comparisons against a text field exist in the consumer's own
  code.**

**A table whose columns mean different things per row is split per kind, not named per column.**
- `NjEQ` column 3 is a sentence on a hat and the bonus's base value on every
  other kind, and the game branches on column 0 before reading anything else.
  One model with a field for each reading is a model where half the fields are
  wrong on any given row.
- **This is decision 199 kept, not overturned.** That decision refused to name a
  column whose meaning changes between rows; splitting the rows first means the
  columns no longer do. Six models, and the `ItemStat` and gemstone rules name
  four columns the fork left as `xN` -- `base_value`, `growth`, `scale`,
  `bonus_value`.
- **The fork's own split is not the model to copy.** Its `NinjaGemstone.bonus`
  holds the "Hold down to add this Gemstone" sentence, which is a description;
  its gemstone branch constructs a `NinjaTrinket`; and its `itemType` calls kind
  1 `Weapon` when it holds both gloves and weapons.
- Fell out of it: **a repository's unnamed columns live on its row subtypes**,
  and the sweep asked only the declared model, so `SpecificItemRepo`'s twenty
  had never been asked about. 208 placeholder fields where there were 189.

**A float is written as an integer only where the integer is the number.**
- `int(2.5e43)` is `25000000000000002205340351326605660175466496`: a value that
  looks exact, is not, and cannot be typed back in. Above 2^53 the nearest float
  to a round number is not that number, so the digits are the gap.
- **The rule is asked when writing and never when reading.** A `Count` above
  2^53 is still an exact integer and Python holds it; applying the writing rule
  to validation refused four bribes whose cost is 7.1e19.

**Where the fork's name is a guess, ours stays neutral.**
- The brief said to adopt the fork's names for the 15 `xN` columns. **No rule in
  the deciphered logic reads `ColosseumInfo` at all**, so `colMap`, `infoX`,
  `bronzeNode` and the rest are its reading of the numbers. `bronzeX` is 665 on
  Dewdrop, which is also that colosseum's first wave's base score.
- Three are adopted: three ascending coin rewards on a three-medal event are
  `bronze_score`, `silver_score` and `gold_score`. **Named from their contents,
  which is the weaker evidence and is said on the field.** The other twelve keep
  `xN` and are asked about.
- The same answer covers `CompassUpg` -- where the fork numbers the same five
  columns `x2`-`x6` and we number them `x1`-`x5`, so a name collides while every
  value agrees -- and `HoleBuildingRepo`, `IslandInfoRepo` and
  `CosmoUpgradeRepo`, where the fork resolves a number to a word from a
  hand-written table.

**Three more places the fork is wrong, found by the comparison.**
- **`LabBonusRepo` has `bonusOn` and `bonusOff` the wrong way round.** Its model
  declares `bonusOn` at column 4; the game's rows say otherwise -- Animal Farm is
  `0, 1` for a one percent bonus, Wired In `1, 2` for `2x`, Gilded Cyclical
  Tubing `1, 3` for `3x`. All 18 rows.
- **`BribeRepo.amount` loses six rows' values.** Six of the 41 hold two indices
  in one cell -- `6&7`, `13&7`, `20&7`, `27&7`, `34&7` -- and the fork's
  `Integer` type publishes `-1` for each.
- **`BribeRepo.cost` rounds.** The game ships 12,121,212,121,212 and the fork
  publishes 12,121,200,000,000.

**Two of our own tables were read at the wrong columns, and the game's rules said so.**
- **`SushiUPG` column 1 is the max level, not a base cost.** `save.Sushi[2][e]`
  is the upgrade's level and the availability rule compares it to column 1, with
  a `> 998` arm that is the game's own way of saying a 9999 means no limit --
  which is why reading it as a base cost published a max level of 1 on 33 of the
  45 upgrades. Column 2 is the cost exponent, column 3 the bonus per level, and
  column 4 a cost multiplier the export did not carry at all.
- **`MineheadUPG` shares that model and its own rules say the same three
  things**, against `save.Research[8]`. Sharing a model is sharing a claim about
  what the columns mean, so the second table is evidenced rather than assumed.
- **`CompanionDB` rows are twelve columns wide and the model declared eight**,
  so every companion's second bonus went unread. Nothing in the deciphered logic
  reads the section, so the two new names come from what the columns hold: a
  second sentence beside the first, and a second number beside the first.

## Two things the fork's changelog did, kept out of the code that replaced them

Both were written down only in a 4.0 docstring, as the story of what 3.0 did.
The rule each argues for stays in the code; the observation about the fork is
here.

**`intToWiki` filtered.** 3.0's changelog dropped a hidden field rather than
counting it, so a change to a field nobody had thought to list was invisible.
4.0's `Meta.hide` counts instead -- `diff.presentation` states the rule, and a
changelog that can hide a change is not a changelog.

**The `Drop: Drop: []` unwrap was written by hand.** 3.0 carried a comment
removing that one iteration, on a model with a single field holding a list.
4.0 states it over the *lines* rather than over the models, because by the time
a wrapper is drawn its other fields may have gone for reasons the model cannot
see -- see `diff.changelog._collapsed`.

## Jelly Operation, and the two declarations 1.22 left stale

Settled by the maintainer 2026-09-27. Unnumbered: numbers are assigned at merge.

**`JellyUPG` is read by the sushi station's model.** The Jelly rules make the
same four claims about the six columns that `SushiUPG`'s do: `CanWeBuyUpg`
compares `save.Research[17][e]` to column 1 with a `> 998` arm, `UpgCost` raises
column 2 to the level and falls back to 1 where column 4 is 0, and `UpgradeQTY`
multiplies column 3 by the level. Sharing the model is sharing that claim, and
here it is evidenced.

**`Research[44]` is `JellyUpgradeOrder`, evidence `rule`.** `UpgCost` and
`CanWeBuyUpg` both read it, and `CanWeBuyUpg` allows position *t* only once the
upgrade at position *t-1* has a level -- an order, proved by a rule. The rule's
own name, `UpgCost`, was rejected: it names what reads the entry, which is what
the developer's note corrected on `Research[32]`. `Research[47]` is
`RoG_BonusQTY` and `Research[50]` is `SlotUnlocked`, the names of the rules that
read them, neither a misnomer.

**The order is read from the entries that point into the table.** `Research[44]`
is 100 long against 40 rows: a permutation of 0-39, then 40-99 each at its own
position. A length check copied from the sushi repository adds a problem for
padding. So every row must get exactly one position, and an entry past the
table is a problem only where it is not its own position. Measured on 1.22: 40
positions, no problem.

**`Research` 45, 46, 48, 49 and 51 go to the developer list.** No rule reads
any of them. 46 holds 72 bonus sentences and 47, which a rule reads, holds 72
numbers; pairing them rests on a width, which is not evidence. The derived sweep
takes only all-number entries, so they are one written question, and the report
is regenerated on 1.22.

**A reading's `covers` is a ceiling, not an equality**, for a column and for a transposed purpose alike. The check exists
for rows a reading may not reach, and a patch that adds rows carrying the mark
raises the count. A capture with fewer rows carrying it -- 1.21's 19 against
`ResGridSquares[5]`'s 21 -- has nothing the reading fails to reach. Equality
made every older capture report the newest count as a problem, so no single
number could serve 1.21 and 1.22 at once. Per-version counts were rejected: each
patch would add an entry to every reading.

**`GemShopRepo` is keyed by position: `<tab>/<section>/<slot>`.** The shop's
own names are not unique -- `INSTA OPERATION` twice on 1.22, `2 HOUR LANTERN`
five times on 1.14 -- and keying by name dropped the later row from the keyed
view and from `Data:Gem shop`, which read that view. A list the interface draws
nothing for has no section name and is keyed by its 1-based place in the tab.
Rejected: keying only the later duplicate by `x1`, and a hand-written
`INSTA OPERATION (FREEBIE)`. A page takes the purchase's name from
`shop_name`, never from the key.

**No Jelly wiki page from this task.** Wiki pages are the wiki worker's.
