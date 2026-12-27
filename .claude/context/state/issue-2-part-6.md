# Issue 2, Part 6: what the game's code does

One write-up per item of [issue 2](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2), Part 6. Build read: 1.27a, unless a line names another. One item (the menu opened during a Killroy) is not settled by the code; each says what was read and what would settle it. Whether the wiki notes each mismatch is in the table at the end.

## Amber Supply Swap: double amber is cut 20x, which the text does not say (1.27a)

**What the game says.** "Amber is worth 15x more but now drops 10x less often".

**What it does.** With `U` the upgrade's level (0 or 1), 15x value and 10x fewer drops are right. The double drop has its own divisor:

```
AmberGain          x (1 + 14*U)                                        = 15x
AmberDropChance    = min(0.8, 1/(1 + 9*U) * (upgrade 7 + upgrade 52)/100)     10x less
AmberDropChance2nd = 1/(1 + 19*U) * (5 + upgrade 42 + active elixir 6)/100    20x less
```

The second amber is rolled only when the first one drops, so double amber becomes 200x rarer per object.

**The fix.** Take `1/(1+19*U)` out of `AmberDropChance2nd`, or say it in the description.

**Where.** `Spelunk`, branches `AmberGain`, `AmberDropChance`, `AmberDropChance2nd`; upgrade 67.

## Cell Metabolism: applied every 100 levels, shown every 10 (1.27a)

**What the game says.** "Boost the DMG of all cells by +{% for every 10 combined LVs of all Cells! Total bonus: +$% all Cell DMG".

**What it does.** The screen's total and the damage use different divisors:

```
screen total   U32 * floor(CellLV_tot / 10)
CellDMG        1 + U32 * floor(CellLV_tot / 100) / 100
```

The damage gained is about a tenth of the total shown, and is 0 below 100 combined levels. The same since 1.22.

**The fix.** Divide by 10 in `CellDMG`.

**Where.** `JellyOperation`, branch `CellDMG`; upgrade 32.

**Possible second effect.** `CurrencyMulti` reads Cell Dialysis (upgrade 33) as `(... + U33*CellLV_tot + 11)/100`: 11% is added whether or not the upgrade is owned. It looks like a leftover.

## Spirit Offering: its branch can never be reached (1.27a)

**What the game says.** Spirit Offering is an item for World 6 time candies, listed among the Spelunking hauls.

**What it does.** After the misc drop roll succeeds, one chain picks the item:

```
.6  > random ? "c"  Snail Mail
.04 > random ? "d"  Blinding Lantern
999 > random ? "e"  Sigil Syrup
             : "f"  Spirit Offering
```

`random` is below 1, so `999 > random` is always true and "f" is never chosen. The shares are 60%, 1.6%, 38.4% and 0%. The code that pays out "f" exists and works. Strange Gold Piece is not in this chain: it has a roll of its own (`GoldPieceDropChance`), which is why it drops. The same since 1.19.

**The fix.** Replace 999 with a real chance; the rest falls to Spirit Offering. `.999`, for example, would make it 0.04% of misc drops.

**Where.** `ActorEvents_713`, `_event_4`, the misc drop.

**Possible second effect.** On a Prisma drop the run counter is set as `GenINFO[89] = GenINFO[88] + 1`, where `GenINFO[89] + 1` looks intended.

## Spelunking floor with no hole: two causes reproduced, with fixes (1.27a)

This replaces the two earlier answers ("not settled"). The game's own floor code was run offline, with stand-ins for pictures, account bonuses and the other objects on the map. Which cause players meet, and how often, is not confirmed in live play.

On screen both look the same: tiles, no rocks, no exit arrow, and Auto stepping down to the Hammer because it finds nothing to hit. Five player screenshots (depths 47 to 185, five caves) show this and fit either cause.

### Cause 1: the old floor is cleared after the new one is built

Descending queues two separate timers:

| After descending | Timer |
| --- | --- |
| 876 ms | remove every rock in `GenINFO[47]` |
| 930 ms | build the new floor into `GenINFO[47]` and mark the hole |

