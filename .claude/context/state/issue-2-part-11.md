# Issue 2, Part 11: what the game's code does

One write-up per box added to [issue 2](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2) on 2026-12-26, the older box on Spelunking's shadow strikes, and one fault that is not a box yet (the last). Build read: 1.27a. Everything was read from the code; nothing was tried in the running game. Posted to the issue on 2026-12-27.

Settled only in part: the event pet, where the server's side cannot be read.

## Frozone Malone: it only fires at enemies that have already walked past it (1.27a)

**What the player sees.** The tower lets enemies walk into its range and fires late, or not at all. On some platforms it seems to look only to its left.

**What it does.** Every platform has a walking direction. When the tower is ready:

1. It picks one enemy in range, the one furthest along the path.
2. It fires only if that enemy is on the side the platform walks towards:

| Enemies on the tower's platform walk | It fires only at an enemy on its |
| --- | --- |
| left (14 of the 38 platforms in the list) | left |
| right (the other 24) | right |

So the answer is yes on platforms where enemies walk left, and the opposite on the others. In both cases enemies still coming towards the tower do not set it off.

**The cause.** That second condition. Of the nine towers, only Frozone Malone has it. The wave itself has no direction: once fired, it hits every enemy around the tower, on both sides.

**The fix.** Remove the condition, so that any enemy in range sets it off:

```
else if (tower == 3)  fire
```

in place of

```
else if (tower == 3 and ((enemy.x < tower.x and side == -1) or (enemy.x > tower.x and side == 1)))  fire
```

**Where.** `ActorEvents_358`, `_event_01sec`, "Wizard" (`_PersonalLIST[8]` is the side, set in `init`); the wave is `ActorEvents_478`, `init`, animation 3; the directions are `WorshipNODESnETC`.

## Coral Kid, singularity mode: the first upgrade is always drawn as unlocked (1.27a)

**What the player sees.** Below 500 total Divinity levels the first upgrade shows its text, its cost and its button, but cannot be bought.

**What it does.** Both modes share one list of needed levels:

| Row | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Normal | 0 | 600 | 900 | 1200 | 1500 | 1750 |
| Singularity | 500 | 3000 | 5000 | 8000 | 10000 | 12000 |

| | Condition for row 1 |
| --- | --- |
| Drawing it | none: row 1 is always drawn as unlocked |
| Buying it | the total is at least the number in the list |

**The cause.** The drawing skips the check for row 1. That was right when row 1 always needed 0. The purchase does check, so nothing is spent below 500.

**The fix.** Two changes in the drawing. The normal mode needs no exception, since its number is 0:

```
if (total >= need[row + 6 * mode])          in place of   if (row == 0 or total >= need[row + 6 * mode])
```

The text "Requires Total Divinity LV of ..." is shown only on the next row to unlock, found by comparing with the row before. Row 1 has none and would be compared with itself, so it would show as a plain locked row. Use 0 for it:

```
previous = (row == 0) ? 0 : need[row - 1 + 6 * mode]
if (total >= previous and total < need[row + 6 * mode])  show the text
```

**Where.** `ActorEvents_713`, `_event_9` (the drawing), `_customEvent_W7stuffo`, "f" (the purchase), `_event_Reef` (the list, `_GenINFO[118]`). The mode is `OptionsListAccount[622]`.

## Daily gift prompt: it opens its screen without asking whether another one is open (1.27a)

**What it does.** Two seconds after a map loads, if today's gift is not taken, the prompt is drawn at the bottom left. While it is drawn, holding the mouse on it opens the gift screen:

```
if (mouse is down, between 166 and 250 across and 430 and 540 down, and MenuType2 != 111)  MenuType2 = 111
```

**The cause.** `MenuType2` is the number of the one screen that is open: 63 for the hoops, 87 for the darts, 111 for the gifts. The prompt overwrites it whatever it was. The minigame then sees that its number is gone and closes itself, as if the player had left, and the wait before the next game starts.

It asks whether the mouse is down, not for a new click. A press that began elsewhere and is dragged over the prompt opens it too.

**The fix.** Only when no other screen is open:

```
if (... and MenuType2 == 0)  MenuType2 = 111
```

The same condition on the drawing hides the prompt during a minigame, so it does not look clickable:

```
if (level >= 12 and gift not taken and MenuType2 == 0)  draw the prompt
```

**Where.** `ActorEvents_510`, `_event_Party` (the prompt), `_event_Hoops` and `_event_Darts` (closing).

## Fountain, Luck fo' REAL: the odds shown stop following the real ones after the first lucky coin (1.27a)

**What it does.** The real chance that a collected coin is LUCKY:

```
chance = 0.001 * (1 + (Luck fo' REAL + Lucky Ducky) / 100) * 0.25 ^ (lucky coins of that type owned)
```

The text wants the odds without the last part, the base odds. It takes the chance of the first currency, raises it to at least 0.001, then divides the last part out again:

```
shown = 1 / (max(0.001, chance) / 0.25 ^ (lucky coins of the first type))
```

