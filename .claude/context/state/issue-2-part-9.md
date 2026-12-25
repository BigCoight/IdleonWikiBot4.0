# Issue 2, Part 9: what the game's code does

One write-up per open box of [issue 2](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2), Part 9. Build read: 1.27a; three items also compare older builds, named where they do. Everything was read from the code; nothing was tried in the running game. Posted to the issue on 2026-12-25, one comment for each item.

Not settled: the rift freeze, and the Spelunking floor with no way down. Settled only in part: Wurm Highway, where one fault was found that fits, but not shown to be the one players meet.

## Ninja Castle: the 11th and 12th twins stand on floor 9 in saves made before 2.02 (1.27a)

**What the player sees.** The tied 11th character is on floor 9. Its HP bar is on floor 11, and untying works only from floor 11.

**What it does.** The floor of a tied twin is kept in two places:

| | Read from |
| --- | --- |
| Where the twin is drawn | the save, `Ninja[twin][0]` |
| Where its HP bar is, and which floor can untie it | the game's list, `NinjaInfo[7]` |

The save's copy is taken from the list once, when the save has no Sneaking data yet. The list was changed afterwards:

| Build | Floors of the 12 twins, counted from 1 |
| --- | --- |
| 2.00, 2.01 | 1, 3, 4, 5, 5, 6, 7, 7, 7, 8, **9, 9** |
| 2.02 and every later build read | 1, 3, 4, 5, 5, 6, 7, 7, 7, 8, **11, 12** |

**The cause.** An account that first loaded in 2.00 or 2.01 still has floor 9 saved for both. Nothing corrects it: a tied twin cannot be dragged, and the floor resets skip tied twins. The 12th character has the same fault, with its bar on floor 12.

**The fix.** Once, on loading:

```
for t in 0 .. 11
    if (Ninja[t][3] < NinjaInfo[8][t])  Ninja[t][0] = NinjaInfo[7][t]
```

**Until then.** Untie it from the floor with the HP bar. Once untied it can be moved as usual.

