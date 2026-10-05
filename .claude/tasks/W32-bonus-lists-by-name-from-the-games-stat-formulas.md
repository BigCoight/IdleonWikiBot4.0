# Task W32 — Bonus lists by name, from the game's stat formulas

**Model:** Opus · **Size:** L · **Touches:** `repos/misc/stat_bonus_repo.py` and `core/bonuses/` (rebuilt on the decoded formulas), a new subject module and data page, a new `Module:Bonuses` and `Template:BonusModifiers`, the editor page of bonus texts, every page that uses `Template:Skillingbonus`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**
**This task builds its own repositories and code facts** (the maintainer,
2026-10-05: it sees the wiki, so it can test whether the repository captures
everything).

## What the maintainer asked

> polish up the `{{Template:Skillingbonus}}` so that it's still manual, but
> allow for a more streamlined way to call upon each bonus so users would still
> manually manage the text, but somehow reduce the amount of redundancy if they
> can call upon known values that are shared across multiple instances of this
> template
>
> `{{BonusModifiers|title=Glimbo Bonuses|bonuses=Glimbo Insider Trading Secrets, Glimbo BOGO Offer, Glimbo Coupon}}`
>
> I think we can use StatBonusRepo to generate these things, but I dont think
> StatBonusRepo is at the point where it can do it well. [...] 33 is too few
> bonuses, there should be way more

Decisions, 2026-10-05:

