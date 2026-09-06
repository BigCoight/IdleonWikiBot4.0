# The marks in a description, and which of them a page can fill

**Measured 2026-09-06 on 1.21, while putting the spelunking shop on the wiki.**
Every count below is from `generated/sections/1.21`, counted inside sentences
rather than over the raw JSON, so the braces of the file itself are not in them.

The wiki asked for this: three rows of the shop table read `xx more amber`,
because the bot writes `x` for a mark it cannot fill and the game's own sentence
already had an `x` after it.

## What a mark is

A description ships with marks where the running game puts numbers. Six of them,
across twenty-odd sections:

| Mark | Count | What it stands for |
|---|---|---|
| `{` | 4,004 | the per-level bonus |
| `}` | 967 | **section-specific** — see below |
| `$` | 207 | a running total |
| `#` | 93 | a count of the player's own |
| `^` | 35 | a count of the player's own |
| `~` | 24 | a running total |

`@` separates lines and is not a number.

**`{` is the same thing everywhere** and the bot already fills it. `^` and `#`
are always the player's own tally — *"You have ^ Discoveries"*, *"You've found #
of these so far"* — and can never be a page value.

## Why this is a task and not a patch

**`}` does not mean one thing.** Five sections, five readings:

| Section | Sentence | `}` is |
|---|---|---|
| `TalentDescriptions` | `pulling in up to } monsters` | a second per-level value |
| `TalentDescriptions` | `hit a 2nd time for }% damage` | a second bonus |
| `StarQuests` | `Progress:{/}` | the target |
| `SummonUPG` | `Total bonus: +}%` | a running total |
| `NinjaInfo`, `Research` | `}x more damage` | a multiplier, `1 + bonus/100` |

Only the last of those holds for spelunking, where all four `}` uses are the
multiplier. A rule read off one section and applied to the other twenty would
put a wrong number on nine hundred descriptions.

**The number behind a mark comes from a named function, and the function is
per-section.** For the shop it is `Spelunk("ShopUpgBonus", t, i)`:

```python
if i == 1: return SpelunkUpg[t][4] * save.Spelunk[5][t]   # bonusPerLevel x level
```

so the *rate* is always the per-level bonus the page already prints. Then
`ShopUpgBonus(t, 0)` adjusts that total at fixed indices, and **whether a mark
can be filled depends entirely on which adjustment it lands in**:

```python
TOT[7]  = 15 + b/(250+b)*45     TOT[25] = 1 + b        # pure arithmetic
TOT[19] = max(10, 50 - b)       TOT[38] = 20 + b       # a page can say these
TOT[0]  *= players' Spelunking levels                  # a save can say these
TOT[44] *= GrandDiscoveries_Total                      # a page cannot
```

Indices 0-3, 8-10, 44-46, 54-56 and 59-61 multiply by the save. The rest do not.

## The shop rows this settles

Sayable, with the arithmetic the bundle gives:

| Row | Sentence | Fills with |
|---|---|---|
| 19 `Less Taxes` | `Lose only $% of your loot` | `50 - {`, never below 10 |
| 25 `Duplicate Elixirs` | `equip $ of the same elixir` | `1 + {`, capped at 5 |
| 38 `Nova Blast` | `a $% chance of hitting` | `20 + {` |
| 6 `Overstim Meter` | `+$% bonus Amber` | `30 + {` |
| 18, 22, 49, 65 | `}x more ...` | `1 + {%` |
| 21 `Deep Pockets` | `on Depth 7, drop $x more` | `1 + 7 x {%` |

Not sayable, and why:

| Row | Sentence | Why |
|---|---|---|
| 5 | `regen rate is $/hr` | `StaminaRegenRate` reads the save |
| 7 | `a ~% chance of dropping Amber` | `15 + b/(250+b)*45`, plus two other upgrades |
| 27, 28, 43 | `1 in $ chance` | the drop chances read `save.Spelunk[4]` |
| 40 | `the $ that does #x Damage` | the best tool you own |

**The wiki's hand-written table is wrong on three of these**, so it is not a
source to copy: it prints Nova Blast as `(1/Lvl)%` and drops the base 20; it
gives the Toll Tunnel rate without its floor of 10; it gives Duplicate Elixirs
without its cap of 5.

## The shape it wants

Generic, because twenty sections have the same problem:

- **A mark vocabulary**, in one module. What each mark is, and its rendering with
  no save behind it. `{` and `@` stay for the presentation layer -- how a page
  writes a per-level bonus is the page's business, and the wiki's shape is
  `'''(N/Lvl)'''`.
- **`overrides/tables/readouts.toml`**, keyed by section, row and which
  occurrence of the mark. An entry rewrites a readout mark into an expression
  written in the game's own marks -- `38` becomes `20 + {` -- so nothing above it
  has to know a page's formatting. The bundle expression is quoted beside each
  entry, as `spelunking_amber.toml` quotes `AmberDenominator`.
- **Default to `x`.** A section nobody has done keeps exactly the behaviour it
  has now, and a row whose function reads the save is written down as unsayable
  rather than left looking undone.
- **A repository that refuses** when a named index no longer holds the row it
  was written for, the way `AmberRepo` refuses an upgrade that stops naming a
  colour.
- **Published beside the raw description, not instead of it.** The Cargo
  `Description` stays the game's sentence, marks and all; a second field carries
  it with the readouts resolved. A page that wants the sentence whole keeps it.

## One question for the maintainer

Where a readout genuinely cannot be filled, the bot writes `x` -- the wiki's own
convention, from `1 in x`. Next to the game's own multiplier `x` that reads
`xx more amber`. Either a different placeholder for the unfillable number, or
the mark's clause is dropped the way the hand-written table dropped it.
