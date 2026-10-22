# Task W86 — Game text against effect: Dreamcatcher, Pit O' Pages, Killroy, Nobisect; Killroy's tables from the game

**Model:** Opus · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all ("game text against game effect"). **Lean**: fewest calls, batched scripts, short reports. This task may build repositories and facts: it fixes the bot side and the wiki side together. W70's detector (`core/bonuses/text_effect.py`, `overrides/names/text_effect.toml`) and note library (`core/wiki/effect_notes.py`) are the tools.

## Source

- Issue #2, Part 4: the Sailing artifact **Dreamcatcher** says it adds chests to the loot pile limit, but it seems to add none, or fewer than the text says. The Royal Guardian talent **Pit O' Pages** says it works on all characters, but only the character itself gets it.
- Issue #2 (awaiting investigation): in **Killroy's Slaughterhouse**, upgrades such as "boosts the drops of Masterclasses" and "boosts EXP gain for all World 7 skills" show 1.42x where the code applies 1.042x. Also: every table on that page from game data, drawn through a module.
- Issue #8 (bug): on Divinity, **Nobisect's Blessing** shows `+{50 per level} All Skill Efficiency`; the maintainer reads +5 per level in game. The game's table holds `blessingPerLevel: 50`; find what the code applies.

## The work

1. **Trace each in the game's code**: what the text claims, what the code applies, the rule that does it. Measure, never assume (Nobisect's table value may be divided where it is used; Killroy's may be a percentage read as a multiplier).
2. **On the wiki**: the applied value shown, the game's text kept, a generated note on the mismatch (W70's rule); each case judged in `text_effect.toml` so the update checklist reports a new one.
3. **For Lava**: each case written up on issue #2 (what the text says, what the code does, the code location), with the maintainer's go before posting.
4. **Killroy's Slaughterhouse tables** from game data through a module (the page's hand tables replaced, articles edited once with a go), built on the repositories.

Every write with a dry run diffed against the live page and the maintainer's go.

## Acceptance

Each case traced with its code location, shown correctly on the wiki with a generated note, and written up on issue #2; Killroy's tables drawn from game data. **CHECK, DON'T RECALL.**
