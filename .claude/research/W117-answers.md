# Research answers (build 1.25)

Each section is one GitHub comment. Code is quoted from the 1.25 bundle, with `a.engine.getGameAttribute(X)` shortened to `X` and `c.asNumber(...)` dropped.

---

## #9: Left Hand of Learning does not raise Cooking EXP (1.25)

**What the game says.** Talent 42, Left Hand of Learning: a Maestro-line character's higher skill levels raise the other characters' EXP in those skills. Voidwalker's upgrade says it "also applies for you, and gives double its bonus to you specifically".

**What it does.** The talent's values sit in `CalcTalentMAP[42]`, a list of **nine** slots, filled for skills `Lv0[1]` to `Lv0[9]` (Mining to Worship). Cooking is `Lv0[10]` and has no slot:

```
CalcTalentDLz = []; for (s = 0; 9 > s;) s++, CalcTalentDLz.push(0);
...
for (s = 0; 9 > s;) { r = s++;
  if (Lv0[r+1] < PlayerDATABASE[CalcTalentDT1].Lv0[r+1])
    CalcTalentDLz[r] = ArbitraryCode5Inputs(TalentDescriptions[42][1][2], ..., SkillLevels[42], 0, 0) }
CalcTalentMAP[42] = CalcTalentDLz
```

Each skill's EXP formula reads slot skill − 1: Mining `[42][0]`, Smithing `[1]`, Choppin `[2]`, Fishing `[3]`, Catching `[5]`, Trapping `[6]` and Worship `[8]`. Cooking reads `[42][9]`:

```
"CookingEXPmulti"==e ? max(.1, SkillStats("AllSkillxpMULTI") * (1+VaultUpgBonus(60)/100) * (min(...,1)
   + (SkillStats("AllSkillxpz") + (CalcTalentMAP[42][9] + (MealBonus("CookExp") + ...)))/100))
```

`[42][9]` is past the end of the list, so it is `undefined`, and `asNumber` turns that into 0 (`null==e ? 0 : ...`). The Voidwalker branch (`2*ArbitraryCode5Inputs(...)` for the Voidwalker itself) fills the same nine slots. So a Voidwalker with the highest Cooking level gives no Cooking EXP to anyone, not even itself.

**The fix.** Make the list ten slots long and loop to `10 > s`. Otherwise drop Cooking from talent 42 and say so in the text.

---

## #9: Which bosses count toward the daily 150 gem drops

**The client has no 150 limit.** No daily cap on gems from monsters exists in the game's code: nothing on any gem path is compared with 150. `GenerateMonsterDrops` rolls a gem from a drop list. Picking it up puts it in `CurrenciesOwned.Gems`, which is added to `GemsOwned` on the next load. Nothing in these steps counts or caps anything:

```
-1 != _[0].indexOf("PremiumGem") || -1 != _[0].indexOf("Timecandy")
   ? randomFloat() < _[1] * pow(TotalStats("Drop_Rarity"), .2) ? MonsterDropDN = 1.271001 : MonsterDropDN = 0
...
1.271001 == MonsterDropDN && (MonsDropDL2[1] = floor(max(1, randomFloatBetween(-.55, 1.35 * _[2]))))
```

The one block at pickup is the cheat flag (`OptionsListAccount[68]`), which stops all free gems. If a 150-a-day limit exists, the server applies it, and it cannot be read from the build.

**What drops gems from monsters** (`MonsterDrops`, 1.25): each direct entry rolls once. `DropTable13` holds `PremiumGem` at chance 1, quantity 4.

| Monster | Entry |
| --- | --- |
| King Doot (`babaMummy`) | PremiumGem 0.75 ×5, DropTable13 0.5 |
| Biggie Hours (`babaHour`) | DropTable13 0.4 |
| Dilapidated Slush (`mini3a`), Mutated Mush (`mini4a`), Domeo Magmus (`mini5a`), Demented Spiritlord (`mini6a`) | DropTable13 0.5 |
| `GiantMobzz69` | DropTable13 1 |
| Dungeon chests `ChestA1` to `ChestC6` | PremiumGem 0.05 to 0.8 |
| Event monsters (`loveEvent2`, `EasterEvent1/2`, `springEvent2`, `fallEvent1/2`, `anni4Event1`, `anni5Event1`, `cropfallEvent1`, `luckEvent1`) | PremiumGem 0.2 to 0.3 |

