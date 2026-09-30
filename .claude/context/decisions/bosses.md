# Boss pages from game data

Read for task W18. Measured on the live wiki and build 1.22, 2026-09-30. The
inventory, the code trace and the question round are `notes/W18-questions.md`.

---

## Which pages

**The six `{{Boss}}` articles** (Amarok, Efaunt, Chizoar, Massive Troll,
Kattlekruk, Emperor) **and the four world bosses' spawn tables** (Dilapidated
Slush, Mutated Mush, Domeo Magmus, Demented Spiritlord). The `Category:Bosses`
pages are W15's and are not touched.

## All six bosses are released

Massive Troll, Kattlekruk and the Emperor are fought on 1.22. The brief's
"bosses 4–6 are unreleased" and W15's "filler rows" describe only what the
fights do not read: `BossDetails` row 5, and the damage lists of rows 3–5.

## Values: the game's, at the fight

The page publishes what the fight uses, with the rule that reaches it:

| Boss | Health | Defence | EXP | Hit on the player |
| --- | --- | --- | --- | --- |
| Amarok, Efaunt, Chizoar | `BossDetails[b][0][d]` | `BossDetails[b][1][d]` | `BossDetails[b][2][d]` | own list `BossDetails[b][4+d]`, before the player's defence |
| Massive Troll | `BossDetails[3][0][d]` | `BossDetails[3][1][d]` | `BossDetails[3][2][d]` | none: a hit ends the round (`Minigame_over`) |
| Kattlekruk | `BossDetails[4][0][d]` × 100 / 2,500 / 1,000,000 | `BossDetails[4][1][d]` | `BossDetails[4][2][d]` | its Biggole Mole minions (`w5b6`, 25,000); a mole alive 15 s heals it 1.5 / 2 / 2 % of its health |
| Emperor | 135e12 × 1.52^showdowns won | see below | see below | 10 % of the player's max HP (at most 9,999,999), ignoring defence; heals the Emperor 2 % of its health |

`EnemyData`'s health, defence and EXP for the 18 boss monsters are corrected to
the same; `MonsterDefinitions`' figures for them are not read by any fight.

Where the page and the game disagree, the game wins: Amarok's Normal health
(60,000) and damage, Efaunt's Normal health (4,000,000), Chizoar's third list
(seven values), and Efaunt's "Kick", which the game does not ship, is dropped.

## The Emperor

**One difficulty.** The door raises the difficulty for bosses 0–4 only.
`Boss6B` and `Boss6C` are not fought and get no section. Its single drop table
carries all three Emperor cards, as the game gives them.

**Defence and EXP** are read from Kattlekruk's slot: `BossInfo[4][2]` and
`BossDetails[4][2][BossInfo[4][0]]`, Kattlekruk's at the difficulty last chosen
at its door (2,500 / 5 / 25; 20 M / 700 M / 2 B). **They are left out** of
the infobox, and the slot-sharing goes to the developer list.

