# What the stat formulas read: design for sign-off

## Today

`overrides/names/bonus_terms.toml`, now `BonusTermRepo`'s rows: 143 sources (121 calls over 72 code names, 10 DNSM tables, 12 save reads), 6 equipment totals, 34 working terms, 1 cavern name. Each source has two parts:

- **Term side**: the call, its key argument and offsets, and the evidence in the code.
- **Row side**: match, text, where and via, written as field paths into exported JSON.

Of the 143 sources, 75 have evidence that names the list the called code indexes. 70 match their row by position or by key.

## Proposal

1. **The chain is read from the game.** The game's code links a term, the dispatch branch it calls, the list that branch indexes by the key argument, and the repository that reads that list:
   - A new code fact reads each called block's branch (`Holes("CosmoBonusQTY", …)` → its body) and records the list it indexes by the argument, e.g. `CustomLists.h.HolesInfo[…][key]`.
   - Repositories already declare their sections, so the registry gives the repository for each list. Nothing is declared twice.
   - `BonusTermRepo` builds its source rows from that fact.
2. **The file keeps only what the code can't show.** That covers keys the code computes, save reads, the 6 totals and the 34 working terms. It stays a typed override file, checked against each build: the call must exist in that build's formulas, and the repository must build. A row the fact now reads is refused from the file, so the file only shrinks.
3. **The row side lives on the models.** A protocol `TermRow` gives `term_keys(slot)`, `term_text(slot)` and `counts`. The defaults read by position or by key, which covers the 70. Models matched by a field of their own (`index`, `id`, `bonusKey`, `line`, `rank`), or by a nested or compound read (`specific.*`, `bonuses[].x`, `passives[].x`, `bonus,curse`), implement the methods. The 18 `where` filters become `counts`. The 3 via lookups (an item's misc stat) become one typed join on `ItemRepo`'s model. A grant's name is the model's `Meta.title`.
4. **The resolver reads typed models**, the ones `exported_rows` already builds, and returns `BonusKey`.
5. **`[[cavern]]`**: one cavern name (The Cove) that the game's text shows only in a villager line. It moves to `overrides/names/` as its own small file, read by `core/bonuses/places.cavern_names`.

## Order

1. The fact over called blocks, and the chain to repositories through the registry. A survey reports how many of the 143 sources it reads.
2. `TermRow` and its defaults, then the special models.
3. The resolver on typed rows; `StatBonusRepo`'s list rows fall.

Proof at each step: `dump_repos.py`, every repository's rows identical; the ten pages identical.

## Questions

- Is the fact over called blocks a new shape (`/capture`), or an extension of the rules facts' reader? **Ruled (the maintainer, 2026-11-02): extend what exists.** `code_lists.code_indexes(code, inputs)` gives each list a branch reads and the inputs indexing it; `stat_formulas` widens to every block a term calls. No new shape.
- Should `[[working]]` stay data (an override) or become code beside `GUARD_CALLS`?

## Survey (1.24 scratch build; signed off the same day)

The `stat_formulas` fact's branches, with each list a branch indexes mapped to the repositories whose sections read that list:

| Sources | What the chain finds |
| --- | --- |
| 52 | the list leads to the toml's own repository: readable now |
| 7 | the list is read by several repositories, and the toml names a Combined over one of them (`CompassUpgrade` over `CompassUpgradeRepo`): readable once a Combined's primary counts |
| 25 | the called block is not in the fact (it keeps only the blocks where sources meet): extend the fact to every block a term calls |
| 28 | the branch indexes a save or calls another block: follow the call one level, or keep the source in the file |
| 9 | the branch is chosen by an argument the survey did not pick out of the evidence |
| 22 | DNSM tables and save reads: no called code, so they stay in the file, checked against each build |

So 59 sources can be read from the game now; the file's residue is about 84 before the fact is extended.

## The equipment totals (survey and rulings, 2026-11-02)

What `TotalStats` does (1.24 bundle, the function's equipment loop; the `stat_formulas` fact keeps only each branch's `TotalStatsDN=0` and expression, not this loop):

- It sums `EquipmentOrder` rows 0 and 1: `for row in 0..1, for slot in 0 .. 8 + 8*(1-row)`, so 16 slots in row 0 and 8 in row 1. A slot only takes an item whose `typeGen` is in `CustomLists.EquipmentTypeReq[row]` (section `EquipmentTypeReq`, which no repository reads yet). Row 1, slot 7 holds `"8"`, a slot no item type fits. Row 2 is food.
- **Skipped while a system is on**, from the loop's guard:
  - row 0, slots 10 and 14 (trophy, nametag): `_customBlock_Gallery("GalleryBonusSystemON",0,0)`;
  - slot 8 (premium hat): `PremHatBonusesSystemON`;
  - slot 12 (cape): `CapevineBonusesSystemON`.
- **In a dungeon** (`_customBlock_Dungon() != -1`) only items whose name holds `Dung` count, and outside one every item does. The dungeon branch of each stat is `floor(TotalStatsDN)` alone.
- **A Power stat** (the argument holds `Power`):
  - `Weapon_Power` sums row 0 only, over items whose internal name holds none of `CustomLists.PowerSuffixes` (`Mining, Choppin, Fishing, Catching, Trapping, Worship, Dung`). On 1.24 that leaves out the 123 dungeon weapons.
  - A skill's power (`Mining_Power`, …) sums row 1's slot at the suffix's position.
- Every other stat `e` adds `ItemDefinitionsGET[item].h[e]`, plus the save's `EquipmentMap` upgrade, from every slot of both rows.

Against `bonus_terms.toml`'s `where`, the same 63 items differ on every build checked (1.20d to 1.25):

- **DNA splicers (4):** `aDNAgun` is a tool slot, and they carry STR/AGI/WIS/LUK/Defence. The toml leaves them out; the game sums them.
- **Replica trophies (25) and nametags (34):** `aTrophy`/`aNametag` slots, summed only while the Gallery system is off.

Ruled (`subjects-rebuilt.md`, "What the game totals over worn items"):

- `WornStat` is an enum by the game's field names.
- Worn means the slot list takes the item.
- The gated slots are counted and marked.

Following that ruling, two more items, not yet put to the maintainer:

- Dungeon items count for the non-Power stats, marked "in a dungeon".
- Weapon Power follows the suffix rule (row 0, the dungeon weapons out).

### Plan

1. `EquipSlotRepo` (`repos/items/`, place `Items`) over `EquipmentTypeReq`. One row per (row, slot), `accepts: TypeGen | None`; a slot holding a number is no type, as documented, and the check is that it fits no item.
2. A fact over `TotalStats`' loop, a shape or a hand reader through `code_literals`/`nodes`, holding:
   - the rows summed and the slots per row;
   - each gated slot with its switch block's argument;
   - the dungeon marker (`Dung`);
   - the Power rule (the suffix list's name, Weapon_Power's row).
   It refuses when the loop's shape changes.
3. `WornStat` (`models/items/`): `StrEnum` of the six field names, `field` naming the `EquipBlock` attribute, `label` = `spaced(value)`. `EquipBlock.worn(stat)` returns the amount. A per-build check against `stat_formulas`' `TotalStats` branches (each branch reading `TotalStatsDN` is a `WornStat`, and the reverse).
4. A view or `JoinedView` of the items with their slot (`ItemRepo` and `EquipSlotRepo` by `typeGen`) gives each worn item its amounts by `WornStat` and its condition (gated by a switch, dungeon only, or none). `Resolver.carriers` and `BonusListingRow.worn_stats` read it. The six `[[total]]` entries and the `Total` model's `field`/`where` go, and the totals' rules (`TotalStats.STR`, …) come from the enum.
5. The Bonuses page: the condition goes beside the worn item's words, a new display column on the shared `BonusDrawn` row (ask the wiki-side shape: a note column, or words). Prove with `dump_repos.py` and the ten pages. The expected differences are the 63 items joining, the gated and dungeon notes, and the dungeon weapons leaving Weapon Power.

## Code indexes against the file (1.24 scratch build, 2026-11-02)

`code_indexes` over each called branch (`rule_code`: statements and expression), a list matched to the source's repository through `_readers` (a Combined counts), the file's key a prefix of the code's:

| Sources | What the code shows |
| --- | --- |
| 42 | the code's list and key agree with the file: build these rows from the code |
| 33 | the called block is not in `stat_formulas`: widen the fact, then survey again |
| 46 | the branch fills a cached `DNSM` table in a loop, reads a save, or calls another block: follow one level, else they stay in the file |

The 42 "Not yet read from the game" rows (the wiki agent's list) wait on this: each needs a source, and the file may not grow (ruled the same day: fact-built sources first).


### After widening (1.24 scratch build, 2026-11-02)

`stat_formulas` reads the 72 blocks and every block they call, to the last call (144 blocks, 1,679 rules, 32 refused branches). A block that passes its own parameters on to one other block is in `hands_on` (`Holes` to `Holes2`, `Summoning` to `Summoning2`, `SkillStats` to `skillstats2`, and three more); `Formulas.rule_of` follows it.

| Sources | Before | After |
| --- | --- | --- |
| code and file agree | 42 | 50 |
| the code's list differs from the file's key | 3 | 3 (`Divinity.Bonus_Minor`/`_MAJOR`, `FarmingStuffs.ExoticBonusQTY`) |
| branch read, no list a repository reads | 41 | 61 |
| no branch | 35 | 7 (computed or argument-chosen keys: `ArbitraryCode` by prefix, `GetSetBonus`, `GoldFoodBonuses`, `RiftStuff`, `FoodBonuses` x2; `GetTalentNumberNoTalentTome` is called only from a screen) |

Most of the 61 are whole blocks whose list is read through a `DNSM` table or another block (`GetTalentNumber`, `CardBonusREAL`, `MealBonus`, `Companions`).

Proof: no grant leaves any stat. The stats gain the terms of the newly read blocks: the AFK gains up to 40 each, plus `SkillStats` keys that hand on to `skillstats2`. 16 unnamed rules are new stats (`FishingToolkit.D1`–`D3`, `TowerStats.damage`, `Stuff2.TotalOpalsEarned` …). Of the ten pages, only Bonuses changes: +36 rows, ~38 changed, 1 gone. Fishing items gain their Depth misc stat (`EtcBonuses('12')`–`'14'`), and their worn stats move to "(Stats)". Carbon splits into (1)/(2): its old row has no text and the new one does.

## Save reads without a source (1.24, 2026-11-03)

Ruled: a save list gets its source where code indexes it beside a game list by the same name. Survey (`pairs.py` in the thirteenth session's scratchpad, over the whole bundle, per function):

- Clear pairs exist: `SaltLick`↔`SaltLicks`, `ArcadeUpg`↔`ArcadeShopInfo`, `Divinity`↔`GodsInfo`, `BribeStatus`↔`BribeDescriptions`, `CauldronP2W`↔`CauldronP2Wbonuses`, `Ninja`↔`NinjaUpg`, `Holes`↔`HolesInfo`.
- Matching a name per function is noisy: a minified loop variable in a large function pairs unrelated lists (`AchSteam2Reg`, `RANDOlist`, `ShopQTY` with most saves). A pair needs more than one shared name.
- Some of the 42 have no list anywhere: `FurnaceLevels` (Forge Upgrades) is read only at literal indexes (`ForgeStats`: `[0]`, `[1]`), and no section or scene names it. The same holds for single option slots (`OptionsListAccount[406]`, Cog Build Speed).
