# W18 — boss pages: inventory, trace and design (Part 1)

Measured 2026-09-30 on build 1.22 (`49a106e5ea60`, Steam build 25394689) and
the live wiki. Read-only. Offsets are into that build's `N.js`.

## The pages

`Template:Boss` is on exactly six articles. None of them is categorised by the
article; the template adds `Category:World Bosses`.

| Article | Last editor | Bytes | Infobox | Wiki-only sections |
| --- | --- | ---: | --- | --- |
| Amarok | Rpgmakeracevx, 2025-02-26 | 5,680 | 3 difficulties, 7 attacks | intro, keys list, Tactics (2,505 bytes) |
| Efaunt | Kiokurashi, 2025-02-12 | 11,425 | 3 difficulties, 8 attacks | intro, keys list, Tactics and 7 strategy subsections |
| Chizoar | Kiokurashi, 2025-02-12 | 3,478 | 3 difficulties, 5 attacks | intro, keys list, Tactics |
| Massive Troll | Eleven, 2025-11-23 | 7,196 | 3 difficulties, 1 attack at 0 | intro, keys list, Tactics (4,808 bytes) |
| Kattlekruk | SplatPixel9, 2025-06-08 | 4,540 | 3 difficulties, 1 attack | intro, keys list, Mechanics, dialogue rows |
| Emperor | Acecow, 2026-01-26 | 3,059 | Normal only, attack `NULL` / 0 | intro, Tactics, Bonuses (`Module:Emperor_Bonuses_Table`), Dialogue (3 tables) |

Each page but the Emperor's ends with one `{{Sources/datarow}}` for its portal
crystal (`SpecialText=Any Difficulty`).

`Category:Bosses` holds Baba Yaga, Biggie Hours, Dr Defecaus and King Doot, all on
`{{EnemyInfobox}}` since W15. The four world bosses (Dilapidated Slush, Mutated
Mush, Demented Spiritlord, Domeo Magmus) keep one typed HTML table each: the
spawn schedule (days waited against bosses spawned), not stats or drops.

**`EnemyData` already holds all 18 boss monsters** (W15), with
`MonsterDefinitions` values: `wolfA` 25,000 health, 105 defence, 12,000 EXP.
The fight does not use those (below). `EnemyDrops` holds their drops (10–14 rows
each).

## Where the fight's numbers come from

The boss door (`_event_BossDoor2`, @4857727) sets `BossInfo[b][1]` to
`BossDetails[b][0][d]` (health) and `BossInfo[b][2]` to `BossDetails[b][1][d]`
(defence), `d` the chosen difficulty, and takes `BossDetails[b][3][d]` keys. The
difficulty can be raised for bosses 0–4 only. Each boss scene's `init` then sets
`BossHP` and the hit parts' (`BossPart`, `EfauntArm`) defence. The kill gives
`BossDetails[b][2][d]` EXP. Damage is `BossDmgValuesZ[i]`, loaded from
`BossDetails[r][4 + d]`, and reaches the player through
`MonsterDamage(value × HurtPlayerDN)` (`DealDmgToPlayer`, @4413472): it is the
base hit before the player's defence. `MonsterDefinitions`' health, defence and
EXP for the 18 boss monsters are not read by any fight.

