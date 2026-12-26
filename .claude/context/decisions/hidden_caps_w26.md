# Hidden caps in every bonus group (W26): the list for the pick

Build 1.27a. The rulings of `hidden_caps_w14.md` still hold.

## The maintainer's answers (2026-12-23)

1. Every new note in the list below goes in, except Killroy's "+1 Grade" and the Prehistoric Set, whose text and code disagree: those two go to L4.
2. A bubble that meets its cap only as a Prisma Bubble gets a note, worded "which it reaches only as a Prisma Bubble".
3. A limit that helps the player (a penalty held off zero) gets no note.
4. **The 12 limits first left open**, settled from the rows (1.27a):
   - Two are met and give notes, **for the maintainer to confirm with the change list**: the stamp material vials (Blue Flav 19.5 and Venison Malt 26 at vial level 13, doubled in the Laboratory: 91 of 90%), and the Cog Inventory (23 + 80 + 4 + Bubonic Burp's 13 is exactly 120, so the vial's doubling is lost).
   - Never met: Gallery slots (16 of 19), Trimmed Construction (about 7 of 8), Research shapes (9 of 10), Harp strings (11 of 15), Magnifiers (far below 80), boat travel (about 28 minutes of 15).
   - The screen shows the capped number itself: Fountain stack and areas, Sprout Capacity.
   - Still open: Ninja Log (90%). One log gives at most 34; how far gold charms take the sum is not worked out. No note.

