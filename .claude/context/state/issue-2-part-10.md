# Issue 2, Part 10: what the game's code does

One write-up per box of [issue 2](https://github.com/BigCoight/IdleonWikiBot4.0/issues/2), Part 10. Both are requests for a change, so each says what the code does now, the change, and what else it touches. Build read: 1.27a. Everything was read from the code; nothing was tried in the running game. Posted to the issue on 2026-12-25, one comment for each item.

Not settled: whether a character in Arcane Cultist form can win at Showdown 1 HP (its damage was not worked out), and whether that form should reach World 7 by beating the Emperor.

## The Emperor: Showdown 1 HP in a Voidwalker speedrun or Arcane Cultist form (1.27a)

**What it does now.** One number, `OptionsListAccount[369]`, counts the Showdowns won. It is shared by the account. The Emperor's HP comes from it in one place, `Boss6HP`:

```
135e12 * 1.52 ^ (Showdowns won)
```

| Showdown | HP |
| --- | --- |
| 1 | 1.35e14 |
| 10 | 5.85e15 |
| 50 | 1.10e23 |
| 100 | 1.36e32 |

The fight, the HP bar, the Emperor's screen and his healing (2% of his full HP when he hits) all use `Boss6HP`.

**How the two states are recognised.**

| State | Check |
| --- | --- |
| Voidwalker speedrun | class 4 or 5, and the buff of talent 45 is on |
| Arcane Cultist form | `ArcaneType("TesseractArcanist") == 1` |

Neither can start during the fight: both talents send the player to another map. A speedrun can end during it, and then the player is sent to town.

**Changing only the HP is not enough.** The kill always adds 1 to the Showdown, and the Showdown's bonus is permanent. A player at Showdown 50 would then beat a Showdown 1 Emperor and be paid for Showdown 50, once for each attempt they have.

**The change.** Three parts:

1. The HP. Keep the full figure under a name of its own:

```
Boss6HPfull = 135e12 * 1.52 ^ OptionsListAccount[369]
Boss6HP     = (speedrun or Arcane Cultist form) ? 135e12 : Boss6HPfull
```

2. The kill. The HP bar already keeps the HP the fight started with, in `BossInfo[5][1]`. Compare it before adding:

```
if (BossInfo[5][1] >= Boss6HPfull)  OptionsListAccount[369] += 1
```

   At Showdown 1 the two are equal, so a first win still counts. The check does not depend on the speedrun still running when the Emperor falls.

3. The healing. Use `BossInfo[5][1]` there too. Otherwise a speedrun that ends during the fight heals him by 2% of the full HP.

**To test.** The start HP and the bar's HP are worked out separately while the map loads, and both now depend on a buff. Whether the buffs are always ready by then was not checked: the two figures must come out the same.

**What a win at Showdown 1 HP then gives.**

| | |
| --- | --- |
| Showdown and its bonus | unchanged |
| Drops, Crystal, EXP | as now; none of them depends on the Showdown |
| Speedrun | counts as portals, as now (once in each speedrun, with the talent for bosses) |
| Attempt | one is used, as now |
| "Defeat the Emperor" tasks | count, as now. The tasks that ask for a Showdown read the unchanged number |

Drops become easier to farm in these two states. The game already lets a player lower the Showdown for that, at the cost of the bonuses.

**What else reads the Showdown.** The Tome, the Equinox clouds, the Button, the Menagerie, the tasks and Potti's quests. All read the count, not the HP, so none of them needs a change.

**The Emperor's screen** would show the player's own Showdown, the HP of Showdown 1, and the bonus for the next win. In these two states the bonus line should go, or say that the win does not count.

**Two things seen on the way.**

- **Arcane Cultist form gets no portal for this boss.** Beating each of the first five World bosses in this form opens the way to the next World (`Tess[0]` gets `"0_0"` to `"200_0"`). The Emperor's kill adds nothing, so `"250_0"` is never set by him. If the form should go on to World 7, this line is missing too.
- **A speedrun is paid by Kattlekruk's difficulty.** The Emperor counts as 1 to 3 portals, read from the difficulty last chosen for Kattlekruk, as he has none of his own.

Wind Walker's Tempest form cannot enter the fight at all. Death Bringer's Wraith form can, and would keep the full HP under this request.

**Where.** `Thingies`, `Boss6HP`; the kill is `ActorEvents_167`, `_customEvent_EmperorDed`, and the bar its `init`; the start and the healing are `SceneEvents_136`, `init` and `_customEvent_Boss_HIT`; the screen is `ActorEvents_713`, `_event_` and `_event_3`, menu 78.

## Statues: a setting to deposit a stack with one click (1.27a)

**What it does now.** A stack is deposited in two ways:

| | Locked slots |
| --- | --- |
| Dragging it onto the deposit box | cannot be dragged |
| The button that deposits all, once unlocked (`OptionsListAccount[69]` is 1 or more) | skipped in the inventory. It also takes the statues in the Storage Chest |

A click on a statue only opens its description.

**The place for it exists.** The inventory's click already has settings of this kind, one for each screen: straight to the Storage Chest, to the Forge, or to the Shop. The statue screen (`MenuType2 == 3`) has none.

**A locked slot** is `LockedSlots[slot] == 1`, one list for each character. It is not the same as a slot that is not owned yet, which holds the item `LockedInvSpace` and cannot be clicked.

**The setting.** The advanced settings are one list, `AdvancedOptions`, and setting number `i` is saved in `OptionsListAccount[523 + i]`. There are 17, in 523 to 539, so an 18th at the end of the list gets **540**. Nothing in the code reads or writes 540, and every save already has it, at 0. The setting therefore starts turned off.

Adding the line is enough for the settings screen: the name, the switch and the saving all follow the list. The screen has two columns, and the 18th takes the empty place at the end of the ninth row.

```
Click_to_Deposit_Statues|With_the_Statue_screen_open,_clicking_a_stack_of_statues_in_your_inventory_deposits_it!_Locked_slots_are_left_alone.
```

**The change.** Move the depositing out of the drag into a function of its own, so that both use the same code, then add one case to the click, after the one for the Shop:

```
else if (MenuType2 == 3 and MenuType2TabSelected == 0
         and OptionsListAccount[540] == 1
         and LockedSlots[slot] == 0
         and typeGen of the item starts with "dStatue")
    DepositStatue(slot)
```

**What else it touches.**

- **The description.** With the setting on, a click on a statue on this screen no longer opens it. A locked stack still shows it.
- **Bonuses.** The chance to count double, the Onyx and Zenith bonus, the task for depositing statues and the copy to the other characters are all inside the moved code, so a click gives the same as a drag.
- **Holding.** A press longer than 0.2 seconds is not a click, as with the other settings of this kind.
- **Locking slots.** While the lock mode is on, a click only locks or unlocks, so nothing is deposited by mistake.

**Where.** `ActorEvents_38`: `_event_InventoryItem2` (the click), `_event_InventoryItem3` (the drag); `ActorEvents_481`, `_event_RiftETC` (the button for all); `CustomLists3`, `AdvancedOptions`; the settings screen is `ActorEvents_201`, `_event_OPTIONS`, `_event_Options` and `_event_Mapoptions`.