**Showdowns are drawn from the game**, folded into W18: showdown, health
(135e12 × 1.52^(n−1)) and reward (`EmperorBonusRepo`, `EmperorBon[2][(n−1) mod
48]`). The table replaces `{{#invoke:Emperor_Bonuses_Table|generate_table}}` on
the Emperor article, which computes 1.35e15 × 1.7^n. The table starts collapsed, as the one it replaces
did (the maintainer's choice).

## Drops

The three rows the page and the game disagree on follow the game (Amarok
Radiant rolls no DropTable2; Efaunt Chaotic Ripped Tunic ×3; Chizoar Blighted
Mystery Upgrade Stone II). The portal crystals the kill handlers splice into
the drops in code are drop rows, every difficulty, quantity 1: Galaxial
Amethyst (Chizoar), Magma Geode (Massive Troll), Spirit Diamond (Kattlekruk),
Gem to W7 (the Emperor, as the game names it). They replace the articles'
`{{Sources/datarow}}` lines.

**A kill rolls the drop list three times** (`GenerateMonsterDrops(1, key)`
three times in each kill handler), then adds the crystal once. Rows keep the
game's per-roll chance, the figure the item pages show; each tab's caption says
the list is rolled three times per kill, and the crystal is a row "once per
kill".

**The Emperor's kill rolls `MonsterDrops.Boss6`**, not `Boss6A`: Chaotic
Emperor Card 0.0005 and Sovereign Emperor Card 0.0001. A code fact records the
key each kill rolls, and the Emperor's drops and the cards' item sources use it.

**Merit-gated extras are conditional rows**, once per kill: the boss's key at
World 1 merit 5 ("Bosses can now drop Boss Keys") level ÷ 25, bosses 1–5; a
gem at World 2 merit 5 ("World bosses can now drop gems") level ÷ 12, while
`OptionsListAccount[195]` is under 600, all six. The kill's second gem roll
needs level ÷ 12 above a random number plus 0.85, which the merit's maximum
level cannot reach.

**A boss gives no Master Classes drops.** The class roll runs in the monster
death path on the dying actor's own id, and in a boss fight the actors hit are
the boss's parts (`BossPart`, `EfauntArm`); the reward is the kill handler's.
The boss monsters' `EnemyData` rows carry no coins, Weakness or class drops
(W15 gave Chizoar to the Emperor four class rows each).

## Where it lives

- `core/wiki/subjects/boss.py` writes **`Module:Bosses/data.json`**: per boss,
  per difficulty, the fight's stats, keys, attacks (damage from the game,
  names from `boss_attacks`, marked the wiki's), the world-boss spawn
  schedules and the Emperor's showdowns.
- **`Module:Bosses`** and **`Template:BossInfobox`**, new, draw the infobox:
  one section per difficulty with the existing `(boss)`, `(Chaotic boss)` and
  `(Nightmare boss)` images.
- Drops stay in `EnemyDrops` (W15). `{{EnemyDropTable}}` gains `id=`, so a boss
  draws one tab per difficulty monster.
- `Template:Boss` and `Module:Boss` are left in place, unused by the six
  articles.

## Repositories and code facts

**W18 builds what it needs**: `BossDetailRepo` extended with the fight's rules
(Kattlekruk's multipliers, the Emperor's health formula, each boss's hit), the
crystal splices, and the world-boss spawn formulas.

## World-boss spawn schedules

Each is `min(cap, ⌊(days − 3)^p⌋)` bosses on a day counter; every typed row on
the wiki matches:

| Boss | Counter | p | Cap | Code |
| --- | --- | --- | --- | --- |
| Dilapidated Slush | `OptionsListAccount[96]` | 0.55 | 10 | @8587530 |
| Mutated Mush | `OptionsListAccount[98]` | 0.5 | 8 | @8521513 |
| Domeo Magmus | `OptionsListAccount[225]` | 0.5 | 6 | @22892379 |
| Demented Spiritlord | `OptionsListAccount[226]` | 0.5 | 6 | @18935034 |

## Attack names are the wiki's notes

The game ships each boss's damage as a list with no names; no attack name of
Amarok, Efaunt, Chizoar, the Troll or Kattlekruk occurs in the code, and which
position a name belongs to is the editors' identification. **The bot publishes
the damage by position alone**; the names are notes on `Data:Boss Notes`
(`{{TableNote|attacks|<boss> <n>|name=...}}`, or `<boss> hit` for a boss that
hits by a rule), which `Module:Bosses` shows in place of "Attack N" and says
are the wiki's. The page is seeded word for word from each article's typed
`AttackList`; Efaunt's "Kick" (no eighth value in the game) and the Emperor's
"NULL" are not carried. The Emperor's five attack lines are the game's own
shouts, and the Emperor article's Dialogue section keeps them.

## Beyond the brief

**A new Bestiary** (confirmed by the maintainer, filed by the architect, not
built in W18): `Bestiary/Table` draws its rows by DPL from `{{InfoEnemy}}` and
`{{Boss}}`, which W15 and W18 retire; it would be rebuilt from `EnemyData` and
`Module:Bosses/data.json`.
