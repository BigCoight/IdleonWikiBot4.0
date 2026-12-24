# Issue 2, Part 8: what the game's code does

One write-up per open box of [issue 2](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2), Part 8. Build read: 1.27a. Everything was read from the code; nothing was tried in the running game. Posted to the issue on 2026-12-25, one comment for each item.

Settled only in part: "QuadillionQuadillion" (the letter's font was not found) and the daylight saving hour (one half is on the server). Whether the wiki notes each mismatch is in the table at the end.

## Slab: lower tiers of Dungeon weapons are filled in only on entering World 5's town (1.27a)

**What it does.** It still works, under two conditions. Picking up a weapon adds only that weapon. The lower tiers are added when a character loads into World 5's town (map 200), for each Dungeon weapon already on the Slab:

```
same letter        tiers 1 up to the one owned
letter below       all 5 tiers of the previous letter, one letter only
```

One visit goes one letter down. With a D3 and nothing else, the first visit adds D1, D2 and C1 to C5; the second B1 to B5; the third A1 to A5.

**The cause.** The loop's length is taken before it starts, so weapons added during the loop are not looked at until the next visit. Nothing runs it anywhere else.

**The fix.** Read the list's length on every step, so one visit goes down to A1. To make it work outside World 5, run the same block when a Dungeon weapon is picked up.

**Until then.** Go to World 5's town, leave and come back until nothing is added.

**Where.** `ActorEvents_577`, `init`, the block under `CurrentMap == 200`; the pick-up is `init` of `ActorEvents_44`.

## Divinity EXP, "QuadillionQuadillion": the number ends in "QQ", and each Q is drawn as a word (1.27a)

**What it does.** `NotateNumber(x, "Big")` ends a number with letters:

| Value | Ending |
| --- | --- |
| 1e15 to 1e18 | `Q` |
| 1e18 to 1e21 | `QQ`, two letters |
| 1e21 and up | an exponent, `1.23e21` |

A screen whose font draws `Q` as a word therefore draws the word twice.

**Not settled.** The text "Quadillion" is nowhere in the code, so it must be a picture in a font. The font and the drawing line were not found. The name of the screen, or a screenshot, would settle it.

**The fix.** On that screen, swap the two letters for one unused character before drawing, and give that character the Quintillion picture in the font:

```
text = replace(NotateNumber(x, "Big"), "QQ", "<new character>")
```

Leave `NotateNumber` alone: other screens show `QQ` in plain letters.

**Where.** `NotateNumber` in `ActorEvents_124`.

## The four true skill EXP multipliers: one shared value, and the same five skills left out (1.27a)

**What it does.** All four are factors of one value, `AllSkillxpMULTI`:

```
AllSkillxpMULTI = (1 + Meritocracy / 100) * (1 + Skillium Fancyson / 100) * (1 + Whale) * (1 + Extreme Resources / 100)
```

So yes, all four leave out the same five skills:

| Skill | Why |
| --- | --- |
| Smithing, Alchemy, Construction, Research | their EXP never reads the value |
| Sailing | reads it, then limits the whole multiplier to 1 |

The other 15 get it: Mining, Choppin, Fishing, Catching, Trapping, Worship, Cooking, Breeding, Laboratory, Divinity, Gaming, Farming, Sneaking, Summoning and Spelunking.

**What the game says.** Only Skillium Fancyson names exceptions: "for all skills, except Research and W7 Skill 3!". The Whale says "2x All Skill EXP gain".

**Sailing.** When a boat brings its loot:

```
giveEXP(13, CaptainEXPgain(island) * min(1, SailingExpMulti))
```

`SailingExpMulti` starts at 1 and only grows, so the smaller of the two is always 1. Every Sailing EXP bonus is lost, not only these four: talent 326, the vial, the merit, Skilley Skillet, Rift Skill Mastery and vault upgrade 66.

**The fix.**

```
giveEXP(13, CaptainEXPgain(island) * max(1, SailingExpMulti))
```

For the other four skills, multiply `SmithingEXPmulti`, `ExpMulti(5)` (Alchemy), `PlayerConExp` (Construction) and `ResearchEXPmulti` by `AllSkillxpMULTI`, or name them in the texts.

**Where.** `SkillStats`, `AllSkillxpMULTI`; `ActorEvents_577`, `_event_Sailing`.

## Skill Info: the EXP multiplier shown against the one applied (1.27a)

**Skills where they differ:**

| Skill | Shown | Applied | Missing or extra |
| --- | --- | --- | --- |
| Smithing | the full multiplier | full on crafts; on anvil production it is multiplied by the anvil's EXP points, then flattened from 20x | shown too high from there: it can never reach 70x |
| Construction | 1 + (Construction EXP bubble + stamps + vote + statue) / 100 | see below | shown too low |
| Laboratory | the bonuses, and EXP from Lab Efficiency on its own line | both multiplied, times two more | the four true multipliers, and the +25 of Rift Skill Mastery, are not shown |
| Sailing | the full multiplier | 1x | nothing shown is applied |
| Gaming | 1 + Gaming EXP bonuses / 100 | that times `AllSkillxpMULTI` | the four true multipliers are not shown |

**Construction** also applies these, none of them shown: Sharper Saws, Tempestuous Emotions, the Construction EXP vial, the star sign, the Post Office box past 100, small cogs and the Menagerie's construction board. The cogs around the player on the board come on top of it.

**Laboratory** has one more difference. While the efficiency part is under 1x, Inner Peace is shown but not applied.

**Gaming and bits.** Gaming EXP is made from the bits of the harvested sprout:

```
EXP = (bits^0.5 + 10 * log10(bits)) * AllSkillxpMULTI * (1 + GamingExpPCT / 100)
```

Every bit multiplier therefore raises EXP, by about its square root, and none is in the EXP line. Bits Per Achievement gives `1.03 ^ achievements` bits, so about `1.015 ^ achievements` EXP. It is also missing from the tab's Total Bit Multi.

**Skills where they agree:** Mining, Choppin, Fishing, Alchemy, Catching, Trapping, Worship, Cooking, Breeding, Divinity, Farming, Sneaking, Summoning, Spelunking and Research. Things that are not EXP bonuses come on top, such as AFK gain rates, Worship waves, trap types and Overgrowth.

**The fixes.**

```
Smithing       show a second line for the anvil: ProdExpBonus
Construction   show the whole bracket of PlayerConExp * ExtraConEXPmulti
Laboratory     LaboratoryEXPmulti_DispA * AllSkillxpMULTI, and add 25 * RiftSkillBonus(11) to its sum
Sailing        max(1, ...) in place of min(1, ...), see above
Gaming         AllSkillxpMULTI * (1 + GamingExpPCT / 100)
Total Bit Multi  SproutValueNonPlantMulti * 1.03 ^ achievements, if Bits Per Achievement is owned
```

**Where.** `ActorEvents_116`, `_event_SkillsInfo`; `AnvilProduceStats`, `ProdExpBonus`; `WorkbenchStuff`, `PlayerConExp`; `skillstats2`, `LaboratoryEXPmulti`; `ActorEvents_577`, `_customEvent_GardenETC`; `GamingStatType`, `SproutValueTOTAL`.

## Breedability: the level is limited to 9 in the Tome and for the Wind Walker, the icon goes to 10 (1.27a)

**What it does.** The icon counts from 0 (I) to 9 (X). The level is the same number plus 1, but with the same limit of 9:

```
n     = floor((Breedable Multi - 1) ^ 0.8)
icon  = min(9, n)          picture 0 to 9, I to X
level = min(9, n + 1)      1 to 9
```

At IX both say 9. At X the icon moves on and the level stays 9. The Tome's Total Mob Breedability LV and the Wind Walker's Tempest crit talent both use this level. X needs about 2.18 billion breedability days on one mob (IX about 115 million).

**The fix.** In both places:

```
level = min(10, n + 1)
```

**Where.** `ActorEvents_229`, `_customEvent_TomeQTY` (`TomeQTY[51]`); `Windwalker`, `TotBreedzWWz`; the icon in `ActorEvents_548`, `_customEvent_PetBreed1`.

## Rift Hivemind+: the bubbles are skipped if the first one owned is already upgraded (1.27a)

**What the game says.** Rift Hivemind gives 5 Prisma Bubbles, 7 when upgraded.

**What it does.** They are given on opening the cauldrons, in two steps:

```
if (claimed == 0 and Companions(88) == 1)  { claimed = 1;  prisma += 50 }     5 bubbles
if (claimed == 1 and is upgraded)          { claimed = 2;  prisma += 20 }     2 more
```

`Companions(88)` is the pet's value: 1 for the base pet, **1.5 for the upgraded one**. An upgraded pet fails the first test, and the second test waits for the first. So a player who never opened the cauldrons with the base pet gets nothing, neither the 5 nor the 2.

**Whose side.** The game's own code; the server is not involved. How the pet was obtained does not matter, only that it was upgraded at the first visit.

**The fix.** It also pays everyone who missed them, on their next visit:

```
if (claimed == 0 and Companions(88) >= 1)
```

**Possible second effects.** Two more pets are worth 1.5 when upgraded and are tested with `== 1`:

- pet 27, Gold Ball Shop bonuses: all three places that double them;
- pet 30, Friend Bonuses, Infinite Teleporting: one place accepts 1.5 as well; the first check for teleporting without a World Teleport, the Storage Quickref and one bundle flag do not.

**Where.** `ActorEvents_232`, `_event_CAULDRON`; `OptionsListAccount[518]` (claimed) and `[383]` (bubbles, in tenths); `CompanionDB`, row 88.

## Royal Guardian map: teleporting is not blocked by the options, only by what the click hit (1.27a)

**What it does.** The mode is `_GenINFO[81]`: 0 Collect Resources, 1 Upgrade Outposts, 2 Move Units, -1 none. The teleport code never asks whether a mode is on. A second click on the selected map teleports unless something happened first:

| Mode | What stops it | What gets through |
| --- | --- | --- |
| Upgrade Outposts | the second click clears the selection | nothing, by double clicking |
| Collect Resources | the mouse went down on an outpost | any map without an outpost |
| Move Units | a unit was picked up | every missed drag, as an ordinary click |

**The fix.** Add one condition to the teleport test. It covers double clicks and the Teleport button:

```
and (KingdomEnabled == 0 or _GenINFO[81] == -1 or _GenINFO[19] >= MapWorldsUnlocked)
```

`_GenINFO[19]` is the world being viewed, so worlds outside the kingdom still teleport. The first part keeps teleporting on when Hide Icons is pressed with a mode still selected.

**Where.** `ActorEvents_201`, `_event_map`: the test before `switchScene`.

## Doublethink Memory: does nothing until level 100, then always doubles (1.27a)

**What the game says.** "There's a {% chance to get TWO elixir usages from your Memorized Elixirs, instead of just one!" 1% a level, to level 100.

**What it does.** The chance is never rolled:

```
uses = floor(1 + level / 100)       1 at levels 1 to 99, 2 at level 100
```

**The fix.** Roll once for each elixir, before its loop, and leave out the Red Heart Elixir (number 10; it stacks 4x stamina cost with 100x POW):

```
uses = 1
if (elixir != 10 and random < level / 100)  uses = 2
```

Today, at level 100, the Red Heart Elixir is doubled too.

**What a second use does.** Only some elixirs can stack, so even a fixed chance changes only these:

| Elixirs | Second use |
| --- | --- |
| 3 (amber per stamina), 5 (adjacent hits), 6 (double amber), 7 (Shadow Strikes), 10 (Red Heart) | adds up |
| 0, 2, 4, 9 | sets the same effect to "on" again: no gain |
| 1 (shows the hole), 8 (Nova Blast), 11 (no label) | the memorized use is not handled at all, not even the first |

**Where.** `ActorEvents_713`, `_event_7`, the loop over `Spelunk[48]`; Spelunking shop upgrade 58.

## Hide Icons: stops active kills from counting, not the Militia (1.27a)

**What it does.** The option sets `OptionsListAccount[675]`, and the check "is the kingdom on" is false while it is set.

| | While Hide Icons is on |
| --- | --- |
| Active kills (Solo Militia Status) | **not counted**. The kill code asks that check first. They are lost, not saved up |
| Militia units | go on. Their time adds up on every character, and is paid out with the map open, with no such check |
| Resources and outpost EXP | go on, the same way as the Militia |

**The fix.** In the kill code, ask for the class only:

```
CharacterClass == 16      in place of      KingdomEnabled == 1
```

**Until then.** Turn Hide Icons off while clearing a map by hand.

**Where.** `ActorEvents_124`, `KilledMonsterType`; `RoyalG`, `KingdomEnabled`; `ActorEvents_201`, `_customEvent_CollectAll`.

## Orion's Megafeathers: clicking a locked one selects the newest one owned (1.27a)

**What it does.** The click works out which of the 10 places was hit, then limits it to what is owned:

```
selected = min(9, min(owned - 1, place clicked))
```

A feather that is owned shows its own text. A place beyond the last one owned shows the newest. So yes, it happens only while some are missing; with all 10, each shows its own.

**The fix.** Ignore a locked place, or select it and say it is locked:

```
if (place clicked <= min(9, owned - 1))  selected = place clicked
```

**Where.** `ActorEvents_670`, `_event_2`, under `MenuType2 == 64`; owned is `OptionsListAccount[262]`.

## Grey Hardhat: only levels 50 and 150 change anything (1.27a)

**What the game says.** "When a '2x Statue Drop' occurs, it comes with an additional +{% Statues." 1% a level, to level 200.

**What it does.**

```
statues = round(2 + Double Aint Enough + level / 100)
```

The legend talent adds whole statues (1 a level), so it does not move the steps:

| Level | Added, as shown | Statues added |
| --- | --- | --- |
| 1 to 49 | 1% to 49% | 0 |
| 50 to 149 | 50% to 149% | 1 |
| 150 to 200 | 150% to 200% | 2 |

Level 200 adds nothing over 150.

**The redesign.** Keep the cost and the text, and make the part under one statue a chance:

```
statues = floor(2 + Double Aint Enough + level / 100 + random)
```

Every level is then 1% more. Level 30 gives a third statue 30% of the time, level 130 gives one more always and a second 30% of the time, and level 200 gives two always. The average is exactly the text's figure.

**Where.** `ActorEvents_44`, `init`, the drop of `EquipmentStatues`; Spelunking shop upgrade 48.

## Poppy, Bonus Catching: with many shiny catches waiting, only five levels count (1.27a)

**What it does.** The upgrade's bonus is `700 * level / (40 + level)` percent, and it adds slots to a shiny catch:

```
base  = 1 + sqrt(shiny catches waiting) + random        kept between 2 and 7
slots = round(min(12, base + bonus / 100))
```

With 36 or more waiting, `base` is exactly 7. The random part is gone, and only the rounding is left:

| Bonus needed | Reached at level | Slots |
| --- | --- | --- |
| 50% | 4 | 8 |
| 150% | 11 | 9 |
| 250% | 23 | 10 |
| 350% | 40 | 11 |
| 450% | 72 | 12, the most |

So 450% is enough, as reported. With fewer than 25 waiting, `base` keeps its random part, and the bonus already works as a true chance.

**The fix.** Roll the last part after the limit of 7:

```
slots = min(12, floor(base + bonus / 100 + random))
```

At 7 slots, 30% is then a 30% chance of an eighth, and the twelfth is certain from 500% (level 100). The average for small catches stays the same.

**Where.** `ActorEvents_670`, `_customEvent_OwlStuffz`, branch "e"; `Owlz`, row 22; level in `OptionsListAccount[298]`.

## Royal Marble: the odds shown are always World 1's (1.27a)

**What it does.** The base odds depend on the world, counted from 0:

```
1 in (1000 + 300 * world^2)
```

The drop uses the map the player is on. The text is always worked out for world 0:

| World | Base odds | At level 1, no other bonus |
| --- | --- | --- |
| 1 | 1 in 1,000 | 1 in 990, the one shown |
| 2 | 1 in 1,300 | 1 in 1,287 |
| 3 | 1 in 2,200 | 1 in 2,178 |
| 4 | 1 in 3,700 | 1 in 3,663 |
| 5 | 1 in 5,800 | 1 in 5,743 |
| 6 | 1 in 8,500 | 1 in 8,416 |
| 7 | 1 in 11,800 | 1 in 11,683 |

The drop is also multiplied by `100 - marbles counted`, never below 1, so the first 99 are far more likely than the text says. When that count starts again was not read.

**The fix.** In the text:

```
CommaNotation(1 / MarbleDrop(floor(CurrentMap / 50)))
```

**Where.** `ActorEvents_741`, `_event_13`, upgrade 41; the drop is `MonsterKill` in `ActorEvents_124`.

## Tower Defense: a wave cannot be disqualified, and Slow Roast stops at 14,400 seconds (1.27a)

**The 9,999 seconds.** Waves 10, 20, 30 and so on start with a countdown of 9999. It decides only when the next wave comes:

| Time on the wave | What happens |
| --- | --- |
| cleared within the first 9,000 s | the countdown jumps to 20 seconds |
| cleared later | no jump: the rest runs down, up to 999 seconds, unless the skip button is used |
| not cleared at 10,000 s | the next wave starts on top of it |

The best wave is saved whenever no monsters are left, whatever the time. After 10,000 seconds the wave number has already gone up, so both waves must be cleared, and the higher one is then saved. Nothing is lost for being slow. The other waves have 6 to 25 seconds, and 120 or more from wave 200.

**Slow Roast Wiz.** It adds its percent for each second on a counter:

```
start of a wave    counter = -10
each second        counter = min(14400, counter + 1)
damage             * (1 + level * counter / 100)      nothing while below 0
```

It stops growing at 14,400 seconds, 4 hours. At level 5 that is 721x.

**How they fit together.** The next wave sets the counter back, and no wave lasts longer than about 10,000 seconds. So without the Menagerie the counter ends near 9,990, and 14,400 is never reached.

**The Menagerie.** Each level lifts the counter to at least 600 seconds from the start of each wave, with the same limit of 14,400. Level 24 is therefore the last one that helps: Slow Roast is then at its maximum from the first second. Nothing in the formula of the boost stops at 24.

**The fix**, if any is wanted: stop the Menagerie boost at level 24. For the late clear, leave out `countdown > 999` in the jump to 20 seconds and use "is a tenth wave and the countdown is above 20".

**Where.** `ActorEvents_340`, `_event_1sec` and `_event_4`, counters `_GenINFO[13]` and `[85]`; `WorshipStuff`, `NextWaveCountdown`; `TowerStats`; Menagerie boost 15.

## Coins: a digit is left behind when the inventory closes (1.27a)

**What it does.** Each digit of the money at the bottom of the inventory is a picture of its own. Closing the inventory does not remove the pictures that are on the screen. It works out the digits of the money **as it is now** and removes that many.

If the money changed since the last redraw, the two do not match. With 12 of a coin on the screen and 9 now, one digit is removed and the "1" stays.

Opening the inventory again draws new digits over the list. If the same place is filled again, the game loses hold of the old picture. Then only a map change clears it.

**The fix.** On closing, remove every digit marked as shown, as the redraw already does:

```
for i in 0 .. MoneyNumbers.length - 1
    if (MoneyNumbersON[i] == 1)  { removeImage(MoneyNumbers[i]);  MoneyNumbersON[i] = 0 }
```

**Not covered.** Only the inventory's coins were read. Other screens that draw coins may have the same fault.

**Where.** `ActorEvents_29`, `_event_INVENTORY`: the closing part, against the part under `_MoneyOwned2 != Money`.

## Gallery multiplier: the total is taken before it is corrected (1.27a)

**What it does.** Trophy and Nametag bonuses are added up once and kept. The first adding up can happen before the bubbles are worked out, and Codfrey (Codfrey Rulz Ok, up to 20%) is then counted as 0. The game knows this and corrects it, once, in the wrong order. After the first map loads:

```
0.2 s   take the bonuses from the Gallery            uses the early figures
0.4 s   take the bonuses from the Gallery            still the early figures
        add up Trophies and Nametags again           now right, but nobody takes them
```

The next map takes the right figures. So does changing equipment or an obol. It happens after opening the game and after a cloud save, because both start from an empty list.

Codfrey is the part the code shows to be missing. The Lab chip (10%) is worked out separately and could be missing in the same way.

What is wrong until then is the percentage bonuses. STR, AGI, WIS, LUK, Defence and Weapon Power are read from the corrected list directly.

**The fix.** Take the bonuses once more after adding up:

```
InitializeTrophyBonuses(-1);  InitializeNametagBonuses(-1);  InitializeCapeBonuses(-1)
TotalStats("calcEtcBonuses")          <- add this line
```

**Until then.** Change map once, or take off and put back any item.

**Where.** `Design_23_23_EveryScene`, `init`, the 400 ms step under `NONdummies[69] == 0`; `Gallery`, `GalleryBonusMulti`.

## Farmer Joe: he spends the bar only when the game catches up on time away (1.27a)

**What it does.** The bar is filled in two places, and Joe is in one of them:

| | Fills the bar | Joe spends it |
| --- | --- | --- |
| while playing, every 5 seconds | yes | **no** |
| in the Equinox Valley, ten times a second | yes | **no** |
| catching up on time away, more than 10 seconds | yes | yes |

The catching up runs after a login (a cloud save goes back through it) and when the game window has been asleep for 2 minutes. A map change alone does not run it, because the clock it compares with is kept up to date every second.

**Second effect.** The bar is limited to one full bar before Joe looks at it, and he spends it once. Any time away, however long, gives at most one level.

**The fix.** Move Joe's block into a function and call it after each of the three:

```
function joeSpends()
    if (ArmoryUpgBonus(76) >= 1 and bar >= BarFillReq and level[chosen] < UpgMaxLV(chosen))
        bar = 0;  level[chosen] += 1
```

This version also keeps the bar when the chosen upgrade is at its maximum, the fault described in Part 6. For time away, add the whole gain first and call it in a loop, taking `BarFillReq` off the bar each time.

**Where.** `AFKcode`, branch `Sailing`; the 5-second step in `ActorEvents_577`, `init`; the Equinox Valley in `SceneEvents_114`.

## Meritocracy and the World 2 ballot: the game's clock has no daylight saving time (1.27a)

**What it does.** The game compares a week number made from server time, which is UTC:

```
World 2 ballot   floor((time + 197860) / 604800)
Meritocracy      floor((time + 543460) / 604800)
```

| | Changes at | Pacific, winter | Pacific, summer |
| --- | --- | --- | --- |
| World 2 ballot | Monday 17:02:20 UTC | 9:02 | 10:02 |
| Meritocracy | Thursday 17:02:20 UTC | 9:02 | 10:02 |

These are the same moment all year, so in summer the clock on the wall shows an hour later. At that moment the game clears the player's vote and lets them vote again.

**What the server decides.** The bonuses on the ballot and the vote shares come from the server (`voteCategories`, `votePercent`, `voteCat2`, `votePercent2`); the game only reads them. When the server changes them is not in the game's files. Most likely it runs at 9:00 Pacific time, which moves with daylight saving, so in summer it is about an hour ahead of the game.

**The fix.** Both sides must use one clock. The simplest is on the server: run its job at 17:00 UTC all year. In the game, the other way is to have the server send the time of the next change, and compare with that in place of the two fixed numbers. Which one is right needs the server job's time zone, for example in Firebase.

**Where.** `ActorEvents_670`, `init`, `_GenINFO[37]` and `[239]`; the weeks are kept in `OptionsListAccount[309]` and `[451]`.

## Menagerie, Copper Ore sample: rounded up to the next power of ten (1.27a)

**What it does.** The mission asks for 10^10, then 10^12, 10^14 and so on. The sample is turned into a power of ten and rounded **up**:

```
progress = ceil(log10(sample))        done when progress >= 10
```

A sample just over 1 billion counts as 10 billion. "You have" shows the rounded figure too, up to 10 times the real one.

**Why it rounds.** The game's `getLOG` divides by 2.30259, a little too much, so exactly 10^10 comes out as 9.99998. Rounding up hides that.

**The fix.** No rounding, and an exact logarithm:

```
progress = Math.log10(max(1, sample))
```

"You have" then shows the real sample.

**Where.** `MenagerieStuff`, `MissionProg`, mission 20; the text in `ActorEvents_786`.

## The Button and the Menagerie: only the first Copper Ore in the printer is read (1.27a)

**What it does.** Both use `Printer.indexOf("Copper")`, the first match in a list that runs character by character. A larger sample on a later character, or in a later slot, is not seen. The extra sample slots (the sixth and up) are kept in another list, `PrinterXtra`, and are never read.

The Button compares the exact number; the rounding above is only the Menagerie's.

**The fix.** One function for both:

```
function bestSample(item)
    best = 0
    for (i = 5; i + 1 < Printer.length; i += 2)
        if (Printer[i] == item)  best = max(best, Printer[i + 1])
    for (i = 0; i + 1 < PrinterXtra.length; i += 2)
        if (PrinterXtra[i] == item)  best = max(best, PrinterXtra[i + 1])
    return best
```

A shorter way: `OptionsListAccount[212]` already holds the largest Copper Ore sample ever taken, for the Tome. It would also count samples since deleted.

**Until then.** Put the best Copper Ore sample on the first character that has one, in their first five slots.

**Where.** `Minehead`, `Button_uHave`, task 22; `MenagerieStuff`, `MissionProg`, mission 20.

---

# Does the wiki note the mismatch?

The generated notes come from `core/bonuses/text_effect.py`. Its checks were not run or changed for this work. It compares which stats a bonus reaches, vault and armory reads, artifact limits and god scales; the kinds below marked "new kind" are not among them.

| Item | Can a generated note cover it? |
| --- | --- |
| The four true multipliers, Sailing EXP | which skills a bonus reaches: yes. The limit of 1 on Sailing: new kind, a multiplier lost in `min(1, ...)` |
| Doublethink Memory | new kind: a chance that reaches its effect only through `floor(1 + chance)`. The same as Parchment Doubleprint in Part 7 |
| Grey Hardhat, Bonus Catching | new kind: a percentage that reaches its effect only through `round` |
| Royal Marble | new kind: a figure always worked out for World 1. The odds of each world are already read by the bot |
| Solo Militia Status under Hide Icons, Rift Hivemind+, Farmer Joe | no: the text is right, and the game skips the bonus in one case. A hand-written line on the page's notes |

The other items have no text that states a value the code contradicts.
