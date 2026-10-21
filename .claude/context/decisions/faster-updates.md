# Faster updates: decisions

The maintainer, 2026-10-21, after the 1.23 profile (extract 406 s, export 121 s, deciphering 66 s):

- **Cache place:** `generated/cache/export/`. A stored export is reused only when the content of every section, code fact, repository and package source file it read is unchanged; two stored exports per repository are kept (the latest build and the one before it). Reason: reuse across builds is the point, and the one before the latest is what `update` rebuilds to compare.
- **Worker count:** min(cores - 1, half the free memory / per-worker peak); `--workers N` overrides, 1 is one process.
- **Resource pass in a second process:** accepted. Reason: it takes about a fifth of extract, reads only the bundle and the pak, and writes sections nothing else in extract reads.
- **Shared extract for worktrees (item 4):** dropped unless a re-measurement says otherwise. Reason: with extract at about 6 minutes and export at 30 s to 1 minute, a worktree's own extract is no longer the cost it was.
- **Dropped by the profile:** faster JSON (no JSON time among the top entries of any stage); deciphering in workers (a worker repeats the 23 s parse, so the gain is under 30 s of about 590); caching of the facts and resource passes (their input is the whole bundle, which changes every build).
