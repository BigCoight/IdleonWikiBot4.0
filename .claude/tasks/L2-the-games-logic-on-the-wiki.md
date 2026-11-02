# Task L2 — The game's logic on the wiki, named, by system, with its changes

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts", "Go easy on the wiki's server" and "Design on sandbox copies" sections above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-23: name the game's logic functions descriptively, categorise them, and put them on the wiki, for power users who want the code itself; with changelogs for the logic.

## What exists

- `logic --version N` deciphers the game's code: on 1.24, 191 functions holding 1,802 rules, written to `exported/<v>/logic/<Function>.md` and `_rules.json`.
- Names: the game's own (`MenagerieStuff.LumiGainRate`); `overrides/names/logic_ids.toml` resolves 19 lookups to game text (the crucible bonus, for one).
- The changelog words each changed rule (W91: tree diff, a retuned factor named with its buff or nerf, the game's text quoted).
- Places (`repos/places.py`, `overrides/layout/places.toml`) put repositories in a world and system.
- The History design (`decisions/history-design.md`) and its backfill (W84) give each page a History of what changed per build.

## The work

- **Names drawn, not typed, where the game gives one.** A rule tied to game text (a bonus row, a description) takes that text. A rule a repository or fact reads takes the field it fills. A rule with neither gets a name in an override checked against every build, with its evidence. Report how many rules fall to each route.
- **Categories drawn.** A function's system from places where its rules map to one (`Breeding` to World 4 Breeding). The catch-all functions (`ArbitraryCode`, `RunCodeOfType`, …) are split rule by rule.
- **Only rules behind a game value.** Engine plumbing (`CreateDmgPixel`, `CommaNotation`, `AdjustImgInst`, …) stays off the wiki. The test for a rule is drawn from the code (what calls it, what it returns), not a hand list: ask the maintainer, shown on real rules.
- **Pages for power users.** One data page per system and a module drawing it, at a page per system (`Logic/<System>`, Title Case). Each rule shows its name, the game's own name, the formula as the logic pages write it (resolved ids kept), what it reads and what reads it (linked to other rules), and its game text. Rules link to each other and to the subject pages that use them.
- **Logic changelogs.** Every logic page carries its History in the shape W80 designed, one entry per build that changed a rule, worded as the changelog words it (W91). The changelog's changed rules link to their logic pages. Backfilled over every archived build, as W84 does for data.
- **Kept current by `update`.** The logic data pages are among what `update` builds; a send is a `wiki-update` like any other, with a go.

## Open questions (ask, shown on real rules)

- The page layout: a page per system, or per function. Show both on Breeding and Summoning.
- How the formula is shown: the logic pages' Python-like form, with collapsed long rules.
- Where the names that need typing sit, and what evidence each needs.
- Publishing game code: the maintainer's go at the first page.

## Acceptance

Every rule behind a game value is on a logic page, named, with its system and its History; no rule names a hand-typed value; the changelog links to them. Tests check invariants (every published rule has a name and a system; no plumbing rule published). **CHECK, DON'T RECALL.**

This task was W94: its branch `task-W94` and worktree `../wt-W94` keep that name.