If the first runs after the second, it removes the new floor's rocks. The hole is a mark on one of those rocks, so it goes too. A clear that is 60 ms late does this every time; 50 ms never does.

**What can make it late.** The engine's timer loop walks the list by index, once every 10 ms:

```
for (n = 0; n < tasks.length; ) { run tasks[n]; if (done) { remove it; n-- }  n++ }
```

When a timer recycles its own object, `recycleActor` also removes that object's other timers. Those earlier in the list shift everything down, so the timers next in line are skipped for that step. If the skip ends on the 876 ms timer, that one loses 10 ms and the 930 ms one does not. Six of those break the floor.

**The likely trigger is loot on the map behind the window.** A drop holds several long timers from the moment it appears (auto-loot every 700 ms, movement, despawn). When picked up, it queues its own recycling 670 ms later. Drops that land together are auto-looted in the same step, so a pile picked up as the player descends puts a row of these just ahead of the 876 ms timer.

Simulated, with 8 earlier timers on each drop and the pile picked up at the moment of descending:

| Pile | Latest clear | Stuck floors |
| --- | --- | --- |
| up to 80 drops | 40 ms | 0 |
| 60 to 120 | 50 ms | 0 in 3,407 |
| 100 to 200 | 60 ms | 46 in 4,690 (1%) |
| 200 to 400 | 70 ms | 159 in 3,215 (5%) |

With 7 earlier timers, 100 to 200 drops gave 393 in 4,080 (10%). Pick-ups spread over 200 ms or more hardly delayed it. Other short-lived objects could do the same.

**The fix.** Drop the 876 ms timer and remove the old rocks at the start of the 930 ms one:

```
after 930 ms:
    remove every old rock
    depth = depth + 1
    build the new floor
```

**The fix in the engine.** Walk over a copy of the list and pass over timers that are no longer in it. This took the delay to 0 for piles of 100 to 200. The loop can delay any timer in the game, so it is worth fixing as well.

### Cause 2: the exit is placed but never switched on

When the marked rock breaks, the game does this in order:

```
rock type = -1, rock HP = 1        it is now the exit
place the exit picture
GenINFO[73] = 1                    the exit now works
```

An error while the picture is placed skips the last line. The rock is no longer a rock, so it is never tried again. This was made to happen by forcing an error there; nothing was found that would normally cause one.

**The fix.** Set `GenINFO[73] = 1` and `GenINFO[74] = 12` first, before the rock is changed.

### Tested with the fixes

| Test | Original | Fixed |
| --- | --- | --- |
| Random timers made late | 259 stuck in 10,463 floors | 0 in 9,260 |
| Many timers made late | 2,120 stuck in 6,708 floors | 0 in 7,748 |
| Piles of 100 to 200 drops | 46 stuck in 4,690 floors | 0 in 1,523 |
| Error forced while the exit is placed | 2,665 stuck from 3,011 errors | 0 from 1,743 errors |
| Normal play, nothing forced | 0 stuck in about 68,000 floors | 0 in about 107,000 |

The error row was run with both fixes, the others mostly with the fix for cause 1 alone (not the engine fix). About 7,000 floors of normal play with both were also clean.

### What was ruled out

- **Auto:** no sign that it causes this. It clears many more floors, so it meets the fault more often.
- **Elixirs:** the screenshots share no equipped elixir, and no elixir code was found that could do it.
- **Lag:** the game runs in fixed 10 ms steps, so slow frames do not change the order.
- **The hole not being marked:** at least one rock is always marked.

### What players can tell us

1. Was the character on a map with a lot of loot dropping and auto-loot on? Stuck floors in town, with nothing dropping, would rule loot out.
2. Did the floor arrive empty (cause 1), or were its rocks broken first (cause 2)? A recording of the descent settles it.

**Where.** `ActorEvents_713`: `_customEvent_SpelunkStuff`, "p" (the 876 ms timer); `_customEvent_SpelunkStuff2`, "e" (the 930 ms timer); `_event_4` (the marked rock becoming the exit). `com.stencyl.Engine`: `update` (the timer loop) and `recycleActor`. `ActorEvents_44`: `init`, `_event_autoloot` (drops).