1. **One text per bonus, overwritable, through the link module**
   (`Module:Autolink`). A per-page addition is allowed and **must use notes**
   (`Module:Notes` / `TableNote` on the page's notes page).
2. **This task grows `StatBonusRepo`**, and checks it against the wiki's
   lists. **Not text matching on descriptions**: the game's stat formulas and
   code facts are decoded, and the repository is built from them.
3. **Calculators are a later phase**, not this task.
4. **Replace every use of `Template:Skillingbonus`**, including pages that
   are not skills (Glimbo's Swap Meet, Drop Rate, Coins).

## What there is, measured 2026-10-05

- **`Template:Skillingbonus`** (91559) builds a tabber of
  `Template:Skillingbonus/<Skill>` subpages plus `/General` and a stat tab;
  `Template:Skillingbonus/head` (80508) opens a hand-typed wikitable. About
  **1,117 rows on 54 pages** (not counting user sandboxes):
  - the largest are the `/Construction` (85), Drop Rate (68), `/Mining` (65),
    `/Breeding` (53), `/Cooking` (53), `/Choppin` (51), `/Fishing` (51) and
    Coins (43) pages;
  - name cells come in many forms (`{{TalentIcon|…}}`, `{{ItemDisplay|…}}`,
    bare files, colours), so how often a bonus repeats is the first
    measurement, not a figure here.
- **`StatBonusRepo`** (`repos/misc/stat_bonus_repo.py`): 33 topics from the
  hand-written vocabulary `overrides/names/bonus_topics.toml`, matched by
  words in repository text (`core/bonuses/match.py`). It has no Mining,
  Choppin, Fishing or Catching efficiency, power or speed at all.
- **The decoded formulas**: `generated/exported/<v>/logic/` (191 pages), e.g.
  `SkillStats.md` has 37 rules (`MiningEfficiency` reads
  `StampBonus("BaseMinEff")`, `SkillStats("AllBaseSkillEff")`,
  `GoldFoodBonuses("MiningEff")`, the Post Office's `MinEffPct`…), and
  `TalentCalc.md`, `Divinity.md` and the others name what feeds each stat.
- **`Module:Autolink`** (97939): links the wiki's terms in text, from
  `Data:Autolink`. **`Module:Notes`** (98192): the notes mechanism, 2,974
  pages.
- Free titles: `Template:BonusModifiers`, `Module:Bonuses`, `Data:Bonuses`.

## What it builds

1. **`StatBonusRepo` from the formulas**: for each stat the game computes
   (every `SkillStats` rule, drop rate, damage, the AFK gains, and the rest
   the logic pages name), each term of its formula is followed to the rows that
   supply it (a stamp, a golden food, a talent, a card, a box, a bubble…), so
   the repository lists every bonus that feeds the stat, with its source
   repository and key. The word-matching route goes.
2. **The bonus texts**: one editor-owned page holding each bonus once: name,
   category link, icon and text, written by people, linked through
   `Module:Autolink`. A text can be overwritten for one list; a per-page
   addition is a note.
3. **`{{BonusModifiers|title=…|bonuses=A, B, C}}`**, drawn by `Module:Bonuses`
   through `Module:GameTable`. Whether a list can also be called by stat (every
   bonus the repository says feeds Mining Efficiency) is shown as a question.
4. **The check**: every row on the 54 pages is matched to a bonus the
   repository knows; what the wiki lists and the formulas do not, and what the
   formulas have and no list mentions, are reported for the editors.
5. **Every `Skillingbonus` use replaced**, page by page with the maintainer's
   go, the existing texts seeded into the bonus page once (a bonus with
   several wordings is shown for a choice).

## How it runs

1. **Read-only, a stop**: the 1,117 rows parsed and matched to names; the
   stats the formulas compute and what feeds each; the coverage both ways;
   the bonus page's shape and the template drafted on the sandbox at 375 px
   and desktop.
2. **The repository and facts**, named by Task 8's rule, with docstrings.
3. **The pages**, with the maintainer's go per set.

## Open questions

1. A list by names only, or also "every bonus feeding stat X" from the
   repository?
2. Where the texts live: one `Data:Bonuses` page, or one page per area?
3. A bonus whose wording differs between today's pages: which wins?

## Later (not this task)

Calculators: a bonus that is a known game row shows `{N per level}` and a
level box from the data, beside the editor's text.

## Coordination (W30, W31 and W32 run together, 2026-10-05)

The dispatch prompt's COORDINATION section is the rule: who owns each shared
file, that a request to the owner waits for the answer, and that every message
copies the wiki agent. In short: **W31** owns `Module:GameTable` and the
notes modules, and W32 publishes no table until W31's GameTable change is
live; **W32** owns `core/bonuses/`, `StatBonusRepo` and `bonus_fields.toml`,
and W30 tells it each new field that states a bonus; **W30** owns Minigames'
Darts table and its new repositories.

## Added 2026-10-05: the curves belong to the repositories and the systems' own pages

> Surely w32 has permission to do both. I want to make sure on their
> respective pages, these per levels are also accounted for

From `.claude/context/state/bonus-lists-residue.md`:

1. **The repositories hold the curves.** Every curve `Module:Bonuses` finds
   itself (from a page module's rule such as `exotic_curve`, `palette_curve`,
   `_kid_curve`, or a fill repository read beside the system) moves into the
   system's repository as a field, read from the game's formula, so the bonus
   list and the system's page read the same field. This task builds them
   (repositories and facts are allowed).
2. **`Module:PerLevel` writes the missing kinds**: `add` with an `x2`, and
   `reduce`, with the gadget's matching formulas; the 10 talents whose
   scaling it cannot write today are drawn.
3. **Each system's own page shows the same per-level values.** For every
   system whose bonus rows now carry a curve, a fixed amount or tiers, its own
   page (talents, stamps, bubbles, the Caverns systems, palette, Coral Kid,
   sigils, gemstones, Divinity…) draws the bonus to the per-level standard
   (`{N per level}`, a level box) from the same repository field. A page that
   already does is checked against the bonus list's value at three levels;
   one that does not is listed and drawn.
4. **The totals read from progress** (Caverns totals, card set stars, crops
   found, summoning wins, gambit points, tome points) stay `X` where the game
   fills them from a save, per the standard, and are named in the report.

## Acceptance

- `StatBonusRepo` is built from the decoded formulas, with no description
  matching, and covers every stat the logic pages compute.
- Every `Skillingbonus` row is accounted for: drawn from the bonus page, or
  named with why not.
- No page that used `Skillingbonus` renders an error at 375 px or desktop.
- **CHECK, DON'T RECALL**: every count above re-read from its source.
