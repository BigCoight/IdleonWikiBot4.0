# Page fixes from issues 6 and 9 (2026-11-10)

## Unread bonuses (Skilling Bonus Notes hand rows)

- A list whose bonuses a stat already holds draws that stat (`stat=`); its hand rows go. Skill AFK takes `stat=All Skill AFK Gains`.
- A hand row duplicating a read bonus goes; anything it adds becomes that bonus's `note=` (Ender Captain onto The Endercaptain).
- Multipliers on a declared total (`[[total]]` in `bonus_terms.toml`) are declared on it as factor terms; the obol accumulator gets its own total. This holds until every factor is read from the game, added one at a time until no term is unresolved.
- The resolver records every term it cannot place as unresolved; the missing sources are then added.
- An effect no stat holds becomes a stat from its own code rule, once: a stat multiplier appears in one place across all pages, never repeated.

## Tiny Cog Tiers

- The "With the Menagerie unlock" column is left out where owning the unlock changes no tier's chance without a start bonus (from 1.24 the unlock raises a cap no climb reaches). The article says the unlock matters only with a start bonus.

## Issue 13 items (confirmed by the maintainer, 2026-11-11)

- W8 also takes three items of issue 13, each with its own sandbox and go: the character `梦` stripped from bonus tables where game markup is stripped; Talent Book Library's Fury Relic row reading its per-tier value (`+25 per tier`); the calculator input clear of the card chips in every GameTable card view, built on the live module with a revid guard.

## Unread bonus rows (confirmed by the maintainer, 2026-11-12)

- Rows the game applies only in event code (Giant's Eye, Fluorescent Flaggies, Acme Anvil, Shiny Snitch, Cannoli) stay as hand rows, each with a generated note that it applies where the event happens.
- A row the game never applies (Geared for Success: achievement 163 is read nowhere) stays, noted as not applied by the game. Redox Rates is applied (`WorkbenchStuff("PlayerBuildSpd")` reads talent 131 through `TalentDescriptions[131]` and `SkillLevels[131]`) and is read through a talent source.
- Genetic Splicing becomes the stat "Genetic Upgrade Cost" and Salt Lick bonus 7 the stat "Worship Tower Defence Points", both drawn on their lists.
- The `stat_formulas` fact reads `TowerStats`; Carbon and Slow Roast are read through "Wizard Tower Damage".
- `TaskRepo` gains a `position` field; Come 'ere Critters is read through a Tasks source.
- Laboratory line width reads `Lv0` as a working term; the forge gets a source with hand-kept names, checked against each build.
- Per-skill AFK rows (AFKeylogging, The Big Comatose) leave the shared list, which notes they apply to specific skills.
- Rows still untraced follow these rulings; one that fits none is asked.