Corrected while building: Eagle Eye stops at level 295, not 196 (its second effect's own curve). Reroll Pls is worded by its result, 40%, since the code raises the sum to the power 0.9. Attacks On Simmer, Blood Marrow, Eagle Eye, Tenteyecle and Printer Go Brrr already showed "Bonus n at most x" on the talent pages; the note replaces that line. Bonuses no stat formula reads (GIFTS ABOUND, Jeweled Cards, Reroll Pls and others) are in no bonus list, so their note shows on the upgrade only.

## How it was read

- 1,882 capped expressions read a value by a written key (1,042 `max`, 825 `min`, 15 caps other bonuses raise). 300 hold a game row back; the rest are screen work, player progress or floors.
- Forms found: `min(cap, x)` / `max(cap, x)`; `min(90 + 5 * bonus, x)`, a cap another bonus raises; `cap < x ? cap : x`, one with a bonus in it (forge capacity, 2 billion). A guarded assignment (`105e7 <= x && (x = 105e7)`) occurs once, on a print total that names no bonus: not read. No local that a cap bounds reads a bonus by key.
- **Bottomless Shakers:** `min(.6, (UpgradeQTY 21 + KnowledgeBonusTOT 5 + Grid_Bonus 188) / 100)`. The old fact read it; the old solver ran the other two bonuses on an empty save, failed with `IndexError`, and reported a problem nobody saw.
- **The other refusals of W14:** Violet and Prisma Petal share a real cap (Prisma multiplier 5x, about 3.4x reachable). Heather Purple (2), Babby Blue (2), 5 Leaf Clover with Bright Cyan, Double Petal I and II, and Studious Spore sit under a `max` that keeps a value off a floor: no cap.

## Notes proposed

`live` = the page already says it. Levels are where the cap is met. "Prisma" = only once the bubble is a Prisma Bubble (2x, up to about 3.4x).

| System | Bonus | Note | State |
| --- | --- | --- | --- |
| Alchemy Bubbles | GIFTS ABOUND | Stops at 35% (grows toward 40) | live on the bubble page |
| | COOKIN ROADKILL | Stops at 80% for the lower cooldown, at 75 in one attack read | new; the 75's effect to be worded |
| | ALL FOR KILL | Stops at 25% (toward 40) | new |
| | NINJA LOOTER | Stops at 2x | new, Prisma |
| | ROYAL RICHES 50%, ANVILNOMICS 90%, ORANGE / GREEN / PURPLE / YELLOW BARGAIN 95%, STARTUE EXP 50% | Stops at … | Prisma; part live |
| | UNDEVELOPED COSTS | Shares a limit of 95% with the BARLEY BREW vial | live |
| | DOUBLE PAGEY | Shares a limit of 98% with Angelpin | new, Prisma, only just |
| | AFK EXPEXP | Shares a limit of 90% with Double Exp Scheme, Craps, Lazzzy Lootcrate, Double Exp, Biggie Hours Card | new |
| | LIL BIG DAMAGE | Mastery shares a limit of 80% (45% from bonuses) | new |
| | SAMPLE IT | Printer sample size shares a limit of 90% | new |
| | PROWESESSARY | Prowess shares a limit of 10% | new |
| Exotic Market | BETTER DAY II, BETTER NIGHT II 90; FREEXOTIC 50 | only with Organic Labels | live |
| | BUD COURIER | shares 100 with Pastel Yellow | live |
| Gaming Palette | Balmy Red 300; Zesty Green 75 (Bog Log); Lemon Yellow 82; Pastel Yellow 100 | as today | live |
| Minehead | Bettah Numbahs, Moar Moar Multi's, Always Adding, Crown Craze | as today | live |
| Sushi Station | **Bottomless Shakers** | Shares a limit of 60 with Shakin' It and the station's Knowledge bonus | **new** |
| | four Firelighters | none: no doubler can be put on them, so nothing passes their cap of 1 | removed |
| Jelly Operator | eight Cultivation upgrades, 8 together | as today | live |
| Stamps | Ball Timer Stamp | Stops at 10 hours (level 150, grows toward 12) | new |
| Spelunking Shop | Amber on the Rocks, Amber Be Here | Share a limit of 80% | new |
| Talents | Attacks On Simmer 25% (level 167), Blood Marrow 1.2% (294), Unending Loot Search 40% (134), Bricky Skin 95% (188), Eagle Eye 99% (196), Tenteyecle 4 seconds (400), Printer Go Brrr 70% | Stops at … | new |
| | Reroll Pls | Shares a limit of 60% with the guild's Craps | new |
| | Free Meal | No-consume food shares a limit of 90% with 5 bonuses; Pyrite Navette and BITE BUT NOT CHEW raise it, to 98% at most | new |
| Family bonus | MAESTRO | Stops at 5% (class level 500, toward 6) | new |
| Luminous Menagerie | boost "}x cheaper summoning upgrades per 50 upg LVs" | Stops at 50x (boost level 49) | new |
| | boost "Slow Roast Wiz starts at { sec" | Stops at 14,400 seconds | new |
| Cards, 7th tier only | Domeo Magmus 10%, Gilded Efaunt 100, Glowfish 20%, Chizoar 50%, Biggie Hours 20% | Stops at … | new; the 7th tier gives 10.5 / 105 / 21 / 56 / 21 |
| Summoning | Jeweled Cards | Stops at 15% (18 at max level) | new |
| | Vrumbi, Dodge Roll, I Frames | Share a limit of 80% dodge (Vrumbi units only) | new |
| Compass | Abomination Slayer XI | Stops at 50% | new |
| | Multishot, Tempest Accuracy III, Abomination Slayer XIV | Share a limit of 800% | new |
| Grimoire | Ribbon Winning | Shares a limit of 55% with the Deathbringer Pack (counts as 15) | new |
| Bubba | Uber Gifts | Stops at 400% (5x) | new |
| Coral Kid | upgrade 10, Time Elapsed on any AFK claim | Stops at 100% (level 400) | new |
| Killroy | "5% Chance for +1 Grade" | the game counts at most 2 | new; text and code differ, better with the text-and-code task |
| Equipment sets | Prehistoric Set | says 2x EXP in all World 7 skills; Research counts only 50% of it | new; same |

Penalties held off zero, as one question: Balance of Precision with Fibers of Absence (damage never below 1%), Beefy For Real with Balance of Pain (defence never below 5%, accuracy 10%), Maestro Transfusion with Balance of Proficiency (skill efficiency 1%). Here the cap helps the player.

**No cap that needs a note:** Royal Armory (Parchment Recycling caps at 75, reaches 50; the other `min(1, …)` only ask whether the upgrade is owned), Menagerie unlocks and missions, Arcade and Gold Ball Stamps (their cap is the value they grow toward).

## Left out

By the most each row reaches, before Prisma: 68 met, 29 matched exactly, 86 never reached, 117 with a bonus whose most no row says. The 117 were read by eye: companions, achievements, event items and super bits that are owned or not; combined stats bounded with the player's progress (mining and choppin time per action, attack speed, forge capacity 2 billion); and counts of slots. **Not settled:** Gallery slots (19), Trimmed Construction slots (8), Magnifiers (80), Research shapes (10), Harp strings (15), Fountain stack (50) and areas (16), Sprout Capacity (24), Cog inventory (120), boat travel minimum (15 minutes), Ninja Log (90%), stamp cost vials (90%). Each needs its rows' most before a note could be true.

5 cannot be run: two Laboratory rules and one snail rule that divide by the player's progress, two shrine or respawn rules on a local.

## The Menagerie question

- An upgrade's cost is `base x growth^level x boost`, with `boost = 1 / m^floor(level / 50)` and `m = min(50, 1 + boost level)`.
- From one block of 50 levels to the next the cost changes by `growth^50 / m`. It stops rising only where `growth^50 <= m`; at the most, 50x, that needs a growth of 1.081 or less.
- The slowest-growing repeatable summoning upgrades grow 1.12x a level (289x per 50 levels): 5.8x dearer each 50 levels even at 50x. **There is no such level.**

Reply for the issue:

> No, there is no level where that happens. The boost divides a Summoning upgrade's cost by its multiplier once for every 50 levels the upgrade has, and the multiplier stops at 50x (boost level 49), which the game doesn't tell you. The slowest-growing Summoning upgrades cost 1.12x more each level, which is about 289x more every 50 levels. So even with the full 50x, each 50 levels still cost about 5.8x more than the 50 before; most upgrades grow faster than that.