---

## #9: Atom Collider unlock order (1.25)

**What the page says.** On the Atom Collider page, the heading over the later atoms reads: "The atoms below open one at a time, in this order, one for each of: Compass (Magnesium Atom), Compass (Aluminium Atom), Jelly Operation, Minehead, Sushi Station and Luminous Menagerie".

**What it does.** The collider counts sources. It never pairs a source with an atom:

```
"AtomsAvailableAtAll"==e) return round(11 + (min(1, CompassBonus(47)) + min(1, CompassBonus(58))
   + min(1, JellyOperation("RoG_BonusQTY",17)) + min(1, Minehead("BonusQTY",7))
   + min(1, SushiStuff("RoG_BonusQTY",22)) + min(1, MenagerieStuff("UnlockOwned",16))))
```

The list shows the first `AtomsAvailableAtAll` atoms in index order: 11 Magnesium, 12 Aluminium, 13 Silicon, 14 Phosphorus, 15 Sulfur, 16 Chlorine. Any one source opens Magnesium, any two also open Aluminium, and so on. The six sources are right, but "in this order, one for each of" is wrong. Owning only the Minehead bonus opens Magnesium, not Silicon. The list order is also off: it puts Jelly before Minehead, but Silicon (the Minehead atom) comes before Sulfur (the Jelly atom).

**The fix (page).** The heading on the Atom Collider page (`atom_collider.py`, `atom_rows`) should read: "Each of the following opens the next atom, in any order: …".

---

## #9: Upgrade Vault upgrades whose description does not match the code (1.25)

The bonus is `VaultUpgBonus(t)`: `LV × UpgradeVault[t][5]`, multiplied by `1 + VaultMastery/100` for the upgrade's band. A fixed list of upgrades is left out of every band:

```
32==t||1==t||6==t||7==t||8==t||9==t||13==t||33==t||36==t||40==t||42==t||43==t||44==t||49==t||51==t||52==t
||53==t||57==t||61==t||89==t||64==t||70==t||73==t||74==t||76==t||79==t||85==t||86==t||88==t ? LV*UV[5]
: 0==t ? (LV*UV[5] + max(0,LV-25) + max(0,LV-50) + max(0,LV-100)) * (1+VB(32)/100)
: 60==t ? (... Cooking Knowledge's steps ...) * (1+floor(LV/25)/5) * (1+VB(61)/100)
: 32>t ? LV*UV[5]*(1+VB(32)/100) : 61>t ? ...*(1+VB(61)/100) : 89>t ? ...*(1+VB(89)/100) : 0
```

