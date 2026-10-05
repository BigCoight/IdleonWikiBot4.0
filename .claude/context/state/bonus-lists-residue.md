# W32 residue: what the bonus lists leave open

Items the bonus lists leave open. Each names what reopens it and who acts.

## The repositories hold each bonus's curve (done)

Each system's row holds `bonus_curve` (`BonusCurved`, `models/common/level_curve.py`),
with `second_curve`, `curse_curve`, `passive_curve`/`blessing_curve` and
`dollar_curve` where a row has more than one mark. 45 models build it from their own
columns or a game constant; `SneakingItemRepo`, `GamingPaletteRepo`,
`CompassUpgradeRepo`, `LegendTalentRepo`, `MineheadUpgradeRepo` and
`SushiStationUpgradeRepo` set it from the rule or fill repository beside them.
`Module:Bonuses/data.json` reads only these fields.

| Left as it is | Why |
| --- | --- |
| `FountainUpgradeRepo`'s `$` | its fill repository reads `FountainUpgradeRepo` itself; the bonus subject joins the fill for `$` |

## Module:PerLevel's two missing scalings (written, not yet published)

`LevelCurve` holds them (`addRising`, and `reduce` as a falling `add`), the list
draws them, and `Module:PerLevel` writes them in the worktree; the gadget's
`addRising` is a build (`.claude/scratch/W32/build_gadget.py`) the maintainer installs.

| Scaling | The game's value at level L (`ArbitraryCode5Inputs`) | Rows |
| --- | --- | --- |
| `add` with an x2 | `x1·L + x2·L(L+1)/2` | 9 talents (Brute Efficiency…) |
| `reduce` | `x1 − x2·L` (PerLevel's `add` would write "+ −2 per level") | Bored To Death |

`intervalAdd` (`x1 + ⌊L/x2⌋`) is drawn by PerLevel but `scaling_curve` returns
none for it; the lists read it themselves.

## Texts whose marks are not fills

| System | What the marks are |
| --- | --- |
| Achievements | reward texts carry `*`, `{` and `&` as display marks ("*{3% Class EXP bonus &for all characters"); the amount is fixed, so no curve. The lists should show them as the game's achievement screen does. |

## Marks the game fills from the player's progress

These rows' `{`, `}` or `$` stand for a total the game reads from the save (a
count, points, discoveries), not a level, so no curve draws them; the lists
leave the mark as the game's text has it. A calculator for them would take
that count as its input. 59 rows on 1.22:

| System | What fills the mark |
| --- | --- |
| The Caverns (16) | the building's running total ("Total Bonus: {x") |
| Card Sets (10) | `Cards[3]`, the set's total from the stars held |
| Crop Scientist (9) | crops discovered |
| Summoning win bonuses (8) | wins in each circuit |
| Gambit (6) | powers of 10 of the gambit points |
| Tome (3), Gaming Superbits (3), Laboratory (3), an Elixir (1) | tome points, spelunk discoveries, the lab's own counts |

Measurements also multiply their base by the measured stat's progress; the
lists draw the base by level only.

## The systems' own pages: what stays open after the sets

| Page | Open | Why |
| --- | --- | --- |
| Spelunking shop | Uncanny Ability to Find Narrow Passages and Rope Subsidy keep `?` for `}` | their readouts are settled as unsayable in `readouts.toml`, though the shop screen fills every `}` with `1 + bonus/100` |
| Coral Kid #4, Royal Armory's Compounding Outposting | `$` stays X | filled from progress |
| Fountain | twelve `$` rows (coin base values, Rubber Ducky, Luck fo' REAL) | the fountain fill extractor settled them as off any curve (screen state or a cap) |
| Divinity | Kattlekruk's major bonus keeps X for `$` and `#` | the bubble levels and the bubbles are the screen's; a TableNote on the Divinity notes page can say them |

The game floors a shrine's value (`floor((L − 1) × inc + base)`); curves carry
`round = "down"`, which PerLevel writes `{⌊…⌋}` and the gadget computes.

## Shared totals a branch reads

A stat branch that reads a total its function computes before its branches
(`AFKgainrates`'s `AFKgainzzALL`, every skill but fighting) carries the
statements that compute it, where the guards around them are settled by its
key. A guard the key does not settle (a save's state) keeps its statement out,
so a total computed only under such a guard is still missing from its lists.
Three branches stay refused for a guard of their own: `afkAttackBonses.D`
(`null != AttackLoadout`), `TotalStats.calcEtcBonuses` and
`RunCodeOfTypeXforThingY.AllTalentLVz`.

## Terms the lists still resolve to no row

281 terms on 1.22 (the stat-bonus export's `unresolved`). Every one is
derivable from the code; none is a question for the developer. The largest:

| Term | Count | What it needs |
| --- | ---: | --- |
| `EtcBonuses("35")` | 29 | a row for misc stat 35 |
| `RandomEvent("KillroyBonuses", k)` | 18 | a source for Killroy's bonuses |
| `SkillStats("WorshipSpeed")` | 16 | the stat's own rule (not in the stat blocks) |
| `cauldronp2wbonuses("CauldronBonus", …)` | 14 | a source for the cauldrons' purchased bonuses |
| `DNSM.ArcMultBon`, `DNSM.LoreEpiBon`, `DNSM.NjaDN1` | 10 each | caches the game fills elsewhere; their sum, followed to where it is written |
| `RiftStuff("eclipseSkulls")` | 10 | a source for the eclipse skulls |
| `Summoning("SummRockUnlocked", …)` | 9 | a source for the summoning rocks |
| `DNSM.DungeonStats["hpMpBloU"]`, `["QTYofItemRAR…"]` | 13 | the RNG items' and the bloodlust stats' keys |
| `SaltLick(5)` | 6 | the sixth salt lick row |
| `Holes("LampBonuses", 99, …)` | 4 | the Infinite Resources wish (`LampBonuses(99)`), outside `4 + 2t` |
