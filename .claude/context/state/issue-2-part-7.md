# Issue 2, Part 7: what the game's code does

One write-up per item of [issue 2](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2), Part 7. Build read: 1.27a. All six are settled by the code; nothing was tried in the running game. The correction to Part 6's Baby Boa write-up follows the platforms. Whether the wiki notes each mismatch is in the table at the end.

## Jars, Break All: the cover over the button turns half transparent when there are no jars (1.27a)

**What the game says.** Engineer upgrade Break All Button: "Adds a new button to the top left of the Jar, allowing you to break all jars at once!"

**What it does.** The button is painted into the panel's background picture, so it is always there. The code hides it by drawing a plain brown cover over it, and picks how solid the cover is:

```
no jars on the floor         cover at 50%      the upgrade is not checked
jars, upgrade owned          cover at 0%       button shown
jars, upgrade not owned      cover at 100%     button hidden
```

So without the upgrade, the button shows through whenever there are no jars. The click is right: it needs the upgrade, so the button seen this way does nothing.

**The fix.** Check the upgrade first:

```
cover = CanWeBreakAll != 1 ? 1 : Jars.length == 0 ? 0.5 : 0
```

It stays dimmed for owners with nothing to break, and is never seen by anyone else.

**Where.** `ActorEvents_670`, the drawing code under `THE_JAR`: `drawString("B", 358, 3)` in font 707; the click in `_event_caverns617`; `CanWeBreakAll` in `Holes` (upgrade 69).

## Invisible and off-screen platforms: four Killroy maps, and five others (1.27a)

**What was read.** The platforms of every map scene (`NodeX`, `NodeLength`, `NodeY` and their links), laid over the ground picture the map draws. Not covered: the dungeon rooms and the YumYum Islands, which take their platforms from room lists.

**Maps Killroy can pick:**

| Map | Platform | x | y | What is wrong | How it is linked |
| --- | --- | --- | --- | --- | --- |
| Froggy Fields (2) | 0 | 20 to 300 | 164 | nothing drawn | a jump from platform 1, right beside it |
| Froggy Fields (2) | 6 | 1490 to 1495 | 655 | nothing drawn, 5 px wide, at the right edge | a jump from platform 5, across a 584 px gap |
| Winding Willows, Baby Boa (19) | 0 | 309 to 543 | 56 | nothing drawn | a ladder at x = -30, left of the screen |
| Up Up Down Down (63) | 7 | 500 to 600 | -443 | above the map | a ladder at x = 549; **cannot be reached**, see below |
| Up Up Down Down (63) | 8 | 50 to 120 | 952 | below the map, which is 544 high | a ladder at x = 92; **cannot be reached** |
| Sleepy Skyline (260) | 14 | 250 to 500 | 940 | below the map, which is 832 high | a ladder at x = 353, from platform 11 |

On Up Up Down Down the links exist, but a player more than 100 px outside the map is put back on platform 0. Both platforms are further out than that. The other platforms are inside that limit.

**Who puts monsters there.** None of the maps' own monsters are placed on these platforms. Killroy's extra monsters are: each one lands on any platform at random, `randomInt(0, NumberOfNodes - 1)`.

| Map | Killroy's extra monsters that land there |
| --- | --- |
| Froggy Fields | 2 in 9 |
| Up Up Down Down | 2 in 9, out of reach |
| Winding Willows | 1 in 6 |
| Sleepy Skyline | 1 in 15 |

The extra monsters come from kills (60% each) and from a timer (at least 149 in the first 100 seconds). The event reindeer also picks any platform. The Royal Guardian's outpost units pick any platform but 0.

**Maps Killroy does not use:**

| Map | Platform | x | y | What is wrong |
| --- | --- | --- | --- | --- |
| The Office (9) | 3 | 760 to 910 | 82 | nothing drawn; ladder at x = 800 |
| Echoing Egress (11) | 13 | 1423 to 1483 | 1050 | nothing drawn, at the bottom edge; ladder at x = 1456 |
| Slip Slidy Ledges (12) | 9 | 0 | 0 | a single point in the corner; no link leads to it |
| The Roots (30) | 2 and 4 | -100 to -80 | 280 and 477 | left of the map; no link leads to them |
| Efaunt's Tomb (66) | 10 and 11 | 798 to 1039, 556 to 805 | 638, 630 | below the map, which is 544 high; ladders at x = 990 and 590 |