**The cause.** The `max(0.001, ...)`. It is there for an upgrade at level 0, where the chance is 0. But after a lucky coin or two the real chance is below 0.001 as well, and is replaced. From then on the text depends only on how many lucky coins of the first type are owned. With 50% from the two upgrades:

| Lucky coins of the first type | Shown, 1 in | Base odds, 1 in | Real odds of the next one, 1 in |
| --- | --- | --- | --- |
| 0 | 667 | 667 | 667 |
| 1 | 250 | 667 | 2,667 |
| 2 | 63 | 667 | 10,667 |
| 3 | 16 | 667 | 42,667 |
| 5 | 1 | 667 | 682,667 |
| 6 | 0 | 667 | 2,730,667 |

Only the text is wrong. The roll uses the real chance.

**The fix.** Work the base odds out directly:

```
1 / (0.001 * (1 + (Fountain_BonTOT(2, 8) + Fountain_BonTOT(2, 10)) / 100))
```

At level 0 this shows 1 in 1,000 when Lucky Ducky is 0 too, as now. "Each additional one is 4x rarer" is then right as it stands.

**Where.** `ActorEvents_670`, `_event_11` (the text), `_customEvent_CavernStuffz3`, "e" (the roll); `Holes2`, `Fount_LuckyCoinChance`; the lucky coins are `Holes[30]`.

## Fountain, Rupie Monie: the total is missing from the text and from the code that fills it in (1.27a)

**What it does.** The three upgrades work alike, but only two have the last line:

| Upgrade | End of its text | Filled in |
| --- | --- | --- |
| Mythril Transience | `Total Bonus:$x` | yes |
| Sharp Surrogate | `Total Bonus:$x` | yes |
| Rupie Monie | none | no |

The bonus itself works: the values of Moolah, Shilling and Greane stacks are multiplied by it.

**The fix.** Both parts are needed. At the end of the upgrade's text:

```
..._over_at_The_Jar_cavern._@_Total_Bonus:$x
```

and one more case for the Red Water upgrades, the same as the other two with their own numbers:

```
if (upgrade == 19)
    text = replace(text, "$", round(100 * (1 + getLOG(Holes[9][20]) * Fountain_BonTOT(2, 19) / 100)) / 100)
```

`Holes[9][20]` is the basic Red Rupie, the number the bonus itself uses.

**Where.** `HoleFountUPG`, third list, last row; `ActorEvents_670`, `_event_11`; the bonus is in `Holes2`, `Fount_CurrencyBaseValue`.

## Anvil: holding the craft button makes the last batch without checking the materials (1.27a)

**What it does.** While the button is held, the game crafts again and again, faster each time, up to 40 times a second. At full speed the batch grows after every 25 crafts:

| Batch | 1 | 9 | 21 | 39 | 66 |
| --- | --- | --- | --- | --- | --- |

After each craft it checks that the materials are enough for **the batch just made**. Then the next craft follows.

**The cause.** When the batch grows, the craft comes at once and the new size is never checked. The craft gives the full batch, but takes only the materials that are left.

With 120 of the 1 HR Time Candy (enough for 60):

| | Crafted one at a time | Then one batch of 9 | Total |
| --- | --- | --- | --- |
| Holding only | 53, with 14 candies left (enough for 7) | 9 | **62** |
| 5 clicks first | 5 + 53, with 4 left (enough for 2) | 9 | **67** |

Both are the figures reported. The clicks only move the point where the batch grows: a new hold always starts again with 53 single crafts. 6 clicks would give the most, 68; from 7 on the materials run out before the batch grows.

**Every recipe does this.** There is one piece of code for all of them, and nothing in it is special to Time Candy. Extra items appear when the materials run out just as the batch grows. Holding only, that is with materials for:

| Crafts | Extra items |
| --- | --- |
| 54 to 61 | 8 down to 1 |
| 287 to 298 | 12 down to 1 |
| 824 to 841 | 18 down to 1 |

Clicks before the hold add to these numbers. Larger batches go on in the same way.

**The fix.** Just before crafting, limit the batch to what the materials allow:

```
if (materials come from the inventory)
    for each material:  batch = min(batch, floor(owned / cost of one))
```

With 120 candies the last batch is then 7, and the total 60. Quick crafting from storage has already paid for its one item (`ActorEvents_201`, `_GenINFO[60] == 1`), so it must be left out of this.

**Where.** `ActorEvents_29`: `_event_ShopQTYincrease` (the hold; the batch is `_ScrollCircleINFO[69]`), `_event_ItemCraftcode` (the craft, where the limit belongs), `_event_ANVIL` (the check, `_CanMakeItem`).

## Event pet: the roll is sent without looking at the pet storage (1.27a)

**Settled in part.** What the server answers when the storage is full is not in the game's code. That it takes no crystals and adds no pet is concluded from the report.

**What it does.** Every other pet roll looks at the storage first. This one does not:

| Roll | Before sending |
| --- | --- |
| Pet boxes, paid or free | the storage has room |
| The daily wish | the storage has room; if not, it says "Pet Storage Full" and "Go trash some pets to make room!" |
| The event pet | enough crystals, nothing else |

