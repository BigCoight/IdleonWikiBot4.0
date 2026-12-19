# Task T6: make a full update run take minutes, not an hour

**Model:** Opus · **Effort:** `high` · **Size:** L.
- Profiling is mechanical. The work left is deciding which caches are safe to reuse, which reruns are safe to narrow, and which steps are safe to run side by side, without ever serving stale output.
- It touches the step runner, the export cache, the changelog and the slowest facts, each with a test.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Why

A full `update` on 1.27 took about 50 minutes, and every fix meant another full pass. Step times measured during 1.27:

| Step | Time |
| --- | --- |
| changelog | 720 s |
| images | 432 s |
| checklist | 207–482 s |
| report | 260–290 s |
| wiki changelog | 272 s |
| wiki data | 204 s |
| pictures | 192 s |
| logic | 155–192 s |
| export | 142–172 s |
| extract | 146 s |
| facts | 106–116 s (`god_rank_terms` alone 96 s) |

The causes:
1. **The changelog re-derives the previous build** from its archived bundle with today's code, though that build is already exported.
2. **Reruns are too broad.** A step reruns when any module it imports changes. Widely imported modules (`facts/_core/rules.py`, `core/wiki/rule_formula.py`) rerun export, logic, changelog and everything downstream.
3. **Steps run in sequence** where they don't depend on each other: images, logic, report and checklist.
4. **A few slow facts and repositories.**

## The work

1. **Profile** one full `update --force` on the newest build. List the top costs by step and by function, and write the table into the task log.
2. **Changelog reuse.** Compare against the previous build's stored export wherever the code that produced each repository hasn't changed since. Key it per repository, through the export cache's existing fingerprint. Re-derive only the repositories whose code changed. `--at-the-time` keeps its current meaning.
3. **Narrower reruns.** Fingerprint each step, and each repository within export, by the code it actually reaches. A changed shared module reruns only the steps and repositories whose own output can change. A test edits one repository's code and asserts only it and its readers rerun.
4. **Parallel steps.** Run the independent steps side by side, within the machine's cores, with output order unchanged and each step's log kept separate.
5. **Slowest facts.** Speed up the top three facts by time (`god_rank_terms` first) without changing their values. A test compares old and new output on a cut.
6. **Promote a branch's overlay.** Add a command that moves a merged branch's overlay (`generated/branches/<branch>/sections/<v>`, `exported/<v>` and `latest/`) into main's `generated/`, where every step's recorded code hash matches main's code. Then `update` on main reruns nothing that the branch already ran.
7. **Send checks.** `wiki-update` lists every reader of each data page from the wiki on every run (3,383 readers took 131 s for ItemRecipe on 1.27). Go straight from the changed rows to the pages that show them, through the bot's own row-to-page map, and list all readers only where no map exists. Otherwise keep the reader lists between runs, refreshed by the wiki's recent changes.
8. **Targets:** under 10 minutes for a full run on the newest build, and under 3 minutes for a rerun after a one-repository edit. Report the before and after times.

## Out of scope

Wiki sends. Any change to what the outputs contain: they must stay byte-identical before and after, and a check compares them.
