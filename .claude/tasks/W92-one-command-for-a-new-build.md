# Task W92 — One command for a new build, everything into latest

**Model:** Opus · **Size:** L

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first**, its "Code that lasts" and "Go easy on the wiki's server" sections above all. **Lean**: fewest calls, batched scripts, short reports.

## Source

The maintainer, 2026-10-22, after the 1.24 update day: "one command that gets the latest, exports the logic repos subjects literally everything, changelogs images for the new version and puts it into latest".

## What went wrong on 1.24

- The update's artefacts were made by hand, step by step, from two checkouts: `update`, then `logic --markdown`, `not-yet-read`, `update-report`, `update-checklist`, `wiki-pictures`, `changelog`, `wiki-changes`, each run separately.
- `sweep` captures builds (1.23a, 1.23b) without any of these artefacts, so a missed build has no changelog, report or pictures.
- `exported/latest/` is still 17 October: neither `sweep` nor the hand runs refreshed it (`core/store/latest.py`).
- A worktree run against main's archive names the build by hash (`exported/6a2fb3bbae93/`): `Archive.versions` reads `overrides/archive/versions.toml` only when the root is `ARCHIVE_ROOT`, and `<root>/versions.toml` otherwise.
- The first changelog compared "at the time" artefacts, so changes in our own reading showed as game changes; a changelog for people compares both builds re-derived with today's code.

Read [`context/updates/1.24.md`](../context/updates/1.24.md) too: its "What was missed" and "Next time" lists are steps this command takes over (the install on the new build before `server fetch`, facts re-read after a merge of main, the checklist reading the current export, a duplicate item name, `--upload` naming the other-build pages it skips).

## The work

- One command (extend `update`, or a new name: ask) that, for the newest Steam build or a named one:
  - fetches it;
  - captures and archives it;
  - extracts the sections, server sections included;
  - exports the repositories and facts;
  - deciphers the logic;
  - writes the wiki data and subject pages under `exported/` (sending nothing);
  - writes the changelog against the previous build, both builds re-derived;
  - writes the wiki changelog and History (`wiki-changes`), offline unless asked;
  - writes the images, the picture index and the sprites;
  - writes the not-yet-read list, the update report and the checklist;
  - refreshes `exported/latest/` from it.
- Each step's failure is reported and the rest still run, where they can; the run ends with one summary of what was written and what failed.
- Nothing is sent to the wiki: no edit, no upload, no purge.
- `sweep` runs the same steps for each build it captures, so a missed build gets the same artefacts.
- `Archive.versions` finds the labels for any archive root, so no folder is named by hash.
- After the steps run: remove the stray `exported/6a2fb3bbae93/`, and refresh `latest/` to 1.24 with the new command.

## A crash: the run resumes

- Steps run in order. A run record per build (a small file beside the build's export) notes each step finished and the code version that ran it.
- A step writes to a temporary folder and moves it into place only when it finishes, as the export already does. A crash leaves the last good output, never half of one.
- Running the command again skips the steps already done with the same code and starts at the first unfinished one. `--redo <step>` forces a step and every step after it that reads its output.

## A mistake in the facts: the run goes on, and says so

- A fact that fails or reads wrong does not stop the run. Its repository is held, as `HELD` and refused reads are today, never filled with a silent value; the later steps run on everything that did read.
- The summary names every held repository and refused fact. The changelog marks those tables as held rather than leaving them out without a word.
- `latest/` is refreshed only when the capture and the export are clean. A run with anything held says so and leaves `latest/` as it was, so its git history never records a half-read build as the patch.
- After the fix merges, running the command again re-runs only the facts and every step after them; the fetch, archive and extraction are skipped.

## A new event is named on the day

A new event's tables stay empty until `overrides/wiki/event_editions.toml` files its server key under an edition (Halloween 2026, `SpoopyYes`, was added by hand on the 1.24 update day; without it the Event Pets row for Pipsqueak was dropped with only a problem line). The run's summary lists, at the top, every server key or event pet gamble with no edition, with the patch notes' name for it where they give one, so the entry is written before any send.

## Open questions (ask, shown on 1.24)

- The command's name.
- Whether it fetches from Steam itself, or reads the installed build as `update` does.
- What "latest" holds beyond today's rules: the changelog and the update report, for example.
- Whether `wiki-pictures`, which reads the wiki, runs by default.

## Acceptance

One run on 1.24 from main reproduces every artefact listed above with no hand steps, and `latest/` matches 1.24. Tests cover the step list, resuming after a step fails part way, a held repository keeping `latest/` as it was, and the archive-root labels, all with invariants. **CHECK, DON'T RECALL.**