| Boss | Health at the fight | Defence | EXP at the kill | Damage list loaded |
| --- | --- | --- | --- | --- |
| Amarok (0) | `BossInfo[0][1]` (init @20756191) | `BossInfo[0][2]` | `BossDetails[0][2][d]` (@4756617) | own, at the door (@4857706) |
| Efaunt (1) | `BossInfo[1][1]` (@21397941) | `BossInfo[1][2]` | `BossDetails[1][2][d]` (@4766855) | own (@21417753) |
| Chizoar (2) | `BossInfo[2][1]` (@22140603) | `BossInfo[2][2]` | `BossDetails[2][2][d]` (@4777504) | own (@22152040) |
| Massive Troll (3) | `BossInfo[3][1]` (@22734160) | `BossInfo[3][2]` | `BossDetails[3][2][d]` (@4867542) | **Chizoar's**, `BossDetails[2][4 + BossInfo[2][0]]` (@22752291) |
| Kattlekruk (4) | `BossInfo[4][1]` × **100 / 2,500 / 1,000,000** by difficulty (@18558637) | `BossInfo[4][2]` | `BossDetails[4][2][d]` (@4875615) | **Chizoar's** (@18570172) |
| Emperor (5) | `Thingies("Boss6HP")` = **135e12 × 1.52^showdowns won** (`OptionsListAccount[369]`, @10850165) | `BossInfo[4][2]`: **Kattlekruk's slot** | `BossDetails[4][2][BossInfo[4][0]]`: **Kattlekruk's row at Kattlekruk's last difficulty** (@4883471) | **Chizoar's** (@19328923) |

