# Task W30: the early builds' page names, and History's release

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M. Mechanical steps in a fixed order over finished parts. **Needs W27, W28 and W29.**

**Read [`.claude/WORKER.md`](../WORKER.md) first**, then the design, [`history-design.md`](../context/decisions/history-design.md): it is signed off and is the spec. This task is section 7's E; sections 1 and 6 say what is released and in what order. **Lean:** fewest calls, batched scripts, short reports.

## The work

1. `core/cli/wiki_build_names.py` and the names in `overrides/`: the 167 early changelog pages move to their `0.x` names, each leaving a redirect.
2. The data pages (82 systems, 256 entity pages).
3. The module, the template and its styles.
4. `core/cli/wiki_history_calls.py`: one call per article, about 2,650 edits, a little over 2 hours at 3 seconds a write. It resumes where it stopped and never adds a second call.

## Rules

- Nothing is written to the wiki, sandbox included, without the maintainer's go in the session: a dry run, the ask, then the write.
- A question the design does not answer goes to the maintainer with real rows; the design is not reopened.
- **Each of the four steps has its own go.** A failed step stops the rest; never pipe a write through a command that hides its exit code.
- Before step 2, measure the include size of the largest articles with the new data.
- Before step 4, make the calls on one article of each kind and check them first.

## Done when

- Every article in section 1 has its History and no script error, checked over all of them, and old changelog addresses redirect.
