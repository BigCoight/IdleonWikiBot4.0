# Task W87 — Merge repositories that belong together

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports. This task may change repositories, models and their readers: it fixes the bot side and the wiki side together.

## Source

The maintainer, 2026-10-22: a pass at merging repositories that are split for no reason (Arcade Bonus, Arcade Bonus Cost and Arcade Level Step are one bonus each). The earlier pass is bot Task 9 (`tasks/done/09-make-parent-repositories-after-the-3-0-fork.md`: parents over sections, parents over one section's entries, metadata rows, pairs from code). Since then: W75 gave every repository a place (area → system → subsystem), W77 named section entries, W76 added cost repositories beside their rows, and `core/tools/reports/repo_overlap.py` reports overlapping repositories.

## The work

1. **Audit, a stop**: every pair or group of repositories that describes the same rows, read three ways: the same place system and the same key space (index or name); a repository that only adds columns to another's rows (`*CostRepo`, `*LevelStepRepo`, `*FillsRepo`, `*RulesRepo` one-row tables beside their system); and `repo_overlap`'s report. For each group, on real rows: what it would become (one repository, a parent with children, or left apart with the reason). The maintainer agrees the list before any merge.
2. **Merge the agreed groups**: one repository per thing, its rows carrying every field the parts held; models merged; every reader (subjects, facts, changelog, bonus lists, export, places) moved to it. Old names map to new in `overrides/names/renamed.toml`, so the changelog's stored changes, History and the export still find their rows (W80's two-layer rule: a restructure only redraws).
3. **Prove nothing was lost**: for every merged group, on every archived build, each field each old repository published is in the new one with the same value; the export, the bonus lists and the data pages build identically apart from the grouping.
4. W84 (the backfills) builds on the merged repositories; the changelog's join-by-key step there shrinks to what this task did not merge.

Data sends only where a page's rows change shape, each with a dry run diffed against live and the maintainer's go.

## Order

After W85 (it changes Arcade's reward repositories); before W84.

## Acceptance

The agreed groups merged, every reader on the new repositories, renamed mapping complete, the no-loss check passing on every archived build. **CHECK, DON'T RECALL.**
