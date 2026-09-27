# Task A109 — The invariant 99 did not reach

**Absorbs two findings Task A99 left** (decision 94), both kept at
`.claude/tasks/done/`:

- `a-manifest-records-the-path-it-was-read-from.md`
- `two-runs-still-do-one-captures-work-twice.md`

**Read both.** Re-take their measurements. They are the two places 99's
invariant — *derivation is a pure function of (bundle, pak, code version)* —
does not yet hold.

## One artefact is still not pure

Re-deriving 1.20d in two checkouts gives two different `manifest.json`, on one
field:

```
"source": "C:\...\IdleonWikiBot4.0\archive\bundles\84cff975ded2.js.gz"
"source": "C:\...\wt-99\archive\bundles\84cff975ded2.js.gz"
```

**Everything else in all four artefacts is byte-identical.** So the invariant
holds for `data.json`, `assets.json` and `rules.json`, and holds for
`manifest.json` only within one checkout.

**It has not bitten because nothing compares the field** — `diff/sections.py`
reads the section names, the `sha256` and `extracted_as`, never `source`. That
is exactly the shape of defect this project keeps finding late: true today,
invisible, and waiting for the first reader who does compare it.

A path is also the wrong thing to record. The bundle's identity is its hash, and
the archive is content-addressed by it; where a file happened to sit on one
machine is not a fact about the capture.

## Two runs still do one capture's work twice

99 made the **entry** safe. It did nothing about the **work**.

A terminal `changelog` and the app's own run share no lock —
`core/app/runner.py:claim` refuses a second *app* run and is invisible to
everything else. So the ordinary sequence, run it in a terminal and open the app
to watch, still has both processes extracting, exporting and deciphering the
same bundle at once. Each builds into `<hash>.building-<pid>-<n>`, the last to
finish renames into place, and **the second 200 seconds and the second 124 MB
are spent and thrown away.**

Measured on 1.20d: **198 s alone, 253 s with a second run beside it.**

## Why they are one task

Both are what 99's invariant does not yet cover, and both are in the same
machinery. The first says an artefact is not a pure function of its inputs; the
second says the function is being computed twice for one answer. A worker
holding the invariant in mind is the right person for both, and 99's standing
test is the thing each has to extend.

## Acceptance

- **`manifest.json` is byte-identical across two checkouts**, and 99's standing
  test covers all four artefacts rather than three.
- **What replaces `source`**, or its removal, with the reason — the archive is
  content-addressed and the hash is already there.
- **One capture's work is done once.** Say how a second run learns that the
  first is doing it, and what it does while it waits.
- **A waiting run must not be worse than a duplicate one.** 99 rejected an
  exclusive lock because the second run would wait five minutes or refuse, and
  refusing is what the page is trying not to do. Whatever this does, the app
  must still show progress rather than a spinner or an error.
- **The timings again**, alone and beside a second run.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/store/rederive.py` holds `_run_pipeline` and the `.building-<pid>-<n>`
rename 99 added; `core/app/runner.py:claim` is the lock that only the app takes;
`core/extract/manifest.py` writes the `source` field; `diff/sections.py` is what
reads a manifest and shows which fields anybody compares.
