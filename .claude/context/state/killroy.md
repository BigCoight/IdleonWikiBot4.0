# Killroy's Slaughterhouse and the Lore Journal: the code against the pages (W22 parts 1 and 4)

Measured 2026-10-02. Game: build 1.22 (`N.js` sha `49a106e5ea60`, Steam build
25394689), offsets are bytes into that bundle; sections from
`generated/sections/1.22`. Wiki: `Killroy's Slaughterhouse` revision 93686
(M8theone, 2026-08-26) and `Spelunking` revision 99214 (BigCoight,
2026-09-30), read through `api.php`.

`OLA[n]` is `getGameAttribute("OptionsListAccount")[n]`. `L` is a purchase or
upgrade count. "Row" is the `SkullShopDesc` index, 0 to 19; the wiki's picture
`Killroy Skull Shop N.png` is row N-1.

## 1. The Skull Shop

### 1.1 The table, column by column

`SkullShopDesc` is 20 rows of five columns. Purchase: `ActorEvents_122`,
`_event_Click2` (4,273,076 to 4,278,244). Display: `ActorEvents_122`
(4,287,300 to 4,290,952).

| Column | `SkullShopItemRepo` field | What the code does with it |
| ---: | --- | --- |
| 0 | `description` | Two lines split on `\|`; `{` and `}` are filled per row (1.3) |
| 1 | `base_cost` | The price. Bought when `OLA[105] >= cost`; `OLA[105] -= cost` (4,273,076). **The price never changes.** |
| 2 | `cost_inc` | **Not a cost step.** `"0" != col2` selects "drop the item in column 3" (4,273,671). `1` on rows 0, 1, 2, 4, 8, 9 |
| 3 | `reward_id` | The dropped item, `#` replaced by `randomInt(1,2)` (90%) or `randomInt(2,3)` (10%). `Timecandy1` on the 14 rows that drop nothing, a filler |
| 4 | `qty` | Per row: the drop quantity (rows 0-2, 4, 8, 9), the Crystal Mob count (3), Library checkouts (6), Refinery cycles (7). Unread on 5 (the code adds a literal 10 balls) and 10 to 19 |

Skulls: `OLA[105]`. Each week it is set to `max(ArmoryUpgBonus(81), 0)`
(`Design_23_23_EveryScene`, 14,881,766): the Royal Armory's *Weekly Skull
Stipend*, 2 skulls a level, 100 levels.

### 1.2 Unlock tiers

| Rows | Shown when | Code |
| --- | --- | --- |
| 0-9 | always | click handler, 4,271,311 |
| 10-14 | `RiftStuff("KillroyXtra") == 1`: `Rift[0] >= 50` | 4,271,835; rule 10,668,570 |
| 15-19 | `RiftStuff("KillroyXtra2") == 1`: `KillroyXtra == 1` and `OLA[466] >= 3` | 4,272,329; rule 10,668,570 |

`OLA[466]` is the Billroy errand: 0 to 1 talking to Billroy
(`SceneEvents_144`, scene `uAquaA7`, map 307 *Plastic Basin*, 19,641,695),
1 to 2 Killroy asks for an autograph (`SceneEvents_29`, scene `zDesertaTown`,
map 50 *YumYum Grotto*, 20,661,867), 2 to 3 Billroy refuses (19,642,549),
3 to 4 Killroy announces the five purchases (20,662,855). The tier opens at 3,
before Killroy's last line.

