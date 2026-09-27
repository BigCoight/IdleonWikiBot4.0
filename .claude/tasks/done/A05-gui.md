# Task A05 — The changelog document

**Status: DONE -- absorbed by Task A01, found during the Task A03 residue sweep
on 2026-08-25.** Nobody dispatched this; Task A01 built it while implementing
`update`, and the board carried it as "ready" for a day afterwards.

Every acceptance criterion is met by what is already there:

| Criterion | Where |
| --- | --- |
| `update` writes `docs/changelog/<label>.md` | `store/update.py:CHANGELOG_ROOT`, `store/report.py:write_markdown` |
| Renderer returns text, no server or browser | `Changelog.markdown()` and `Changelog.render()` |
| Task A07 can call it unchanged | same, and 07 is now unblocked |
| First capture says it has no predecessor | `store/update.py:no_changelog` |

`docs/changelog/1.19.md` exists, 4,457 bytes, written 2026-08-24.

**The wiki seam of decision 44 survived intact** -- `markdown()` returns a string
and `write_markdown()` writes it, so a future wiki publisher is a third caller
rather than a rewrite. That was the whole architectural content of this task and
it was satisfied without the task being run.

Re-scoped on 2026-08-24. This was "a GUI", then
"an HTML page instead of a GUI", and is now the **renderer and the standalone
document**. The browser-facing part moved to [Task A07](A07-local-app.md), which
serves what this produces. See decisions 28, 31, 42 and 44.

## What it is

`update` already prints the combined report. This task makes that report a
document: `docs/changelog/<label>.md`, produced by a renderer that Task A07's
changelog view also calls.

## The seam that matters

The maintainer, on the app absorbing this page: *"we will need to write it to the wiki at some
point so keep that point open."*

That is decision 44 and it is the whole architectural content of this task. **The
renderer is a function that returns a document.** The file on disk calls it. Task
07's app view calls it. A future wiki publisher calls it. Nothing in this path may
assume a server is running or a browser is rendering, because the moment it does,
the wiki export has to be written a second time.

Concretely: no `flask`-shaped request objects in the signature, no writing
directly to a response, no template that only makes sense inside the app's
layout. Take the two versions' comparison results, return text.

Wiki publication is **not** built here. The project already emits wikitext for the
data exports; whatever that machinery is, the changelog renderer must be able to
feed it later without being rewritten.

## Format

Markdown, per decision 28. One document per capture, in the order the combined
report already uses — inventory first, because a new section means the bot is
missing data and that outranks a number moving:

1. sections — what the bundle gained or lost
2. data — which rows and fields moved
3. logic — which rules changed
4. assets — what art was added, removed or redrawn

Redrawn art is named and its blob hashes given. **Rendering the images is Task
07's job**, not this one — a markdown document on disk cannot show them, and
inventing an HTML variant here would duplicate the app's template. If a
self-contained HTML file is wanted later, it is a second caller of the same
renderer.

## The first capture

Has no predecessor and therefore no comparison. Say so plainly in the document
rather than emitting an empty report with four zeroed sections. A zero that means
"nothing changed" and a zero that means "there was nothing to compare against" are
different facts.

## Acceptance

- `update` writes `docs/changelog/<label>.md`.
- The renderer is importable and callable with no server, no browser and no
  filesystem side effects, returning text.
- Task A07 can call it unchanged.
- The first capture produces a document that states it has no predecessor.
- Tests, ruff, mypy clean.

## Depends on

Task A01, for the archive and the combined comparison. Needs two captures before
the output can be checked against anything real.