## Quickpay Fee: it reads Sasaphrax Saffron's level (1.27a)

**What the game says.** "When a sushi is created, it instantly generates { minutes worth of Bucks based on its tier!"

**What it does.**

```
NewSushiInstaMoney = round(UpgradeQTY(22) / 60)
SaffronHRS         = round(1 + UpgradeQTY(22))
```

22 is Sasaphrax Saffron, which reads its own index and is correct. Quickpay Fee is 35, and nothing in the code reads 35, so its levels do nothing.

Saffron stops at level 23, so `round(23/60)` is 0 and no Bucks are paid. Only with the upgrade doubled, at a bonus of 30 or more, does it round up to 1, a whole hour. The same since 1.19.

**The fix.** `UpgradeQTY(35) / 60`, without `round`: with it, anything under 30 minutes still pays nothing.

**Where.** `SushiStuff`, branch `NewSushiInstaMoney`.

## Fancy Facet: a hundredth of what it says (1.27a)

**What the game says.** "All your Exalted Stamps give a 0.01x higher bonus than before".

**What it does.** `StampDoubler` is a percentage, and the facet's 1 is divided by 100 before it is added to it:

```
StampDoubler = 100 + (... + Legend talent 36 + (Sushi bonus 17 + Jelly bonus 50 / 100))
applied as     1 + StampDoubler / 100
```

The facet adds 0.01 to the percentage, which is 0.0001x. Being added to the other exalted stamp bonuses is not the problem: +1 on that percentage would be exactly the 0.01x the text promises.

**The fix.** Drop the inner `/100`. The Prisma counterpart (jelly bonus 36) is written correctly.

**Where.** `Windwalker`, branch `StampDoubler`; jelly bonus 50.

## Mining AFK Gains (Resource Fund, Mashed Plush): applied, then squeezed on seven maps (1.27a)

**What the game says.** On the newer maps: "Your usual AFK Gains Rate of X% scales differently in this area".

**What it does.** Both bonuses are in the ordinary Mining AFK sum, so they are applied:

```
S = (0.5 + (... + Resource Fund + Daily Gifts + ...)/100) * AFKgainzzALLmulti
```

On maps 3, 25, 33, 34, 35, 44 and 45 (Firespark Gulch, Astronomer Passageway, Dwarven Upper Village, Dwarven Lower Village, Crimsondrop Cave, Glistening Gallows, Blunder Mountain Core), once `S` is above 1 the rate becomes `1 + (S - 1)^0.2`:

| Usual rate | Rate on those maps |
| --- | --- |
| 300% | 214.9% |
| 310% | 216.0% |
| 400% | 224.6% |

At a usual 300%, 10% more Mining AFK Gains adds 1.1%, and 100% more adds 9.7%. The two bonuses are treated like every other AFK source.

**The fix.** None if the squeeze is meant to cover them, and the map's own text suggests it is. If these two are meant to stand apart, take them out of `S` and add them after the squeeze.

**Where.** `AFKgainrates`, branch `Mining`; `AFK_Hardmode`.

## Fountain Desire Multi: square-rooted for four currencies, and applied when not desired (1.27a)

**What the game says.** Desired currencies are "worth }x more when collected". For Moolah, Shilling, Greane and Oldmoney the unlock text says a stack only gets the root of the *Total Currency Multi*; it says nothing of Desire.

**What it does.** For those four (`t >= 6`), the desired and the not desired branch hold the same line:

```
(DesireMulti * BaseValue * CurrencyALLmulti)^0.5 * LuckyCoin * Duck
```

So the Desire Multi is rooted, the base value is rooted too, and a currency that is not desired still gets the rooted Desire Multi. The first six currencies are right: full Desire Multi, only when desired.

**The fix.** For `t >= 6`:

```
desired       DesireMulti * BaseValue * CurrencyALLmulti^0.5 * LuckyCoin * Duck
not desired                 BaseValue * CurrencyALLmulti^0.5 * LuckyCoin * Duck
```

The text gives the base value in full. If its root is intended, keep it under the root and move only the Desire Multi out.