The Roots also counts 10 platforms and gives coordinates for 8. The lower floor of The Hole (216; x 100 to 860, y 885) has no ground drawn either, but it is the dark area under the hole and looks intended.

**The fix.** For Killroy, pick only platforms a player can see and reach. The smallest change is a list of platforms to skip: map 2: 0 and 6; map 19: 0; map 63: 7 and 8; map 260: 14. Up Up Down Down matters most, since its monsters cannot be walked to at all.

**Where.** Each map's scene code (`SceneEvents_13`, `_24`, `_43`, `_125`); Killroy's `_event_01sec` in `ActorEvents_481`; the return to platform 0 is `_event_OffScreen` of `ActorEvents_20`.

## Correction to Part 6, Baby Boa: it is not the only map, and there is a way up (1.27a)

Two statements in the Part 6 answer were wrong.

- **"Of every map in the game, it is the only one with a platform like this."** The check only looked for a ladder outside the map. It missed platforms with nothing drawn, and platforms that are themselves outside the map. Froggy Fields, Up Up Down Down and Sleepy Skyline have them too, and Killroy uses all three.
- **"A platform with no way up."** There is no ladder on the screen, but the link at x = -30 works: the walking code goes to a ladder's x without checking the edge of the map, and a player is only put back when more than 100 px outside it. So AUTO can leave the screen on the left, climb there and walk back. This was read in the code, not tried in the game.

What stands: 1 in 6 of Killroy's extra monsters land there, and the fix (skip platform 0 on this map). "0.1 a kill" counted only the monsters added by kills; the timer adds more.

## Refinery storage: the ninth salt waits, nothing is lost, and it cannot happen yet (1.27a)

**What it does.** A finished salt is moved to storage, by hand or by auto-refine, only if this is true:

```
storage has an empty slot   or   storage already holds this salt
```

With 8 other salts in the 8 slots, the move does not happen. The salt stays in its refinery as power, and the power is not reset.

- Cycles go on and add power until the power cap of its rank.
- At the cap (or less than half a cycle from it) the salt stops: a cycle adds nothing and uses no materials.
- It cannot rank up while it waits, because the rank goes up on the click that moves the salt.
- Once a slot is free, the whole amount is moved. Only the time spent at the cap is lost.

**It cannot happen in 1.27a.** The ninth salt, Anionic Salt, asks for three `FillerMaterial`, a placeholder item that nothing in the game gives. So at most 8 salts can be made, one for each slot.

**The fix.** None needed now. Before the ninth salt gets its real recipe, add a ninth slot: the saved lists hold 8, and the loops that move and draw the salts stop at 8.

**Where.** `ActorEvents_340`: `_event_8` (the click), `_customEvent_PrayerStuff`, branch "e" (auto-refine), and `_event_1sec` (the cycle); `RefineryInfo`, row 9.

## Fence Yard: only the Breeder and Shiny genes are let in, though four genes work there (1.27a)

**What the game says.** Trasher: "When in Fence Yard, +25 daily spice claims." Eggshell: "When in Fence Yard, randomly lays eggs".

**What it does.** Dropping a pet from storage onto the Yard is refused by this test:

```
gene != 4 (Breeder)  and  gene != 5 (Shiny)  and  dragged from storage   ->  popup, not placed
```

Trasher is gene 25 and Eggshell is gene 23, so both are refused. Their bonuses are written and would work: both loops read all 27 Yard slots. Each Trasher in the Yard at the daily reset gives 25 more claims, so several add up.

No other gene is affected. Breeder, Shiny, Eggshell and Trasher are the only four whose bonus needs the Yard.

**The fix.** Add the two genes to the test:

```
gene != 4  and  gene != 5  and  gene != 23  and  gene != 25  and  dragged from storage
```

**Ways around it today.** The test is made only on the first page of the screen, and only for a pet dragged from storage. By the code, these get past it:

- scroll down one step, where Yard slots 10 and up are at the top, and drop the pet there (needs more than 9 slots);
- put the pet in a territory first, then drag it from the territory to the Yard;
- drag a pet from the Yard onto the Trasher or Eggshell in storage, which swaps the two.

**Possible second effect.** Eggshell almost never lays. The chance is rolled when the time away is added up:

```
randomInt(0, 100) < log10(seconds^0.9 / 3600)
```

This is 0 below 2.5 hours away, then 1 in 101 for each return, and 2 in 101 after 32 hours.

**Where.** `ActorEvents_548`: `_event_Released` (the test, popup 149) and `_event_AFKTime` (Eggshell); the daily reset in `Design_23_23_EveryScene` (Trasher); `PetGenes`.

## Miniature Soul Apparatus, All Quick: one card roll for each batch, not for each use (1.27a)

**What it does.** One click of Worship uses the charge once and rolls once for a card:

```
chance = 0.05 * CardChanceMulti        one card
```

All Quick splits the charge into batches of 1, 5, 25, 125... uses, the largest that fits first. Souls and EXP are multiplied by the batch size. The card is not: each batch rolls once, for one card.

| Charge, in uses | Rolls by single clicks | Rolls by All Quick |
| --- | --- | --- |
| 5.5 | 5 | 1 |
| 10.5 | 10 | 2 |
| 25.5 | 25 | 1 |
| 100.5 | 100 | 4 |
| 500.5 | 500 | 4 |

A charge that divides exactly gets a few more, because a batch must be smaller than the charge left: exactly 100 uses gives 12 rolls.

**The fix.** Multiply the card by the batch too, in the All Quick branch:

```
cards = floor(batch * min(1, 0.05 * CardChanceMulti) + random)
if cards >= 1, drop `cards` of the card
```

The average is then the same as with single clicks. Picking up a card already adds the amount dropped, so nothing else changes.

**Where.** `ActorEvents_340`, `_customEvent_TrapStuff`: branch "ZZZb" (All Quick) against "ZZZ" (one click). The batch, `_WorshipRewardMulti`, is set in `ActorEvents_481`, `_event_RiftETC`.

## Parchment Doubleprint: does nothing until level 100, then always doubles (1.27a)

**What the game says.** "Whenever you pick up Parchments of Enchantment, there is a $% chance to get DOUBLE! So like, two of them!" It is 1% a level, to level 100.

**What it does.** The chance is never rolled. It is added to 1 and rounded down:

```
ParchmentDouble = level / 100
amount dropped  = floor(1 + ParchmentDouble)
```

| Level | Chance shown | Parchments dropped |
| --- | --- | --- |
| 0 | 0% | 1 |
| 50 | 50% | 1 |
| 99 | 99% | 1 |
| 100 | 100% | 2, every time |

So no, it is not working: levels 1 to 99 give nothing.

**The fix.** Add the roll:

```
amount dropped = floor(1 + ParchmentDouble + random)
```

**Where.** `ActorEvents_124`, the Verminous Rat's drop of `RGenh`; `RoyalG`, branch `ParchmentDouble`; Armory upgrade 39.

---

# Does the wiki note the mismatch?

Two of these items have a text that disagrees with the effect. The generated notes come from `core/bonuses/text_effect.py`; its checks were not run or changed for this work.

| Item | Can a generated note cover it? |
| --- | --- |
| Parchment Doubleprint | not with the shapes listed there for Part 6. It needs a new one: a chance that reaches its effect only through `floor(1 + chance)`, with no random number. Passed on to the task that searches for text and code that disagree |
| Trasher, Eggshell | no: the bonus works, and the screen refuses the pet. A hand-written line on the page's notes |

The other items (Break All, the platforms, Refinery storage, All Quick) have no text that states a value the code contradicts.
