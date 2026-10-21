# Task W82 — Faster updates: a profile, content caching, export and deciphering dispatched to workers

**Model:** Sonnet 5.5 · **Size:** M

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" section above all. **Lean**: fewest calls, batched scripts, short reports. This task may change the bot's extract, export and store code. **It does not touch `facts/`, `facts/shapes/` or the facts pass (`core/extract/facts_pass.py`, `facts.py`): W72 owns them while it runs; the facts pass is W83's.**

## Source

The maintainer, 2026-10-21: extraction faster through parallel cores without chewing through RAM: one coordinator distributing work to workers. Folded in from the update-speed note never sent (`.claude/context/for-the-architect-update-speed.md`, items 1 and 3).

## The work

1. **Profile first, a stop**: one `update` (or `extract`) of 1.23 timed stage by stage (sections, facts, export, deciphering, wiki pages) with peak memory per stage; the numbers to the maintainer before building. Items below that the profile shows do not matter are dropped.
2. **Content caching outside the facts**: each step's input fingerprinted (a section's bytes, a repository's input sections, a function's text for deciphering); a matching fingerprint from the last build reuses its output. A changed input always rebuilds; a reuse is listed in the run's report.
3. **Dispatch to workers, light**: export (one repository's input sections per worker) and deciphering (one function's text per worker) in a process pool, inputs sent as small picklable pieces, never a parse tree; worker count capped by measured memory. Output byte-identical to a serial run (a test).
4. **One shared extract for worktrees**: worktrees read main's `generated/` read-only by default instead of extracting again; a worktree that changes extraction says so and extracts its own.
5. **`update` rebuilds the previous build in a second process** alongside the new build's extract.
6. Faster JSON (`orjson`) at the section and export read/write points if the profile shows JSON time.

## Acceptance

The profile before and after on 1.23, with each stage's time and peak memory; identical output; tests check invariants. **CHECK, DON'T RECALL.**