**Where.** `Holes2`, branch `Fount_CurrencyTotValue`.

## "All caverns" bonuses: which resources each one reaches (1.27a)

**What it does.**

| Bonus | Text | Well | Harp | Jar | Fountain |
| --- | --- | --- | --- | --- | --- |
| Cavern Resource Stamp | "+{% more Resources from all Caverns" | yes | yes | yes | **no** |
| Gambit bonus 3 | "+{% Resources from Caverns" | yes | yes | **no** | **no** |
| Cavernicus (the Cove) | "Earn }x more resources from all caverns" | yes | yes | yes | yes |
| Infinite Resources (the Lamp) | names all four, with a smaller bonus for Jar and Fountain | yes | yes | a quarter | a quarter |
| Resource Boost (gem shop) | names The Well and The Harp | yes | yes | no | no |

The last two do what their text says. The stamp and the Gambit bonus do not. None of the five touches the Fountain's marbles or ducks, or the skilling caverns.

**Fountain Speed (Arcade).** Only the coin bar reads it:

```
FountainBar_Speed(t) = t == 0 ? (1 + Fountain upgrade/100) * (1 + ArcadeBonus(68)/100) : 1
```

Marble (36,000 s) and Rubber Ducky (90,000 s) always fill at speed 1.

**The fix.** Add `StampBonusOfTypeX("CavernRes")` to `Fount_CurrencyALLmulti`, and `GambitBonuses(3)` to `JarRupieValue` and `Fount_CurrencyALLmulti`. For the bars, multiply by `1 + ArcadeBonus(68)/100` for every `t`.

**Where.** `Holes`: `BucketFillRate`, `HarpNoteProduced`, `JarRupieValue`; `Holes2`: `Fount_CurrencyALLmulti`, `FountainBar_Speed`.

## Fountain bar: yes, it grows for ever past one fill a pass (1.27a)

**What it does.** Each pass adds the income, then empties the bar **once**:

```
if (bar >= REQ) { bar -= REQ; make one coin }
```

A pass runs every 200 ms in the caverns and every 5 s elsewhere, so the most is 5 coins a second in the caverns and 1 coin per 5 s elsewhere. A coin needs 7200, so the bar grows without end once:

- at the Fountain, Speed x (1 + active multi) is above 36,000;
- elsewhere in the caverns, Speed is above 36,000;
- on any other map, Speed is above 1,440.

The excess is kept, not lost: it is paid out one coin a pass if the income falls.

**The fix.** A 100 ms tick only doubles the limit. Take every full bar in one pass:

```
n = floor(bar / REQ);  bar -= n * REQ;  make n coins
```

Draw coins up to the free spaces, and pay the rest straight into the currency. Marble and Rubber Ducky use the same single `if`.

**Where.** `ActorEvents_670`, `_event_12`.

## Cape Vine: fixed in 1.26

1.25 still adds each cape's stat on top of the hat bonus (`PremHatBonTOT[stat] + CapevineBonusMulti * ...`). 1.26, 1.27 and 1.27a add it to `CapeVineBonTOT[stat]`. The first build with the fix is 1.26.

## Specializational: counted only while one quest is active (1.27a)

**What the game says.** "Choose a subclass for two of your characters".

**What it does.** The class choice counts it only during Speccius' second quest:

```
0 == QuestComplete.Speccius2 && Reg_ach_add_status(82, 1)
```

`QuestComplete` is -1 before the quest is taken, 0 while it is active, 1 when it is done. That line is the same in every build. What changed is Speccius' map, in 1.09 (17 March 2026):

```
up to 1.08   0 == Speccius2 && (right class ? open the class menu : ...)
from 1.09    right class ? open the class menu : (0 == Speccius2 && ...)
```

Before, the menu opened only while the quest was active, so every choice counted. Since 1.09 it opens at any time, and a choice made before taking the quest, or after finishing it, is not counted.

**The fix.** Count the achievement whenever a subclass is chosen, without looking at the quest. For players already affected, count the characters that have a subclass at login, as two older one-time updates did.

**A way round it.** Take Speccius' second quest, then choose the subclass while it is active.

