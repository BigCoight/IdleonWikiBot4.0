# Task T3: sends stop on new problems, unread game data and a stale picture index

**Model:** Opus · **Effort:** `medium` · **Size:** M.
- Three checks in the send path, each a design choice about where it hooks in.
- Each built once in the shared machinery, with a test.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean:** fewest calls, batched scripts, short reports.

## Why

On 1.26, three kinds of miss went unseen until a wiki editor reported them:

1. **A recorded problem nobody read.** `MenagerieMissionRepo` wrote "Research entries (52, 53, 54, 55) hold [34, 34, 34, 33] values; only the first 33 are read" to `problems.json`. The repository's rows did not change, so the changelog and the `wiki-update` dry run both said "unchanged", and the 34th mission never went out.
2. **Game data that changed but no repository's output followed.** That was the same case, seen from the section side: `Research[52..54]` grew by one entry, and no export changed.
3. **A stale picture index.** `generated/exported/<v>/pictures.json` is untracked and built only by `wiki-pictures`. Main's copy was built before a `row_pictures.toml` rule changed. The dry run then offered to send three Alchemy shop rows back to old pictures, and quietly left nine Bonuses entries without theirs. Nothing warned.

## The work

1. **New problems hold a send.**
   - `wiki-update` (dry run and `--upload`) compares the build's `problems.json` with the previous build's.
   - Every new problem is listed beside each data page that reads the repository that recorded it, using the existing reader and page maps.
   - Those pages are held, as Arcade and Caverns are held today, until the problem is fixed, or accepted in a tracked file (one line each, naming the problem and why it stands).
   - A problem that was already present in the previous build does not hold.
2. **Changed but unread.**
   - For each build, list the sections and section entries (by their `section_index` name) whose raw value changed since the previous build, while no repository reading them changed its export.
   - Write the list to the build's changelog as its own part.
   - The `wiki-update` dry run prints the count, and the entries for any repository a page reads.
   - It must have caught `Research[52..54]` on 1.26: test it with a cut of those entries on 1.25 and 1.26.
3. **A stale picture index refuses.**
   - The picture index records what it was built from: the build, a hash of every picture-rule file it reads (`row_pictures.toml` and the rest), and the time of the wiki file list it used.
   - `export` and `wiki-update` refuse a stale or missing index and name the command that rebuilds it.
   - A worktree reads its overlay's index the same way.

## Rules

- Extend the existing send, changelog and picture machinery (`core/wiki/`, `core/diff/`, `core/cli/wiki_pictures.py`); no parallel copies. Search `docs/library.md` first.
- Nothing here writes to the wiki.
- Tests use cuts, not build numbers.
- Run the touched tests, ruff and mypy; never the whole suite unasked.

## Done

- Each check has a test, and the three 1.26 cases above would each have been stopped.
- A dry run on main for 1.26 reports cleanly: no new holds beyond the accepted list, and the index is current.
- `export` reads no picture index, so only `wiki-update` refuses a stale one.
- READY to the master session, with the branch and head.
