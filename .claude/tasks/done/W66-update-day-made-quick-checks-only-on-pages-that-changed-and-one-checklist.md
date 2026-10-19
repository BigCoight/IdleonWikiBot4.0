# Task W66 — Update and publishing made quick: changed pages and subjects only, one checklist, commands for the scratch tools

**Model:** Sonnet 5.5 · **Size:** L · **Touches:** `core/wiki/update_checks.py`, `core/cli/wiki_update.py`, `core/cli/wiki_data.py`, `core/wiki/handover.py`, a new update-day checklist command, `docs/publishing-to-the-wiki.md`, the guide's update-day section

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## What the maintainer asked (2026-10-17)

> Make the update experience more streamlined. Including ONLY doing checks on the pages that actually changed. This is why I had the old system in the last bot. We cannot be wasting hours checking 3000 item pages for a single item that updates.

Build 1.23 took about 12 hours on the wiki side, and content was missed. The causes, measured that day (see `.claude/context/decisions/build-1-23-open-items.md` and `fact-breaks-build-1-23.md`):

- the pre-send render check parsed every reader of a data page (Item: about 105 minutes; W64 cut it to about 12 with one render per page, six at once, readers a changed row reaches plus a sample of 25);
- `wiki-data --only` built every subject before narrowing, so one failing subject blocked every page;
- facts that failed on the new build (`extract` says `failed`) built pages with nulls, and one was sent (Coral Reef, restored);
- stray files in `wiki/` blocked every send twice;
- what the build added and the bot does not read (new columns, new sections, missing pictures, renamed items) was found piecemeal, by readers.

## What it builds

1. **Checks only on pages that changed.** A data page's send checks only the pages showing a row that changed: the item page for a changed item, the article drawing a changed table, by the row's key. No sample of untouched pages; `--scan-all` stays for a full sweep. Ask the maintainer how the previous bot (3.0) tracked this, and match it where it fits.
2. **A send is never built from a failed fact.** A page whose subject reads a fact that failed is refused, naming the fact. Every other page still builds: one failing subject never blocks another (`--only` builds only what it names).
3. **Every send diffs every table, row and key against the live page** and shows that diff before the go; a change outside what the run expects is flagged.
4. **One update-day checklist** (`update-checklist --version N`, read-only), run straight after `update`:
   - sections, columns and rules the build gained that no model or repository reads (an artifact table growing from 15 to 17 columns is one line here);
   - facts that failed on the new build, with the nearest code (`extract` already prints it);
   - pictures the new rows name that the wiki lacks, matched to their sprites, ready for one `wiki-files` batch;
   - items, monsters and pages the game renamed, with the moves they need;
   - each data page that would change, with how many rows;
   - the pasted patch notes checked against the build (as `.claude/context/patch-notes-1.23-check.md` was).
5. **Guards**: `wiki/` refuses an article or a `data.json` at write time, not at the next send.
6. **The guide's update-day section**: capture, regenerate facts on main, checklist, fix models and facts, images in one batch, data pages in batches with the maintainer's go, articles last.

7. **Only changed subjects are built and sent.** A subject is rebuilt when a repository, section or fact it reads changed between the two builds (the update report names them); every other data page is left alone, without being built or diffed. The subject-to-repository map comes from what each subject reads, declared once and tested, so a subject reading something new is never skipped.
8. **Fact breaks found, explained and contained** (W64's record: `.claude/context/decisions/fact-breaks-build-1-23.md`):
   - the checklist lists every fact that read on the previous build and fails on the new one, with the code that changed (the nearest match `extract` prints, as a diff) and the pages that read it;
   - every repository's row count on the previous build against the new one: one that falls to zero or errors is listed (on 1.23, 17 of 471 did, three of them silently);
   - subjects read facts through one helper that records a problem and returns nothing, never `assert`, so a missing fact skips its own pages only;
   - `wiki-update` refuses a page whose fact broke, until the fact is fixed or the maintainer says to send without it;
   - the bot-core hardening in that record (completeness counts on `Each` pieces, `retired_in` facts, bounded-expression holes, the server snapshot in `update`) goes to the Master Architect as one message.

9. **A hotfix fast path**: a build that changes little is captured, its changed facts, subjects and pages handled, in under 15 minutes; the next hotfix is the test.
10. **Notes aimed at renamed rows**: the checklist lists every `TableNote` that matches no row on the new build, with the rename that caused it.
11. **Models that miss new columns**: the checklist names each model whose game table gained columns it does not read (the tier 7 artifact columns were missed this way).
12. **A standing update-day worker prompt**, kept ready in `.claude/prompts/`, whose brief is the checklist: no brief written on the day.
13. **One go per batch from a change list**: each batch of writes (data pages, pictures, moves) comes with a short readable change list; the maintainer approves the batch; the chain stops at its first failure.
14. **A two-minute review after each update**, kept in `.claude/context/updates/<build>.md`: what broke, what was slow, what was missed; the next update reads the last one first.

**Never automatic** (the maintainer, 2026-10-17): nothing here starts `update`, an extract or a wiki write on its own; every run is started by the maintainer or a worker they started.

The Master Architect's side (not this task): `update` rebuilding the previous build in parallel. Message it once this task's checklist names what `update` should hand over.

## Overrides the build contradicts

The checklist lists every override whose claim the new build contradicts: a row called filler or a placeholder that now has content, a count or position that moved, a name for a row that no longer exists. On 1.23, `spelunking` chapter 7 was still marked as the game's padding (`placeholder`) after the game filled it.

## The changelog is part of every update (the maintainer, 2026-10-19)

The bot's changelog pages (`Changelog/<build>/<repository>`, one per changed repository, as 1.20 to 1.22 have) were not published for 1.23: no step on update day named them. Put them in every update path: the guide's update-day order, `docs/workflow.md`, the standing update-day worker prompt and the checklist. The step is `wiki-changes <old> <new> --rebuild` (re-derived; the at-the-time comparison is refused for publishing), then `wiki-upload --tree changes` dry run, then `--upload` with the maintainer's go. With the parallel rebuild (the Master Architect's), the re-derivation `update` already does is reused, not run twice.