**Where.** The class choice in the class menu's click handler; `_event_CLASSADVANCE` of Speccius' map.

## The New Sheriff: the recipes are dropped on the floor once (1.27a)

**What the game says.** Cowbo Jones gives the token recipes when the quest starts ("Here's the token recipes.").

**What it does.** Accepting the quest unlocks nothing. It drops six recipe items, once, for each recipe not yet known:

```
for s in 0..5:  if AnvilCraftStatus[1][index] == -1:  drop "SmithingRecipes2" (index)
```

Each must be picked up and then used from the inventory. The quest never drops them again on that character, so a recipe is lost when:

- **the loot filter removes it.** Every dropped recipe of a world shares one item (`SmithingRecipes2`). If that item is filtered, the quest's recipes are deleted 300 ms after they drop, before auto loot runs at 500 ms;
- **the inventory is full** and the map is left, or the game is closed, before they are picked up. Each needs a slot of its own;
- they lie on the floor for 60 minutes.

**The fix.** Unlock the recipes directly when the quest starts (`AnvilCraftStatus[1][index] = max(0, ...)`), or keep them out of the loot filter and drop the missing ones again while the quest is active. Scripticus, Hamish and Picnic Stowaway hand out recipes the same way.

**A way round it.** The anvil's recipes are shared by the account. Take the quest on a character that has not had it, with the recipe item unfiltered and free slots: whatever is still locked drops again.

**Where.** `QuestStarted("Cowbo_Jones", 59)`; the drop's loot filter check.

## Tower Defense: the wave's HP counter loses precision (1.27a)

**What it does.** `GenINFO[53]` holds the HP of the wave not spawned yet. The whole wave is added at once, then each enemy is taken off as it spawns:

```
wave starts    [53] = round([53] + round(count * enemyHP))
enemy spawns   [53] = round([53] - enemyHP)
boss wave ends only when   [53] + HP of living enemies <= 0
```

Above 9,007,199,254,740,992 (2^53) the game's numbers cannot hold every whole number, so each step rounds and the sum no longer comes back to 0. A leftover above 0 with no enemy alive means the test never passes. A leftover below 0 passes, which is why it does not happen every time.

Boss waves (every 10th) are the ones that stick: their countdown is held until the HP reaches 0, where the others move on by time. The counter is reset only when a game starts, so a leftover carries over from wave to wave.

Clash of Cans replayed with the same arithmetic, from wave 1:

| Wave | Wave HP | Left with no enemies |
| --- | --- | --- |
| 200 and below | under 2^53 | 0 |
| 210 | 1.08e16 | 2 |
| 230 | 2.03e17 | 48 |
| 250 | 1.22e18 | 800 |

The exact leftover depends on the waves before it, so another run can show 3 or 486.

**The fix.** When the whole wave has spawned and no enemy is alive, set `GenINFO[53] = 0`; or end the wave on "nothing left to spawn and nobody alive" instead of on HP.

**Where.** `ActorEvents_340`: `_event_1sec` (wave start), `_customEvent_WorshipStuff` (spawn), and the drawing code that tests the end of a boss wave.

## 1000 Hours Played: it does reach every character, but adds to a sum (1.27a)

**What the game says.** "+{% Gaming EXP gain for all characters!"

**What it does.** `GamingExpPCT` reads the talent with `getbonus2(1, 176, -1)`, which takes the highest level of it on any character. The character playing does not matter, so the reported bug is not in the code. The same in every build from 1.00.

What can make it look so: it is one term of a single sum, with the Gaming EXP stamp, meal, vial, Merit Shop, Rift, guild and vault bonuses. On an account where that sum is already large, the talent changes little. In the same sum, talent 104 (Tempestuous Emotions) is read from the character playing only, so the total does differ between characters.

**The fix.** None needed. If a character still shows no change, a screenshot of its Gaming EXP before and after changing the talent on the Divine Knight would show what else is at work.

**Where.** `GamingStatType`, branch `GamingExpPCT`.

## Essence Transferral: the crash was fixed in 1.26

