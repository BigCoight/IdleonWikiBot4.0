# One command for a new build

Answers of the maintainer, 2026-10-22, on the 1.24 artefacts.

## 1. The command is `update`, extended

`update` already runs naming, extraction, export, logic, archiving, the
changelog against a rebuilt predecessor, not-yet-read, the report and the
`latest/` refresh. It gains the missing steps (server sections, images and
sprites, pictures, wiki data, wiki changelog, checklist), a run record per
build, resume and `--redo <step>`. One name for patch day.

## 2. The build comes from the Steam install

`update` reads the installed build. When the install's bundle is already
captured, the run says so and does not run `server fetch`: on 1.23a, 1.23b and
1.24 the server snapshot was tagged with the old bundle because the install
had not updated. A named build is fetched by manifest through steamcmd
(`--manifest <gid>`, the code `sweep` uses, on the maintainer's cached login).

## 3. `latest/` also holds the pictures and the wiki data pages

`latest/` keeps today's exclusions (`images`, `find.sqlite`, the handler
export) and now carries `pictures.json` and `wiki/`, so `git diff` on
`latest/wiki` is what a send would change. The changelog and update report
were already copied; the checklist is copied in as `checklist.md`.

## 4. Wiki reads only when asked

`wiki-pictures` reads the wiki's file list. It runs only with
`--wiki-reads`; without it the run is wholly offline, and the steps that need
the picture index (wiki data pages, wiki changelog) are reported as skipped,
not failed. A step skipped by choice does not hold `latest/`; a held
repository, a refused fact, or a failed capture or export does.

## 5. `sweep` runs the steps for `archive/` builds only

A build `sweep` files in `archive/` (1.00 and later) gets every step; a build
filed in `archive-old/` gets the capture alone, since those builds are local
and never tested.