| # | Upgrade | Text | What the code does |
| --- | --- | --- | --- |
| 19 | Happy Doggy | +{% Dog Happiness | Nothing reads `VaultUpgBonus(19)`, so it has no effect. |
| 0 | Bigger Damage | +{ Damage | Each level past 25, 50 and 100 adds 1 more, up to +4 a level past 100. |
| 10 | Weapon Craft | All crafted weapons give +{% more damage | Added as `.4*VB(10)` to the damage percent sum, next to Bribes 30 and 20. That is 40% of the shown value, and it is not tied to crafted weapons. |
| 39 | Active Learning | }x more Class EXP from monsters | Added to a percent sum with card 20 and the family bonus (`1+(Fam[40]+Card20+VB39)/100`). It is not a separate multiplier. |
| 46 | All Armoured Up | All equipment gives }x more DEF | Added to the DEF percent sum with `AlchBubbles.DefPct` and card 15. It is not a multiplier on equipment DEF. |
| 1, 6–9, 13, 33, 36, 40, 42–44, 49, 51–53, 57, 64, 70, 73, 74, 76, 79, 85, 86, 88 | | | No Vault Mastery raises these. Whether the in-game highlights agree has to be checked on the vault screen. |

The other upgrades I checked do what their text says. That includes the "}x" multipliers not listed above (Stamp, Statue, Kitchen, Bubba, Bits, Slab and Crop Evo), each read as `×(1+VB/100)`. Teh TOM is read as `min(1500, VB(57))`, a cap its maximum of 1000 never reaches.

**The fix.** The Upgrade Vault page needs notes for upgrades 19, 0, 10, 39 and 46. The game's own texts for 19 and 10 are bugs for #2.

---

## #2: Small Green Mushrooms jiggling on TV Outpost (1.25): not in the code

TV Outpost is map 152, scene `xSpaceA2`. The scene places three actors: a background, a static background and one Scenery actor playing the animation `Colosseum`. Every world's colosseum map has that same actor (GrasslandsB, zDesertCalmB, ySnowA2, wLavaA2, vSpiritA2). No code names map 152 or `xSpaceA2` when spawning monsters, and no `CreateMonster("mushG", …)` runs there. Code creates Green Mushrooms only for quests (Picnic Stowaway, and Bill Brr on map 112) and as the default card or pet display. So the mushrooms are most likely drawn in the World 4 frame of the `Colosseum` Scenery animation, which is an image in the pak, not code. Next step: render that Scenery sprite's frames from the 1.25 pak.

---

## #2: Gud EXP Stamp applies, but adds to Class EXP instead of multiplying it (1.25)

**What the game says.** `StampA43`, Gud EXP Stamp: `classxp,decay,…,{}%_Class_EXP_Multi`.

**What it does.** `StampBonusOfTypeX("classxp")` is summed into `ExpGainLUK6`, which `ExpMulti(0)` (Class EXP) adds into its percent sum:

```
... + (OptionsListAccount[421] + (StampBonusOfTypeX("classxp") + (Thingies("FriendBonusStatz",1,0) + ...))) ..., DNSM.ExpGainLUK6 = i
...
(... + (getbonus2(1,55,-1) + DNSM.ExpGainLUK6)) ... )/100 + 1)
```

The stamp does raise Class EXP, but only as one more percent in the sum, next to the Iron Set, the Friend bonuses and companions 47, 111 and 128. It is not a multiplier of its own, which is what "Class EXP Multi" claims.

**The fix.** Change the text to "+{}% Class EXP", or multiply `ExpMulti(0)` by `1 + StampBonusOfTypeX("classxp")/100`.

---

## #2: Bubba's dice go down after Sooshi Megaflesh (1.25)

**What the game says.** Megaflesh 4: "+1 Dice rolled, +5 max sides per Dice, and worser rolls are ignored".

**What it does.** After each roll, the new dice (`_GenINFO[152]`) replace the saved ones (`Bubba[4]`) unless the new multiplier is lower. Both multipliers are **rounded to whole numbers** before they are compared:

```
_DN1 = round(Bubbastuff("Dice_Multi",0,99)),   // the new roll
_DN2 = round(Bubbastuff("Dice_Multi",0,0)),    // the saved dice
_DN1 < _DN2 && 1 == Bubbastuff("MegafleshOwned",4,0) || (Bubba[4][0..7] = _GenINFO[152][0..7])
```

`Dice_Multi` returns `1 + Bubba_Dice/100`, where `Bubba_Dice` is the product over the dice of `min(die,6) + max(die-6,0)/2.5`. A saved 2.4x and a new 1.6x both round to 2, so the worse roll replaces the better one. The guard only holds the saved dice when the new roll is at least a whole step lower. The only other code that writes `Bubba[4]` is the reset on Bubba upgrade 8, which sets every die to 0.

**The fix.** Compare the unrounded values: `Bubbastuff("Dice_Multi",0,99) < Bubbastuff("Dice_Multi",0,0)`.
