# Task W59 — Scratch wiki tools made commands, and a sandbox writer

**Model:** Sonnet 5.5 · **Size:** M · **Touches:** `core/cli/` (new commands or subcommands), `core/wiki/`, `tests/`, `.claude/standards/wiki_editing.md`, `wiki/README.md`, `docs/publishing-to-the-wiki.md`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

The Master Architect, from the maintainer (2026-10-14): `.claude/scratch/` is no longer committed (`.gitignore`, 570f721d). Seven files stay tracked only because the guide and `wiki/README.md` tell workers to use them. Move them into the package as real commands, point the docs at them, and remove them from scratch.

## What it builds

| Scratch file | Becomes (names proposed; agree in the round) |
|---|---|
| `W54/sandbox.py` | **`wiki-sandbox --write`**: new or replaced pages under `User:<account>/sandbox/`, each from a local file (`--page "<sub title>=<file>"`, several, or `--pages-file`). Without `--upload` it prints each title, size, and new or whose page it replaces, and writes nothing; `--upload` logs in through the bot's own login, saves, checks each save by revision (one retry on a DBQueryError), and records each page in the ledger (`core/wiki/ledger.py`) so `--delete` can remove it. Refuses any title outside the account's own sandbox. No `--yes` that skips the listing |
| `purge_embedding.py`, `null_edit_items.py` | **`wiki-purge`**: purge every page transcluding a template (`--embedding "Template:X"`), or null-edit them (`--null-edit`, for stored data such as the search image); dry run lists the count first |
| `refill_written.py` | a `wiki-cargo` subcommand (or a flag on the existing Cargo recreate path) refilling `WrittenSourceData` after a recreate |
| `card_check.py`, `w5_check_help.py` | **`wiki-check cards`** and **`wiki-check help`**: read-only, same output as today |
| `w5_help_index.py` | **`wiki-help-index`**: the notes-pages index on `Help:Bot Data/Notes`, dry run then `--upload` |

Each reuses the package's wiki client and login; none has a login of its own. Each has a test (no network: the client faked as the existing CLI tests do). Then the guide, `wiki/README.md` and `docs/publishing-to-the-wiki.md` name the commands, and the seven files are `git rm`'d.

## How it runs

1. **Question round, short**: the names above and anything the files do that a command should not (a hard-coded page list, a one-off fix).
2. **Build and test**, file by file. **No wiki write** in this task: every command is tried as a dry run against the live wiki only.

## Acceptance

- The seven files are gone from `.claude/scratch/`; nothing in the guide, `wiki/README.md` or `docs/` names a scratch file.
- `wiki-sandbox --write` dry-runs W58's four drafts (`wt-W58/.claude/context/drafts-W58/`) correctly.
- Touched tests pass; ruff and mypy clean. **CHECK, DON'T RECALL.**