Weekly fights (`_customEvent_scrollio`, 4,303,132): 1; 2 when
`ActorEvents_201._GenINFO[58] >= 4`; 3 when that holds and `OLA[227] == 1`
(row 10's unlock).

### 1.3 Every row: effect, display, readers

| Row | Price | Effect (purchase code) | Shown as |
| ---: | ---: | --- | --- |
| 0 | 5 | drops `Timecandy#`: 1 HR 45%, 2 HR 50%, 4 HR 5% | text |
| 1 | 9 | drops `Pearl4` Black Pearl ×1 | text |
| 2 | 10 | drops `Pearl5` Holy Pearl ×1 | text |
| 3 | 3 | `OLA[101] -= 1` (Crystal Mob spawn, reset daily, 14,853,522) | text |
| 4 | 6 | drops `LootDice` Loot Dice ×1 | text |
| 5 | 4 | `OLA[74] += 10` balls, `OLA[417] += 1`; refused at `OLA[417] >= 50`, reset weekly | text; "Hey now! I've only got so many balls..." at 50 |
| 6 | 8 | `OLA[55] += 2` Library checkouts | text |
| 7 | 1 | each of `min(2, 1 + floor(Refinery[0][0]/3))` refineries gains one cycle | text |
| 8 | 8 | drops `PetEgg` Mob Egg ×2 | text |
| 9 | 5 | drops `Ladle` Cooking Ladle ×3 | text |
| 10 | 4 | 1%: `OLA[227] = 1` (third weekly fight); refused once set | text |
| 11 | 9 | `OLA[228] += 1` | `floor(100·v)/100` |
| 12 | 5 | Gaming: `GamingSprout[26][1]` moved to the next nugget | text |
| 13 | 6 | `OLA[229] += 1` | `floor(100·v)/100` |
| 14 | 7 | `OLA[230] += 1` | `floor(100·v)/100` |
| 15 | 15 | `OLA[467] < 2`: 5% (`randomInt(1,100) < 6`) of `+1`; from 2 on, always `+1` | until 2: text; then "Permanently boosts your Gallery Multiplier by +}x", `floor(v)/100` |
| 16 | 7 | `OLA[468] += 1` | `ceil(100·v)/100` |
| 17 | 6 | `OLA[469] += 1` | `ceil(100·v)/100` |
| 18 | 10 | `OLA[470] += 1` | `ceil(100·v)/100` |
| 19 | 12 | `OLA[471] += 1` | `ceil(100·v)/100` |

`v` is `RandomEvent("KillroyBonuses", t)` (10,658,685), with `L = OLA[slot]`:

| Row | t | Slot | `v` | Cap of `v` | Reader (function, offset) | How it reads `v` | Agrees with the shop |
| ---: | ---: | ---: | --- | ---: | --- | --- | --- |
| 11 | 0 | 228 | `1 + L/(300+L)` | 2 | `Sailing.BoatArtiMulti` 10,582,441 | `× max(1, v)` | yes |
| 13 | 1 | 229 | `1 + L/(300+L)·9` | 10 | `FarmingStuffs.NextCropChance` 10,709,737 (`t == 99`) and 10,712,377 (per plot) | `× max(1, v)` | yes |
| 14 | 2 | 230 | `1 + L/(300+L)·2` | 3 | `Ninja."coin"` (Jade) 10,734,550 | `× max(1, v)` | yes |
| 15 | 3 | 467 | `L/(200+L)·10` | 10 | `Gallery.GalleryBonusMulti` 11,002,830 | `1 + (… + v + …)/100` | yes: shown `floor(v)/100` |
| 15 | 3 | 467 | | | `Gallery.PodiumsOwned_Lv2` 11,001,595 | `round(… + min(2, v) + …)` | not shown by the shop |
| 16 | 4 | 468 | `1 + L/(200+L)·1.3` | 2.3 | `Summoning.AllMasterclassDropz` 10,757,158 | `× (1 + v/100)` | **no** |
| 17 | 5 | 469 | `1 + L/(150+L)·0.8` | 1.8 | `ResearchStuff.ResearchEXPmulti` 11,033,343 | `× (1 + v/100)` | **no** |
| 17 | 5 | 469 | | | `Spelunk.SpelunkingExpMulti` 10,996,082 | `× (1 + (v + ArcadeBonus(56) + ShopUpgBonus(59))/100)` | **no** |
| 18 | 6 | 470 | `L/(250+L)·25` | 25 | `Thingies.ReefDayGains` 10,845,371 | `× (1 + (… + v + …)/100)` | yes |
| 19 | 7 | 471 | `1 + L/(200+L)·2` | 3 | none | | no reader |

**Rows 16 and 17, shown against applied** (run from the formulas above):

| Purchases | Row 16 shown | applied | Row 17 shown | applied (Research) | added to Spelunking EXP's % sum |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 1.07x | ×1.0106 | 1.05x | ×1.0105 | +1.05 |
| 50 | 1.26x | ×1.0126 | 1.20x | ×1.0120 | +1.20 |
| 100 | 1.44x | ×1.0143 | 1.32x | ×1.0132 | +1.32 |
| 200 | 1.65x | ×1.0165 | 1.46x | ×1.0146 | +1.46 |
| 500 | 1.93x | ×1.0193 | 1.62x | ×1.0162 | +1.62 |

The applied value reads `v`, not the rounded figure: at 100 purchases row 16 is
×1.01433, not ×1.0144 as the brief and the board give.

`OptionsListAccount.toml` names slots 228, 229 and 467 to 471 "… podiums"; the
code reads them as purchase counts.

**The readers found are complete for the client's code, and row 19 has none
there** (1.22, audited). The wiki does not state that row 19 has no reader
(the maintainer, 2026-10-02): the client's code is not the whole game.

- `"KillroyBonuses"` occurs 19 times: the rule's own branch, the shop's 8
  printed terms (one per bonus, 0 to 7), and the 10 readers above. No reader
  asks for bonus 7.
- No call of `RandomEvent` takes a key built at run time; no block is called
  by a name held in data.
- `[471]` occurs 4 times: the purchase's write and read (4,278,158 and
  4,278,233) and the rule's two reads. Slots 228–230 and 467–470 are likewise
  read only by the purchase, the shop's text and the rule.