After sending, it writes "Waiting for server" until the number of crystals changes.

**The cause.** If the server refuses, the crystals never change. There is no time limit, and the button does nothing while it waits. Making room afterwards does not help, because the roll is not sent again.

**The fix.** The check of the other rolls, before sending:

```
full = (number of pets >= max(120, getStorage()))
if (... and crystals >= cost and not full)  buyCompanionBox(601)
```

and in the drawing, in place of the price:

```
if (full)  "Pet Storage Full"
```

A time limit would also free the button after any other failure, such as a lost connection:

```
if (waiting for more than 15 seconds)  stop waiting
```

**Until then.** Restarting the game ends the waiting. Make room before rolling again.

**What would settle it.** Whether the crystals are still there after a restart.

**Where.** `ActorEvents_670`: `_event_OwlEvent` (the click), `_event_5` (the text), `_event_Events` (the end of the waiting); the state is `_GenINFO[264]`.

## Spelunking, shadow strikes: the Hammer's reach is too short for tall objects (1.27a)

**What the player sees.** With the first tool, shadow strikes on some objects do nothing.

**What it does.** A shadow strike picks an object at random and places a tool over its upper left. When it lands, it does not hit that object as such. It hits whatever has its centre within the tool's reach of the point where it landed:

| Tool | Hammer | Mace | Mallet | Flail | Warhammer |
| --- | --- | --- | --- | --- | --- |
| Reach, in pixels | 23 | 40 | 50 | 60 | 85 |

**The cause.** The taller and wider the object, the further that point is from its centre. For the largest it is up to 36 pixels, more than the Hammer reaches. Worked out from the size of each picture, for all 103 objects and bosses:

| | Objects |
| --- | --- |
| The Hammer never reaches | No Man's Crossroad, Blind Gallopera, Persisting Time, Magnum Opus, Contained Impurity, Holy Visage, Candelabra, Squarelumn, Crown Jewel, Vase of Sanctimony, Esquire Morose |
| Only from one of the two sides (half the strikes) | Forgotten Funhouse, Mister Jazzie, Dead Tree, Legrange Sonar, DMK Snowgoon, SCP 4745 |

The other four tools reach every object. Some of these are within a pixel of the limit, so the lists may be off by an object or two in the game.

**Two other things that look the same,** with any tool:

- With less POW than an object asks for, every strike can fail, a normal one too.
- The object is picked from all that are on the floor, the open hole included. If the hole is picked, there is no strike.

**The fix.** Remember which object was picked, and always hit it. The game already does this for another effect (the one stored as kind 8), by comparing the object's cell:

```
when the strike is made:   strike[9] = object[6]
when it lands:             hit if (distance <= reach  or  object[6] == strike[9])
```

Objects next to it are still hit by reach, as now. The POW roll stays.

**Where.** `ActorEvents_713`: `_customEvent_SpelunkStuff2`, "d" (making the strike), "a" (the hit and the POW roll), `_event_4` (the landing, kind 4 in `_GenINFO[76]`); the reach is `Spelunky[10]`.

## Coral Kid's volcano: Omniphau gives Goharut's minor bonus, and Goharut does not (1.27a)

**What the player sees.** The first upgrade links the chosen divinity to all characters. With Goharut chosen, "+% AFK Gains for ALL characters!" does not go up. With Omniphau chosen, it does.

**What it does.** A divinity has two numbers: its place in the list, and the number of its bonus. For most of them these differ:

| | Place, from 1 | Its bonus's number, from 0 |
| --- | --- | --- |
| Harriep | 4 | 3 |
| Goharut | 5 | 5 |
| Omniphau | 6 | 4 |

The volcano keeps the place. The major bonus turns it into the bonus's number and is right for every divinity. The minor bonus compares the place with the bonus's number plus 1:

| Minor bonus | Asks for place | Which is | Should be |
| --- | --- | --- | --- |
| Coins for ALL characters (number 3) | 4 | Harriep | Harriep |
| AFK gains for ALL characters (number 5) | 6 | **Omniphau** | **Goharut** |

**The cause.** That comparison. It works for Harriep only because his two numbers happen to match.

**What it costs.** With Omniphau chosen, every character counts as linked to Goharut for this bonus, each adding `5% * L / (60 + L)`, times the usual minor bonus multipliers (`L` is that character's Divinity level). With Goharut chosen, only characters really linked to him count. Ten characters at level 60 would give 25% before the multipliers.

**The fix.** Use the function the major bonus uses:

```
W7divChosen == s      in place of      OptionsListAccount[425] == s + 1
```

**The other divinities.** The volcano gives a minor bonus only for these two numbers. For any other choice only the major bonus is linked, unlike Cosmo's pocket divinity, which gives both. The upgrade's text says only "linking the divinity of your choice to ALL players", so whether this is meant is a question for the developer.

**Where.** `Divinity`, `Bonus_Minor` with -1 (the fault), `Bonus_MAJOR` and `W7divChosen` (right); the bonus's number is `GodsInfo[place][13]`; the click is `SceneEvents_142`, `_event_Divchange`.
