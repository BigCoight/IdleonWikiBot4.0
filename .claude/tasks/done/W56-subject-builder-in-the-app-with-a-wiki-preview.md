# Task W56 — Subject builder in the app, with a wiki preview

**Model:** Opus · **Size:** L · **Touches:** `core/app/` (a subject builder page on Task 31's job runner and layout), `core/cli/new_subject.py` and `wiki-preview` (shared code, not rewritten), `docs/adding-a-wiki-table.md`, `docs/app.md`, `tests/`

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) and [`docs/adding-a-wiki-table.md`](../../docs/adding-a-wiki-table.md) first.** **Blocked until bot Task 31 merges** ([brief](31-app-foundation-jobs-progress-and-a-commit-button.md)): build on its job runner, layout and navigation (the Wiki group). Python only: no npm, no build step, no JavaScript libraries; hand-written JavaScript in the page. **Lean**: fewest calls, short reports.

## What the maintainer asked (2026-10-14, through the Master Architect)

Make a wiki subject from repositories through a GUI, with a preview of how the table will render on the wiki. The maintainer: that part is the wiki's job. The bot side is Task 31 (foundation) and Task 32 (update day; `wiki-update`, `wiki-files` and the changelog publisher from buttons).

## What there is

- `new-subject <Subject> --repo <Repo>` (`core/cli/new_subject.py`) writes the subject module with one column per model field, row 0's value beside each and a first-guess kind; a test; the notes page's first text; the `_pages.json` entry; the publishing doc row. `--section` writes the model and repository first. Nothing is overwritten.
- `wiki-preview <Subject> --upload` checks pictures, publishes the data page, writes `User:<you>/sandbox/<Subject>` with one call per table.
- Choosing each column's kind from the value beside it is "the part only a person can do".

## What it builds

1. **Pick the repositories**: search the repositories, see each one's fields with row 0 (and a few more rows) beside them.
2. **Shape each table**: columns chosen, ordered and renamed; each column's kind chosen from the column kinds the docs list, with the value it would draw; table options (`docs/adding-a-wiki-table.md`, "Table options").
3. **Preview without a wiki write**: the table drawn as the wiki would draw it. `action=parse` with TemplateSandbox (`templatesandboxtitle`/`templatesandboxtext` for the data page and the module) renders it with the live `Module:GameTable` and styles, nothing saved; a phone-width view beside the desktop one. Missing pictures flagged.
4. **Write the subject**: the same files `new-subject` writes, from the choices, through shared code, so the CLI and the app cannot drift; nothing overwritten; the touched tests run as a job.
5. **Hand over to publishing**: the sandbox page and the publish step are Task 32's buttons, keeping the sandbox, change list, a go per batch and stop on the first failure. No wiki write from this page without that.

## Questions for the round (ask before code; show real rows)

- Does the builder also edit an existing subject (its columns, kinds, options), or only start new ones?
- Preview by `action=parse` with no write (proposed), or through `wiki-preview`'s sandbox page?
- Which column kinds and table options the page offers at first; the rest by hand in the module.
- Where the choices live between sessions: the subject module itself (proposed), or a draft file.

## Acceptance

- A subject made in the app from a repository renders in the preview exactly as on the wiki, at phone and desktop width.
- The files written match what `new-subject` writes for the same choices; touched tests pass.
- Task 31's crawler test covers the new pages; no request does long work inline.
- No wiki write without the maintainer's go.
- **CHECK, DON'T RECALL.**