- No index is computed into 467–471. All 229 non-literal indexes of
  `OptionsListAccount` (80 expressions) are bounded below 467 or start above
  471:
  - Clamworks `455 + t`: 9 upgrades, slots 455–463. Hoops `419 + t`, Coral
    Kid `427 + t`, Darts `435 + t`: each run ends where the next begins.
  - Orion's owls `268 + 29·OLA[287] + n`: slot 287 is only 0 or 1 and `n` at
    most 7 (Owlz has 29 rows, read at `n + 21`): 268–304.
  - Table-driven offsets: `388 + ArcaneUpg[..][3]` (at most 5),
    `330 + GrimoireUpg[..][3]` (3), `330 + UpgradeVault[..][3]` (0),
    `357 + CompassUpg[..][3]` (4), `357 + PortalCostType` (3).
  - `50 + _GeneralINFO[83]`: −1 to 2. `140 + i`, `146 + i`: the six key
    bindings. Every base above 471 (503, 523, 583, 598, 630, 654) adds a
    non-negative offset.
  - The four loops over the whole list (6,124,251; 6,270,764; 6,409,121;
    18,141,427) only set a missing value to 0, or (`DoOnceREAL < 7`, old
    saves) zero every slot past 35.
- `RandomEvent` is reached only by direct calls (40, all with a literal key);
  nothing aliases it or calls it with `call`/`apply`.

