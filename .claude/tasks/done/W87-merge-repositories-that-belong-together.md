# Task W87 — One combined repository per thing, composed from the source repositories

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports. This task may change repositories, models and their readers: it fixes the bot side and the wiki side together.

## Source

The maintainer, 2026-10-22: repositories split for no reason are one thing to every reader (Arcade Bonus, Arcade Bonus Cost and Arcade Level Step are one bonus each). Decided in discussion:

- **Compose, not merge.** The **source repositories** stay small: one game table or one code fact each, so a break stays contained (W72's facts across builds and W83's per-fact homes depend on that). A **combined repository** per thing joins its sources by key into one row with every field.
- **Readers see combined repositories only.** The changelog, History and the bonus lists never show a source repository; subjects read the combined one. The export and the app (`/catalogue`) keep the sources visible as building blocks.
- **Names are the thing's**: `ArcadeBonus`, `Talent`, `JadeEmporiumUpgrade`. The old names stay as aliases, so archived exports and stored changelog history still resolve.
- **A pattern first, then wide.** The pattern is agreed with the maintainer on a few groups before any other system is done.

Earlier pass: bot Task 9 (`tasks/done/09-make-parent-repositories-after-the-3-0-fork.md`). Today: 495 repositories over 101 systems; 58 systems hold three or more (The Caverns 36, Construction 17, Dungeons 16, Gaming 16, Items 14, Enemies 13, Sneaking 13, Breeding 12, Talents 11, Spelunking 11).

## The work

1. **The pattern, a stop.** Build the combined repository in the library (a declared join of sources by key, every field kept, a source missing on a build reported, never filled), and apply it to the pilot groups: **Arcade** (Arcade Bonus, Arcade Bonus Cost, Arcade Level Step → `ArcadeBonus`), **Talents** (TalentRepo, TalentDetailRepo, ActiveTalentRepo, TalentEnhancementRepo and the code facts adding a field per talent → `Talent`), **Jade Emporium** (upgrade, order, rules), **Items** (the item row, its detail and its specific fields). Show the maintainer, on real rows, the combined rows, how the changelog and History read them, and the export. Agreed before going wide.
2. **Wide**: an audit of every system for groups keyed by the same thing (same place system and key space; cost, step, fill, rule and fact tables beside their rows; `core/tools/reports/repo_overlap.py`), listed for the maintainer, then combined.
3. **Readers move**: subjects, the changelog's and History's stored-change keys, the bonus lists and places read the combined repositories; sources are marked as sources (hidden from changelog and History, shown in export and app). Aliases in `overrides/names/renamed.toml`.
4. **No loss**: for every combined repository, on every archived build, each field each source published is present with the same value; export, bonus lists and data pages identical apart from grouping.
5. W84 builds the backfills on the combined repositories; its join-by-key step is this task's combined repositories.

Data sends only where a page's rows change shape, each with a dry run diffed against live and the maintainer's go.

## Order

After W85 (it changes Arcade's reward repositories); before W84.

## Acceptance

The pattern agreed on the pilot groups; every system combined or left apart with its reason; readers on combined repositories; sources hidden from changelog and History; aliases complete; the no-loss check passing on every archived build. **CHECK, DON'T RECALL.**