`BossDetails` row 5 (Emperor) is read by no fight scene. Rows 3–5's damage lists
are read by nothing. Amarok's row carries three more lists (`180, 400, 200, 150,
250, 500, 330`) that no code indexes. The section is unchanged across every
archived build.

**The brief's "bosses 4–6 are unreleased" does not hold on 1.22.** All three are
fought: scenes, kill handlers, drops, cards and tasks exist, and the Emperor's
showdown counter scales him. Only their damage lists and the Emperor's row are
unused.

## Every typed number against the game

| Page | Field | Page | Game at the fight | |
| --- | --- | --- | --- | --- |
| Amarok | health N / C / R | 30,000 / 8,000,000 / 100,000,000 | **60,000** / 8,000,000 / 100,000,000 | Normal differs |
| Amarok | defence, EXP | 5 / 1,350 / 8,000; 15,000 / 400,000 / 50,000,000 | same | |
| Amarok | damage Normal | 29, 50, 32, 35, 40, 100, 35 | **50, 70, 50, 35, 100, 150, 90** | 6 of 7 differ |
| Amarok | damage C, R | 650 … 1,000; 3,650 … 5,000 | same | |
| Efaunt | health N / C / G | **1,000,000** / 30,000,000 / 400,000,000 | **4,000,000** / 30,000,000 / 400,000,000 | page's Normal is `MonsterDefinitions` |
| Efaunt | defence, EXP, damage (7) | — | same | |
| Efaunt | 8th attack "Kick" | blank / 4,000 / 40,000 | the game ships 7 values | wiki only |
| Chizoar | health, defence, EXP, damage N / C | — | same | |
| Chizoar | damage Blighted | 5 values | 7: adds **50,000, 33,000** | page drops two |
| Massive Troll | health, defence, EXP | 80 M / 350 M / 2 B; 2,500 / 5 / 25; 750 K / 30 M / 1 B | same | |
| Massive Troll | damage | "Talk no Jutsu" 0 | Chizoar's list | |
| Kattlekruk | health | 1e11 / 2.5e12 / 1e15 | same (1e9 × multiplier) | |
| Kattlekruk | defence, EXP | 2,500 / 5 / 25; 2e7 / 7e8 / 2e9 | same | |
| Kattlekruk | damage | "Defend me My minions!" 25,000 | Chizoar's list | 25,000 not in the game's lists |
| Emperor | health | 2e14 | **1.35e14 × 1.52^n** | page is `MonsterDefinitions` |
| Emperor | defence, EXP | 600; 12,000 | Kattlekruk's slot | page is `MonsterDefinitions` |
| Emperor | damage | `NULL` 0 | Chizoar's list | |

Keys typed in the articles' prose (1/5/30, 1/5/40, 1/5/50, 1/5/60, 1/5/70)
match `BossDetails[b][3]`.

Wiki-only numbers in prose that the game contradicts, left to editors: Amarok's
healing totem "heals 1250 health in normal and 750K in Chaotic"; the game heals
max health ÷ 121 / 21 / 11 per tick (@20748654): 496 / 380,952 / 9,090,909.

## Drops against `MonsterDropRepo`

88 typed rows compared, difficulty by difficulty. 85 match in item, chance and
quantity. Three differ:

| Page | Tab | Page | Game |
| --- | --- | --- | --- |
| Amarok | Radiant | DropTable2, 2 rolls | not rolled (only DropTable3) |
| Efaunt | Chaotic | Ripped Tunic 0.4 × **1** | 0.4 × **3** |
| Chizoar | Blighted | Mystery Upgrade Stone **I** 0.03 | Mystery Upgrade Stone **II** 0.03 |

The portal crystals: Amarok and Efaunt carry Desert Topaz and Glacier Quartz in
`MonsterDrops` (chance 1, every difficulty). Chizoar, Massive Troll, Kattlekruk
and the Emperor do not; their kill handlers splice the crystal into the drop
list in code: `Crystal3` Galaxial Amethyst (@4782367), `Crystal4` Magma Geode
(@4868781), `Crystal5` Spirit Diamond (@4876805), `Crystal6` "Gem to W7"
(@4884566, the Emperor). The wiki types the first three as `{{Sources/datarow}}`
and has nothing for `Crystal6`.

## Design (for the questions below)

- **Data.** Each boss monster's row in `Module:Enemy/data.json` gains a `boss`
  block: boss, difficulty, keys, the fight's health, defence and EXP with the
  rule that reaches them, and the attacks (damage from the game, names from
  `boss_attacks`, marked the wiki's). `EnemyData`'s health, defence and EXP for
  the 18 boss monsters become the fight's. The block is read from the JSON:
  only the boss articles read it, so no new Cargo table.
- **Infobox.** `{{EnemyInfobox}}` draws a boss as today's `{{Boss}}` does: a
  panel of three sections (Normal, Chaotic, the third's own name), each with
  the existing `File:<Boss> (boss).png`, `(Chaotic boss)`, `(Nightmare boss)`
  image, health, EXP, accuracy, keys, attacks with damage and defence for zero
  damage (`Module:DefenseCalc`, as `Module:Boss` does), and the card.
- **Drops.** `{{EnemyDropTable}}` on a boss draws one tab per difficulty,
  looked up by monster id (the Chaotic and third monsters have no article).
- **Articles.** `{{Boss …}}` → `{{EnemyInfobox}}`; the `<tabber>` of typed rows
  → `{{EnemyDropTable}}`. Intro, keys prose, Tactics, strategies, Mechanics,
  Bonuses and Dialogue stay word for word.

Sample, Amarok Normal, as drawn: health 60 K, EXP 15 K, defence 5, accuracy
2.5 / 7.5, keys 1 Forest Villa Key, Fireball 50, Stomp 70, Rock Spikes 50,
Spike Traps 35, Sword Swing 100, Uppercut 150, Rocketfist 90.

## Questions

1. **Pages.** The six `{{Boss}}` articles only (recommended). The world bosses'
   leftover tables are spawn schedules, a different subject; the
   `Category:Bosses` pages are W15's and done.
2. **Infobox.** A boss form of `{{EnemyInfobox}}` (recommended: one template,
   one data source, and `EnemyData` already holds the monsters), or `{{Boss}}`
   kept and fed from data.
3. **Values that disagree.** The game's value at the fight, with the rule that
   reaches it (recommended), and `EnemyData` corrected to the same.
4. **Bosses 4–6.** Publish health, defence and EXP for Troll and Kattlekruk
   from the game, and the Emperor's health as the formula; leave out the
   damage of all three and the Emperor's defence and EXP, which the code takes
   from Chizoar's and Kattlekruk's slots; those go to the developer list
   (recommended).
5. **Repositories.** W18 extends `BossDetailRepo` and adds the code facts:
   Kattlekruk's multipliers, the Emperor's formula, the damage row each scene
   loads, the crystal splices (recommended).
6. **Drops.** The three differing rows follow the game; the crystal splices
   become drop rows (Galaxial Amethyst, Magma Geode, Spirit Diamond) replacing
   the `{{Sources/datarow}}` lines; the Emperor's "Gem to W7" is held until
   asked (recommended).