Outside this audit: code the bundle does not hold (the game's servers), and
later builds.

## 2. The room upgrades

Chosen after a run (`ActorEvents_481`, `_event_killroy`, 8,774,500): choice
`n` (0 to 5) adds 1 to `OLA[106 + n]` and 1 to `OLA[112]`, the runs finished.
Offered: `3 + Dream[4]` choices (Equinox *Shades of K*, "Adds another choice at
the end of each Killroy Run", 3 levels), and choice `n` only once
`OLA[112] >= (2n)^min(n, 2)`; the locked ones show "COMPLETE n MORE RUNS TO
UNLOCK" (`_event_killDNQT`, 8,762,647).

| n | Picture | Slot | Runs to unlock | Effect (offset) | Cap |
| ---: | --- | ---: | ---: | --- | --- |
| 0 | `Killroy_Upgrade_1.png` | 106 | 0 | the run lasts `100 + L` seconds (8,963,700) | none in code |
| 1 | `Killroy_Upgrade_2.png` | 107 | 2 | from `L >= 1`, a kill drops a Talent Point with chance `(1 + 0.05·L) / max(10, T² + 10·(T + 1))`, `T = OLA[114]` the Talent Points this account has had from rooms, never reset; the point is `TalentPoint6` (Special Tab) when `T mod 9 = 7`, otherwise Tab `(T mod 4) + 1` (`ActorEvents_1._event_KILL`, 3,435,491) | none |
| 2 | `Killroy_Upgrade_3.png` | 108 | 16 | a kill drops a Skull with chance `(1 + MeritocBonusz(18)/100) · min(0.25, 0.25·(1 + L/100)·max(0.1, 1 − 0.995·K/(K + 50)))`, `K` the run's kills (3,434,724) | 900: from there `0.25·(1 + L/100)·0.1 >= 0.25` and the chance is 0.25 at every `K` |
| 3 | `Killroy_Upgrade_4.png` | 109 | 36 | each of the 300 timed spawns adds `floor(random + L/100)` mobs beside its own (8,963,700) | none |
| 4 | `Killroy_Upgrade_5.png` | 110 | 64 | from `L >= 1`, a kill drops `DungCredits1` or `DungCredits2` (Flurbo edition), even odds, with chance `0.01·(1 + L/100)` (3,436,543) | none |
| 5 | `Killroy_Upgrade_6.png` | 111 | 100 | from `L >= 1`, a kill drops a pearl with chance `0.002·(1 + L/100)`: Black 50%, Holy 45%, Divinity 5% (3,436,763) | none |

The upgrades' names are drawn on their pictures; no string in the bundle names
them.

**Spawns** (8,963,700): 300 timed spawns, spawn `i` (0 to 299) at
`1000·(0.05 + 0.15·i^1.3)` ms, each adding one mob while the run is live. A
kill adds one more with chance 0.6 (3,434,456). A kill that drops a Skull
drops a second while the run's kills are under 150: chance 0.2104 under 50
kills (0.16, then 0.06 on a second draw), 0.06 from 50 (3,435,198). Every
drop in this section happens only during a run whose time has not run out.

## 3. Killroy Prime

`KillroyPrimeRepo` holds **252 rows** (0 % to 251 %, up to 1,000,000 kills),
not 350. The page's kill counts agree with it on every row.

The Rift's rockpile shows `round(100·(1 + v/100))/100` uncapped
(`ActorEvents_481`, 8,852,184); `DamageDealed` applies
`1 + max(0, min(2, v/100))` (4,087,204). Past 565,686 kills (200 %) the shown
multiplier rises to 3.51x and the damage stays at 3.00x.

## 4. Page claims the code contradicts

| Section | The page says | The code |
| --- | --- | --- |
| Intro | "When the challenge resets (weekly) your Skulls will also be reset." | They restart at 2 × the *Weekly Skull Stipend* level, not 0 |
| Skull Shop, row 15 | "5% Chance for +1 Grade"; "After two successful upgrades … caps at +10%" | 5% adds 1 to the count while it is under 2. The count feeds the Gallery multiplier (`+v/100`, to +0.10) **and** Lv2 podiums (`min(2, v)`); the page omits the podiums |
| Skull Shop, row 16 | "+0.01x per level" | `1 + L/(200+L)·1.3`, diminishing; applied as `1 + v/100` (1.2) |
| Skull Shop, row 17 | "+0.01x per level" | `1 + L/(150+L)·0.8`, diminishing; read only by Research EXP and Spelunking EXP, as a percentage (1.2) |
| Skull Shop, row 18 | "+0.1% per level" | `L/(250+L)·25`, diminishing, to 25 % |
| Skull Shop, row 11 | "+0.0025x per level" | `1 + L/(300+L)`, diminishing, to 2x; the first purchase is +0.0033 |
| Skull Shop, row 13 | "+0.02x per level" | `1 + L/(300+L)·9`, to 10x; the first is +0.0299 |
| Skull Shop, row 14 | "+0.005x per level" | `1 + L/(300+L)·2`, to 3x; the first is +0.0066 |
| Skull Shop, row 8 | "Get 2 Pet Eggs!" | the game's text is "Get 2 Mob Eggs!" |
| Room Upgrades | "you may choose one of the six" | `3 + Shades of K` choices, among those the runs have unlocked |
| Room Upgrades | Dungeon Drops "Mobs can drop Dungeon Credits now"; Pearl Drops "Mobs can drop Pearls now" | each level raises the chance by 1 % of its base; credits are half Flurbo edition; pearls are 50/45/5 Black/Holy/Divinity |
| Mob Spawn | the 300th spawn "after around 4:10 Minutes", "150 Timer Upgrades" | 248.06 s (4:08), 148 timer levels |
| Killroy Prime | "Damage Multiplier For Total Kills" to 3.51x | damage takes at most 3.00x (3) |

Agreeing: the 20 prices; the tiers and their conditions; the 50-purchase ball
cap (500 balls a week); base time 100 s; Bonus Skulls' cap at 900; Faster
Respawn's +1 % per level past 100 %; the 60 % extra spawn; the spawn formula;
Billroy's map.

## 5. The Lore Journal (part 4)

### 5.1 Reading a stack

`ActorEvents_38`, `_event_InvItem4custom` (8,138,906 to 8,142,536), when a
`SPELUNKY_PAGE` item is dropped on the reading spot:

1. Refused when `OLA[410] >= Spelunk("MaxDailyPageReads")`, which is
   `5 + 3·RiftSkillBonus(18, 4)` (10,997,447).
2. Refused when the stack holds fewer than 100 pages (`99.9 > qty`).
3. The chapter is the item's `ID`: `Spelunking0` to `Spelunking5` are chapters
   one to six, `Spelunking6` is "Chapter Seven 'FILLER'".
4. With `n` bonuses in the chapter, for `i = 0 … n−1` the bonus `k = n−1−i` is
   tried, last bonus first (8,140,433):
   `(random < min(0.5, (i + 0.5)/4) and qty >= SpelunkChapters[ch][k][5]) or k == 0`.
   The first success takes the whole stack and ends the loop. **The first bonus
   is the fallback**: its column 5 is never decisive.
5. The bonus gains `floor((1 + log2(qty/100) + 3·log10(qty/100) + random) ·
   (1 + ChapterBonus(3, 3)/100))` levels (`Spelunk.PageReadingLVgains`,
   10,997,532). The popup calls the rule again with its own `random`, so the
   number shown can differ from the levels added.
6. A bonus is `ChapterBonus(ch, k)` (10,996,744): its curve (columns 1 to 3)
   at its level `Spelunk[8][4·ch + k]`, times `1 + ArtifactBonus(35)/100`
   where column 4 is 1 (every bonus on 1.22).

Per-try chance: last bonus 0.125, second last 0.375, any earlier 0.5.

### 5.2 Chance per read, by stack size

Chance that a read of a stack of at least that many pages raises each bonus
(computed from 5.1, step 4):

| Chapter | Bonus (game text) | Column 5 | Stack ≥ 1st | ≥ 2nd | ≥ 3rd | ≥ 4th |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 The Fear Within | +{ Base Spelunking Efficiency | 100 | 100 % | 62.5 % | 54.6875 % | |
| | +{% Total Spelunking Efficiency | 2,000 | | 37.5 % | 32.8125 % | |
| | +{% Faster Spelunking Speed | 25,000 | | | 12.5 % | |
| 2 Decay Surrounds | +{ Base Spelunking Efficiency | 100 | 100 % | 50 % | 31.25 % | 27.34375 % |
| | +{% Spelunking EXP gain | 2,500 | | 50 % | 31.25 % | 27.34375 % |
| | }x Total Spelunking POW | 10,000 | | | 37.5 % | 32.8125 % |
| | }x Total Amber Found | 200,000 | | | | 12.5 % |
| 3 This is Gospel | +{ Max Stamina for All Players | 100 | 100 % | 62.5 % | 54.6875 % | |
| | +{% Faster Stamina Regeneration | 10,000 | | 37.5 % | 32.8125 % | |
| | {% extra Overstim Fill Rate | 200,000 | | | 12.5 % | |
| 4 No Escape | +{% Max Stamina for All Players | 100 | 100 % | 50 % | 31.25 % | 27.34375 % |
| | +{% Spelunking EXP gain | 4,000 | | 50 % | 31.25 % | 27.34375 % |
| | +{% chance to not use up Elixir | 100,000 | | | 37.5 % | 32.8125 % |
| | {% extra Chapter LVs from Pages | 2,500,000 | | | | 12.5 % |
| 5 Sunken Plunder | +{% Grand Discovery Chance | 100 | 100 % | 62.5 % | 54.6875 % | |
| | }x Total Amber Found | 80,000 | | 37.5 % | 32.8125 % | |
| | }x Total Spelunking POW | 5,000,000 | | | 12.5 % | |
| 6 Kelp Primeval | }x Total Spelunking POW | 5,000 | 100 % | 62.5 % | 54.6875 % | |
| | }x Total Amber Found | 80,000 | | 37.5 % | 32.8125 % | |
| | +{% Faster Stamina Regeneration | 1,000,000 | | | 12.5 % | |

The request's own example, 12.5 % for the fourth bonus of Chapter 4, agrees.

### 5.3 What the wiki has

- The "Lore Journal" section is two sentences. `{{SpelunkingChapterTable}}`
  sits under "Cave Nodes" and **renders nothing**: `Module:Spelunking`'s
  `p.chapters` queries `Form`, `X1` and `X2` from Cargo's `SpelunkingChapters`,
  which lacks them (`cargoquery` answers MWException on each), and its
  `pcall` returns an empty string. `Template:SpelunkingChapterStore` declares
  them; the table needs Recreate data, or the module reads its JSON instead.
- Chapter 6's first bonus shows "Required pages 5,000" in the data; any stack
  of 100 or more raises it (5.1, step 4).
- `overrides/tables/spelunking_chapters.toml` says the chapter names are not in
  the bundle; the page items carry them (`Chapter_One|'The_Fear_Within'`).