**Where.** `ActorEvents_266`, `initialize3` (the copy); `ActorEvents_623`, `_customEvent_NinjaStuff` (the bar and the untying) and `_event_9` (the twin's place).

## 3D Printer: the colour is lost to a rounding error in a division (1.27a)

**What it does.** The multiplier is worked out as 6, 3, 2 or 1 times a shared value, `A`. To choose the colour, the screen divides by `A` again:

```
6 <= (6 * A) / A     pink, 6x
3 <= (3 * A) / A     3x
2 <= (2 * A) / A     2x
```

**The cause.** Computers round such numbers. For some values of `A`, `(6 * A) / A` comes out as 5.999999999999999. The first test fails, and the text falls to the 3x colour. A true 3x can fall to the 2x colour in the same way; 2x never fails.

About 1 value of `A` in 12 does this (measured on 200,000 random values). `A` depends, among others, on a counter that taking a sample sets back to 0, so the colour comes and goes. It is the same for every character at that moment.

Only the text is wrong. The multiplier itself is right.

**A real 3x looks the same.** The Lab half counts only while the Lab bonus is active and the character is in the Lab, or has Arctis's major link. Without it, 3x is the true figure.

**The fix.** Round before comparing, in all three tests:

```
Math.round(ExtraPrinting(player) / AdditionExtraPrinting) >= 6
```

**Where.** `ActorEvents_481`, `_event_5`; the multiplier is `WorkbenchStuff`, `ExtraPrinting`.

## Wurm Highway: an extra monster can be created as the player's own summon, which cannot be hit (1.27a)

**Settled in part.** Nothing in the code is special to this map: its 22 Flying Worms match the count the game expects. The fault below can happen on any map and fits the report, but it was not shown to be what players met there.

**What it does.** Before creating a special monster, the game writes its kind into a shared text, `DummyText3`. Most places clear it afterwards. The talents that summon a pet or a ghost write "PetSummonSpawn" and do not.

These create monsters without setting a kind of their own, so they take whatever was left there:

- the Lab chip that brings back a killed Crystal Mob (a Crystal Custard in World 4);
- the prayer Glitterbug, two Crystal Mobs from a giant;
- the 8 normal monsters that a summoned reindeer can leave when killed (Flying Worms on this map).

**The result.** If "PetSummonSpawn" is still there, the new monster is made as a summon of the player:

- attacks skip it, since they only look for monsters that are not pets;
- its HP is an unrelated number left in another shared value;
- it is removed after 120 seconds.

**Monsters that are only strong:**

| Kind | HP on this map |
| --- | --- |
| Flying Worm | 2.5 million |
| Crystal Custard | 15x, 37.5 million |
| Giant | 40x, 100 million |
| Wormhole monster | 3x, times up to 1.11 for each wormhole kill, with no limit: after 140 kills about 16.6 trillion. When the count starts again was not read |

A Flying Worm from a wormhole can therefore be too strong to kill, by design.

**The fix.** Clear the text at the end of `CreateMonster`, so no caller can leave it behind:

```
DummyText3 = "nah"
```

Callers that create several of one kind in a row, such as the second and third pet, must then set it before each.

**What would settle it.** A screenshot of the monster with its HP, the class played, and whether it disappears after two minutes.

**Where.** `CreateMonster` in `ActorEvents_124`; the summons in `ActorEvents_148`, `CastAttackofID1` and `CastAttack2`; the three spawns in `ActorEvents_1`, `_event_KILL`; the 120 seconds in its `init`.

## Promotheus: one line of dialogue leads to itself, so Slovakian Scare can no longer be reached (1.27a)

The quest is called "Slovakian Scare" in the game.

**What it does.** After the class quest, Promotheus says line 11, "That's a great choice!". Each line names the next one, and this one names itself:

| Build | Line 11 leads to |
| --- | --- |
| up to 1.26 | 12, the talk that leads on to the quests |
| 1.27 and 1.27a | 11, the same line again |

**The cause.** That number. Every character who reaches line 11 in 1.27 stays there. Slovakian Scare (line 17) and The Witcher, but not Really (line 20) are out of reach. Characters already past line 11 are not affected.

**Picking the class early is a second matter,** and not the cause:

| Since | Change |
| --- | --- |
| 2.27 | line 1 leads to line 4, so "I'm Ready, Promotion!" (level 10) on line 2 is never given |
| 1.09 | the class menu opens for any Beginner who clicks Promotheus; before, only once "Three Right Answers" had been given |

A player who picks early still talks through lines 0 to 10, completes "Three Right Answers" and then meets the same line 11.

**One more loop.** Line 10 asks for 2 free inventory spaces. Without them the talk goes between "Please clear up 2 spaces" and line 10 until there is room.

**The fix.**

```
line 11    NextIndex: 12
```

This also frees everyone who is stuck. If the level 10 quest should come back, line 1 needs `NextIndex: 2`, and the class menu needs its old condition, `QuestComplete.Promotheus2 == 0`.

**Where.** `DialogueDefinitions`, "Promotheus"; the talk is `ActorEvents_83`, `_customEvent_TalkToNPC`; the menu is `SceneEvents_14`, `_event_CLASSADVANCE`.

## Spelunking, Auto mode: every floor is given a hole; no way to lose it was found (1.27a)

**Not settled.**

**What it does.** When a floor is made, 1 to 3 of its rocks are marked as holding the hole. There is always at least one. When the first of them breaks, the exit appears. Rocks cannot break while the floor is changing, so nothing carries over to the next one.

**What can look like a missing hole:**

- **The full clear option is on.** Auto then leaves only when every rock is gone.
- **The last rocks are slow.** Auto does not aim at a rock. It tries 25 random spots each time and takes the one that hits the most rocks. With one or two rocks left and a small tool, many tries hit nothing. If the hole is under the last rock, the floor looks finished and stuck.

**A fix for the slow end.** When none of the 25 spots hits anything, aim at a rock that is left:

```
if (best hit count == 0)  spot = the place of any rock with HP left
```

**What would settle it.** A screenshot of a stuck floor: whether any rock is left, whether full clear is on, and the tool in use.

**Where.** `ActorEvents_713`, `_customEvent_InsideCavernStuff` (the holes) and `_event_4` (breaking and Auto); `Spelunk`, `HolesToNextFloor` and `AutoFullClearNECESSARY`.

## Rift portal: standing on it changes maps by itself; the freeze was not found (1.27a)

**Not settled.** No endless loop and no missing value was found in the portal, the task counter or the teleport. A freeze that happens while the map is being loaded cannot be seen this way.

**What it does.** From the kill that completes the task:

| Time | What happens |
| --- | --- |
| 0 s | the text is removed, the portal starts to shake |
| 2.62 s | the explosion |
| 3.92 s | the portal is open. Ten times a second it checks whether the player is within 120 pixels |
| at most 0.1 s later | a player standing there is sent on, with no click |
| 1.5 s more | the screen fades out, then the same map is loaded again |

If the portal's text is still being written, all of this waits until the text is done.

**What is different when standing on it.** The change comes at the first possible moment, while the character may still be fighting. Neither the portal nor the teleport stops attacks, and the rift number goes up before the fade starts. Someone who walks in has usually stopped fighting.

**A safe change,** whatever the cause: do not send a player who was already standing there. Wait until they have left the portal once, or ask for a click:

```
if (distance >= 120)  hasLeft = 1
if (hasLeft == 1 and distance < 120)  teleport
```

**Until then.** Step away from the portal before the last kills.

**What would settle it.** The error in the browser console at the freeze (web version), and the rift's number and task.

**Where.** `ActorEvents_358`, `_event_01secsailing`, "RiftPortal"; `Teleport` in `ActorEvents_189`; `SceneEvents_110`.

## Resource Replenish: a cap of 999 or more is drawn as no cap (1.27a)

**What it does.** The Armory shows "MAX LV" and hides the button only for a cap below 999. Any higher number is taken to mean "no limit":

```
if (cap < 999)  level >= cap ? "MAX LV" : "Lv level/cap"
else            "LV level", and the button
```

Most upgrades without a limit have 999999. Two have a real cap of 1000:

- Resource Replenish
- Solo Militia Status

Both keep their button at level 1000. The click itself checks the real cap, so nothing is bought and nothing is spent.

**The fix.** Move the line between "capped" and "no limit":

```
if (cap < 999999)
```

Both upgrades then also show "Lv 500/1000" on the way.

**Where.** `ActorEvents_741`, `_event_13` (the text and the button), `_event_SushiandRG` (the click); `ArmoryUpg`, rows 58 and 70.

## Yesterday's Raid: the button is drawn for one difficulty and can be clicked on all (1.27a)

**What it does.**

| | Condition |
| --- | --- |
| Drawing the button | the raid's difficulty is the one selected |
| Clicking its place | any raid day has happened |

**The cause.** The click never asks for the difficulty. It then opens the player's own raid, so the fight is right. The name and banner follow the difficulty that is selected on the screen.

**The fix.** Add the condition of the drawing to the click:

```
else if (raid screen and getCurrentRaidDay() != 0
         and getPlayerRaidDifficulty() == selected difficulty)
```

**Where.** `ActorEvents_741`, `_event_8`, the area from 32 to 206 across and 136 to 170 down; the drawing is in `_event_6`. The selected difficulty is `_GenINFO[63]`.

## Green Candle: Glimbo is not in the list of pets and packs (1.27a)

The item is called "Lucky Candle" in 1.27a. Holding down on it opens the list of Lucky Pet winners.

**What it does.** Both the button and its click look the pet up in one table, `PetIDtoBundle`. A pet that is not in it gets no button. The table has 19 pets. Glimbo (pet 154) is missing, though his pack exists: its popup reads "It's Glimbo, what a pleasant surprise!", and its number is `bon_r`.

**The fix.** One line:

```
PetIDtoBundle[154] = "bon_r"
```

**Others that are missing.** The table stops at `ban_d`. At least two pets sold in later packs are not in it either, so they have no link if they appear on the list:

| Pet | Pack |
| --- | --- |
| Crystal Glunko (168) | `ban_e` |
| Coralcave Guardian (141, 3x Resources from Outposts) | `ban_h` |

They were matched by the text of the pack's popup. The packs after `ban_d` should all be checked.

**Where.** `CustomMapsREAL`, `PetIDtoBundle`; `ActorEvents_741`, `_event_10` (drawing) and `_event_11` (click).

## Pet Bonus Token: Abacus Frog is missing from the refund list (1.27a)

**What it does.** The pets a token was used on are kept in one list. The tokens left are the tokens owned minus the length of that list. On entering the Pet Park, the game removes two kinds of pets from it, and each removal gives a token back:

- pets the player now owns;
- pets on a fixed list: `11 150 151 152 164 165 166`. That is Glunko Supreme and the pets of the first two Tournaments.

**Abacus Frog** is pet 167. It is not on the fixed list, and no code reads a bonus for it, so a token used on it gives nothing.

**The fix.** Add it to the list. Tokens already used come back on the next visit to the Pet Park:

```
"11 150 151 152 164 165 166 167 175 176 177"
```

175 to 177 are the pets of the third Tournament. They carry the same text as the first six and are missing as well.

**Refusing the token.** The trade popup has no such check, not even for Glunko Supreme: the token is taken, then given back in the Pet Park. To refuse it at once, use the same list in the click:

```
if (tokens left >= 1 and pet is not on the fixed list)
```

**Where.** `ActorEvents_577`, `init`, under `CurrentMap == 41` (the refund); `ActorEvents_290`, `_event_Click2` (using a token); `OptionsListAccount[606]` (the list); `Stuff2`, `PetBonusTokensLeft`.