**What it does.** Up to 1.25 the search for the lowest Lab level started at 999:

```
lowest = 999;  target = "Null"
for each player:  if LabLv < lowest:  lowest = LabLv, target = player
PlayerDATABASE[target].Exp0 ...
```

With everyone at 999 or more nobody is chosen, the target stays `"Null"`, and reading a player that does not exist crashes the game.

**The fix.** Already in 1.26, 1.27 and 1.27a: the search starts at 9,999,999. A safer form also skips the transfer when no target was found.

**Where.** Talent 537, in the code that gives out skill EXP.

## Purity Rank: the box leaves out three of its bonuses (1.27a)

**What the game says.** The ? box lists one: "Regal Intervention spawns +10 Regal Mobs when triggered."

**What it does.** A purified outpost (`isMapPurified`, 1 once its Purity rank is 1) gets:

1. **Collection Rate x (1 + (200 + Armory upgrade 1's bonus)/100)**: 3x with no levels in that upgrade (`OutpostResourceRate`).
2. **3x EXP an hr on every bar of the outpost** (`BarExpRate`).
3. **+10 mobs on Regal Intervention** (`RI_mobs`), the one listed.
4. **It counts as a purified outpost** for Armory upgrade 51, whose bonus grows with the number of them.

The box's code works out `OutpostPurifyBonus`, the first bonus, and then throws the value away.

**The fix.** Build the box's text from all four lines, using the value it already works out.

**Possible second effect.** Armory upgrade 1 says it raises the bonus "instead of the standard 2x bonus". The standard in the code is 3x (200% more). Either the text or the 200 is wrong.

**Where.** The Royal Armory screen's ? box, for upgrade 75; `RoyalG`: `OutpostResourceRate`, `BarExpRate`, `isMapPurified`.

## World 1 Royal Statue: multiplied before the damage caps (1.27a)

**What the game says.** "}x TOTAL DAMAGE": 3x at level 1, with +0.15x a level.

**What it does.** The factor goes into the third part of the damage (`DamageDealtLIST[2]`) before that part's soft caps:

```
D2 *= 1 + StatueBon(0)/100
D2 > 100    100 + (D2 - 100)^.86
D2 > 2e7    2e7  * (D2/2e7)^.8
D2 > 5e8    5e8  * (D2/5e8)^.6
D2 > 2e9    2e9  * (D2/2e9)^.45
D2 > 15e9   15e9 * (D2/15e9)^.36
D2 > 6e10   6e10 * (D2/6e10)^.28
```

What a 3x statue is really worth:

| `D2` before the caps | Real multiplier |
| --- | --- |
| 1e3 | 2.35x |
| 1e6 | 2.57x |
| 1e9 | 2.13x |
| 1e12 to 1e15 | 1.23x |
| 1e18 to 1e24 | 1.08x |
| 1e30 | 1.02x |

The other statues (drop rate, extra kills, class EXP) multiply after any cap and are true multipliers. The same since 1.22.

**The fix.** Move `(1 + StatueBon(0)/100)` to the line after the caps, where the companions and the Killroy damage bonus already are.

**Where.** `DamageDealed`; `RoyalG`, branch `StatueBon`.

## Farmer Joe: the bar is emptied before the level cap is checked (1.27a)

**What the game says.** "...spending full bars on the upgrade of your choice!"

**What it does.**

```
if (Farmer Joe owned && bar >= BarFillReq) {
    bar = 0
    if (level[chosen] < maxLevel[chosen])  level[chosen] += 1
}
```

On a maxed upgrade the bar is spent and nothing is gained. The button can only set another choice (`RoyalG[3][6]`), never clear it. The choice also starts at 0, the first Equinox upgrade, so with Joe owned and nothing chosen, bars go there, and are lost once it is maxed. The same since 1.22.

**The fix.** Put `bar = 0` inside the level check. Let a second click on the chosen upgrade clear it (store -1), start at -1, and skip the block at -1.

**Until then.** Choose an upgrade that is not maxed.

**Where.** The Equinox bar's tick (`Dream[0]`); the Equinox screen's button at x 785 to 933, y 147 to 191.

## Full Sneaking Auto Trash: it judges the charm that was replaced (1.27a)

**What the game says.** It trashes "everything with worse stats than the best version" you have.

**What it does.** A Pristine Charm or Symbol starts as an ordinary charm. The game picks the charm (`NjTrN`), then may replace it in the slot with a pristine (`NjTrP`) or a symbol (`NjSym`), and notes that in `NjaDN22`. The variable that holds the item's name (`NjaDT`) still says the ordinary charm.

```
ordinary auto trash   checks  -1 == NjaDN22     leaves pristines and symbols alone
full auto trash       does not, and compares NjaDT with what you own
```

So a pristine is trashed when you own the ordinary charm it replaced at the same level or higher, and a symbol, which is level 0, whenever you own that charm at all. The same since 1.07.

**The fix.** Add the same `-1 == NjaDN22` check to the full auto trash condition.

**Where.** `Ninja`, branch `GenerateItem`, the block for advanced option 12.

## Ender Pearl, and the other artifacts that differ from their text (1.27a)

**Ender Pearl.** Text: +1% Research AFK gains, "seventupled" at Verisimilitude, so 7%. Code: `min(6, tier)`, so 6%. **The fix:** a cap of 7. **Where:** `AFKgainrates`, branch `Research`.

All 41 artifacts were read. These also differ:

| Artifact | Text | Code | The fix |
| --- | --- | --- | --- |
| Emerald Relic | 1.30, 1.60, 1.90, 2.50, 3.20, 5.00x gold bars | +30, 60, 90, 90, 150, 150%, so 1.3, 1.6, 1.9, 1.9, 2.5, 2.5x; on every other treasure it is added to a +150% and gives only 1.12 to 1.6x | read the tier's own value, as a factor of its own |
| Ashen Urn | up to Lv 1600 at Verisimilitude | `200 + 200*(tier - 1)` = 1400 | 1600 at tier 7 |
| Arrowhead | 1.25 to 2.50x chance of rare chests | divided by 200, so half: 1.125, 1.25, 1.35, 1.45, 1.55, 1.75x, and added to the captain's bonus | divide by 100, as a factor of its own |
| Silver Ankh, Billcye Tri, Cloud Urn | each has its own chance of +1 box | the three chances are added into one roll for one box: past 100% the rest is lost | roll each one |
| Amberite | +6 more bubbles at Verisimilitude | bubbles a day are capped at 10 in all, so the last ones can be lost | raise the cap |
| Deathskull | Transcendent: 2 slots, 1 Featured, 1 World Class. Verisimilitude: 3 slots, 1 Featured, 2 World Class | slots stop at 2; the second slot becomes a Masterpiece (2x), not a Featured (1.5x) | slots up to 3; the grade counts as the text gives them |
| The Winz Lantern | all Winner Bonuses 1.25x bigger | +25% added to the other Winner Bonus sources, and Winner Bonuses 20, 22, 24 and 31 get no multiplier at all | a factor of its own, or the text as "+25%" |

**Possible second effect.** Dreamcatcher from tier 2 adds an unstated +1% to the same box roll as Silver Ankh.

## Menu opened during a Killroy: not settled by the code (1.27a)

**What was read.** Every use of the Killroy flag, the hit roll, the accuracy total, and what opening and closing Codex and Quick Ref write.

- A hit misses when a random 1 to 100 is above the hit chance. The chance comes from accuracy divided by the monster's defence: `95 * ratio - 42.5`, and 0 below a ratio of 0.5.
- The menus write their own page and drawing values. Closing Alchemy or Lab through Quick Ref also rebuilds the bonus totals, the same way entering a map does. No write to accuracy, defence or the hit chance was found.
- The Killroy flag is read nowhere in the menus' code, nor in accuracy or defence.

**One thing that would look like this.** An Arcane Cultist's form uses its own accuracy only while **more than 100 seconds** of the form are left:

```
form talent >= .1  &&  the form was active on entering the map  &&  seconds left > 100
```

For the last 100 seconds the form is still shown, but attacks use ordinary accuracy, and against a strong monster they start to miss. Wind Walker and Death Bringer have the same 100 second rule. Whether this is what players see is not proven.

**What would settle it.** A recording that shows the form's time left, the menu page opened, and the accuracy before and after; and whether it also happens outside a Killroy.

**Where.** `CreateDmgPixel` (the miss), `HitChancePCT`, `PlayerAccTot`, `TesseractArcanist`.

## Baby Boa: a sixth of Killroy's extra mobs land on an invisible platform (1.27a)

**What it does.** The map (19) has six platforms monsters can stand on. Platform 0, above the Darts game (x 309 to 543, y 56), is linked to the platform below it, but the link's position is **x = -30**, off the left edge of the map, so no rope or ladder is seen. The walking code goes to a ladder's x without checking the map's edge, so AUTO can climb there, off the screen. Three more Killroy maps have a hidden platform: Froggy Fields, Up Up Down Down and Sleepy Skyline ([Part 7](issue-2-part-7.md)).

Normal play does not use it: the map's 17 monsters are placed on platforms 1, 3 and 4. Killroy does. Each kill has a 60% chance to add a monster, on any platform at random:

```
platform = randomInt(0, NumberOfNodes - 1)        0 to 5
CreateMonster(Baby Boa, platform, random x)
```

A timer adds more the same way. So 1 in 6 of the added monsters appears on a platform the player cannot see, reached only from outside the screen.

**The fix.** Give the link a real position (a rope on the map), or skip platforms with no usable link when Killroy picks one. The smallest change is to pick from 1 to 5 on map 19.

**Where.** The scene code of map 19 (`SceneEvents_24`), `NodeNeighborConnectorX`; Killroy's `_event_01sec`.

---

# Does the wiki note the mismatch?

Read from the pages built for 1.27a: **no generated note covers any of these rows today.** The notes come from `core/bonuses/text_effect.py`, which judges set patterns in the bonus flow. None of its patterns matches these rows, and this work changes no code. What each would take:

| Item | Why no note is written | What would write one |
| --- | --- | --- |
| Ender Pearl | the cap is on the tier (`min(6, tier)`), and the artifact cap fact does not hold it (`main_cap`) | read that cap too; the existing "capped" note then says it |
| Quickpay Fee | "read nowhere" is judged for the vault only, and "read through another list" for the Armory only | the same two checks on the Sushi Station's upgrades |
| The Winz Lantern | "summed with others" is judged on `}x`; this text writes `1.25x` | judge a written multiplier whose reads are all one sum's terms |
| Fancy Facet | the text writes `0.01x`, with no mark to compare | the same, with the scale of the read |
| Cell Metabolism | the two divisors are in the screen and the rule, not in the flow; it is already on the developer question list | compare the screen's total with the rule's term |
| Amber Supply Swap | the second divisor is on another stat than the text names | list every stat that reads an upgrade its text does not name |
| World 1 Royal Statue | the flow gives the factor, not that a cap follows it | a "before a soft cap" mark on the damage stat's terms |
| Emerald Relic, Ashen Urn, Arrowhead, Deathskull, Amberite, the three box artifacts | the tier texts are free words; no repository reads the tier's applied value | a rules fact for each artifact's applied value by tier |
| Cavern Resource Stamp, Gambit bonus 3 | nothing says which stats "all caverns" means | a fixed list, as "All Stats" has, of the four cavern resources |
| Fountain Desire Multi | the text is the unlock's own words; the rule is in the currency's value | a rules fact for a currency's value |
| Perfect Purification ("standard 2x") | a number written inside the sentence, which no check reads | compare it with `OutpostPurifyBonus` at level 0 |
| Purity Rank | the box's text is not on the page | read the four places `isMapPurified` is used |
| Spirit Offering, Farmer Joe, Full Sneaking Auto Trash, Specializational, The New Sheriff | the bug is in what the game does, not in a number the page shows | none; a hand-written line on the page's notes |

The other items (Mining AFK, 1000 Hours Played, Essence Transferral, Cape Vine, the Fountain bar, Tower Defense, Baby Boa) have no text that disagrees with an applied value in 1.27a.