## Running beside W67

W67 (finishing 1.23) runs at the same time and edits many subjects. Build the send path, the checklist, the guards and the commands first; leave the changes that touch every subject (the read-fact helper replacing `assert`, each subject's declared reads) until W67 has merged, then merge `main` and do them. Never change how a send behaves under W67 mid-run: W67 sends from `main`.

## How it runs

1. **A short round**: how the previous bot tracked changed pages; the checklist's format.
2. **Build and test**, with the 1.22 → 1.23 change as the test case: the checklist lists what 1.23 actually needed (tier 7 artifact columns, the Menagerie, coins, artifact pictures, the two renames, the Coral rules and tiny cog facts).
3. **No wiki write** beyond dry runs, unless the maintainer gives a go.

## Acceptance

A send of one changed item checks that item's page and no other; a failed fact refuses its own pages only; the checklist on 1.22 → 1.23 lists everything above. **CHECK, DON'T RECALL.**

---

## Merged in: W59 — Scratch wiki tools made commands, and a sandbox writer


### Source

The Master Architect, from the maintainer (2026-10-14): `.claude/scratch/` is no longer committed (`.gitignore`, 570f721d). Seven files stay tracked only because the guide and `wiki/README.md` tell workers to use them. Move them into the package as real commands, point the docs at them, and remove them from scratch.

### What it builds

| Scratch file | Becomes (names proposed; agree in the round) |
|---|---|
| `W54/sandbox.py` | **`wiki-sandbox --write`**: new or replaced pages under `User:<account>/sandbox/`, each from a local file (`--page "<sub title>=<file>"`, several, or `--pages-file`). Without `--upload` it prints each title, size, and new or whose page it replaces, and writes nothing; `--upload` logs in through the bot's own login, saves, checks each save by revision (one retry on a DBQueryError), and records each page in the ledger (`core/wiki/ledger.py`) so `--delete` can remove it. Refuses any title outside the account's own sandbox. No `--yes` that skips the listing |
| `purge_embedding.py`, `null_edit_items.py` | **`wiki-purge`**: purge every page transcluding a template (`--embedding "Template:X"`), or null-edit them (`--null-edit`, for stored data such as the search image); dry run lists the count first |
| `refill_written.py` | a `wiki-cargo` subcommand (or a flag on the existing Cargo recreate path) refilling `WrittenSourceData` after a recreate |
| `card_check.py`, `w5_check_help.py` | **`wiki-check cards`** and **`wiki-check help`**: read-only, same output as today |
| `w5_help_index.py` | **`wiki-help-index`**: the notes-pages index on `Help:Bot Data/Notes`, dry run then `--upload` |

Each reuses the package's wiki client and login; none has a login of its own. Each has a test (no network: the client faked as the existing CLI tests do). Then the guide, `wiki/README.md` and `docs/publishing-to-the-wiki.md` name the commands, and the seven files are `git rm`'d.

### How it runs

1. **Question round, short**: the names above and anything the files do that a command should not (a hard-coded page list, a one-off fix).
2. **Build and test**, file by file. **No wiki write** in this task: every command is tried as a dry run against the live wiki only.

### Acceptance

- The seven files are gone from `.claude/scratch/`; nothing in the guide, `wiki/README.md` or `docs/` names a scratch file.
- `wiki-sandbox --write` dry-runs W58's four drafts (`wt-W58/.claude/context/drafts-W58/`) correctly.
- Touched tests pass; ruff and mypy clean. **CHECK, DON'T RECALL.**

---

## Also from issue #6 (read 2026-10-19)

- Why some repositories did not pick up new content on 1.23 (Spelunking's Chapter 7 among them): trace each to its cause (a fixed count, a range, a filter) and make the update-day checklist catch that kind of miss.
