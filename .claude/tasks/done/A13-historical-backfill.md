# Task A13 — Back-fill the 93 historical bundles

**Status: CANCELLED 2026-08-25, decision 71.** The maintainer: *"All old bundles
that before the current should not be archived. We should only archive from now
on."*

The four historical captures already in the archive -- 2.28, 2.32, 2.35 and 1.18
-- **stay**. Nothing is deleted. Nothing more is added.

This is declined rather than deferred, but it is not expensive to revisit:
decision 70 makes the archive store bundles rather than pipeline output, so
back-filling would become a copy-and-compress at 4.2 MB per version instead of 93
full pipeline runs. The bundles remain on disk in the 3.0 tree.

The rest of this brief is kept as the record of what was measured, and as the
starting point if it is ever reopened.

## The finding

The "old bundles cannot be re-fetched" constraint that justifies the whole archive
is about **future** patches. The past is partly recoverable:
`IdleonWikiBot3.0/codefiles/` and the `-master` copy hold **93 historical
bundles** between them, from `idleon120.txt` dated May 2021 through
`idleon2.52.txt`, and on through `idleon1.04` to `idleon1.19`.

Bundle size is monotonic across them — 2.52 at 44.6 MB, 1.04 at 45.0 MB, 1.19 at
47.75 MB. That both dates the renumber, which happened after 2.52, and confirms
that capture order for the five already archived runs **2.28, 2.32, 2.35, 1.18,
1.19** — backwards from label order, which is exactly why decision 27 keys on
capture order and treats the label as an annotation.

Five versions are archived today. Ninety-three more exist.

## What this costs, measured or estimated as marked

- **Hours of pipeline.** Each bundle is a full extract, export and logic pass.
- **Roughly 650 MB of working tree** (estimated in decision 37, not measured —
  measure it on the first ten and report the real figure before continuing).
- **`archive/` is gitignored** (decision 50) and has no second copy anywhere. This
  task multiplies by twenty the size of the one directory in the project that
  cannot be rebuilt from anything.

## The constraint that cannot be worked around

**None of the 93 has a `default.pak`.** So none of them can ever carry assets or
content hashes. The asset diff will never work across historical versions, and an
archived historical capture is a three-artefact capture — manifest, rules, data —
not four.

Task A01 already requires a capture to tolerate missing artefacts and to record
that they are missing rather than reporting zero. This is the case that
requirement was written for. Verify it holds at scale rather than assuming it.

## The problem that needs a decision

**Many of the 93 will fail to build repositories against today's models.** A 2021
bundle predates most of what `repos/` knows how to read. That is expected, not a
defect — but what a capture *does* about it is undecided, and it is the reason
this is Opus work rather than a long loop.

The options, and none should be picked by a worker:

- Record the failure and archive what did build, so the capture is honest and
  partial. Consistent with `Version(strict=False)` and with how the pipeline
  already records `version.problem(...)`.
- Skip the version entirely and record why.
- Archive only the manifest for versions that cannot export, since the section
  inventory is the artefact most likely to survive the models changing.

Whichever is chosen, **do not relax a model to make an old row fit.** That is the
standing rule and it matters more here than anywhere, because nobody will
re-examine a 2021 row.

## Open questions — ask before building

1. **How is a version that will not build recorded?** The three options above.
   Recommend the first, with the failure count in `index.json`.
2. **All 93, or a subset?** Every third version, or every version, or only the
   ones that build cleanly. Recommend a full attempt with honest partial
   captures, because the expensive part is having the bundles at all and that
   will not recur.
3. **Where do the bundles live afterwards?** They are in `Downloads/` today. This
   is the same question Task 4 raises about the fork and probably has the same
   answer.
4. **Does 650 MB of unbacked-up archive change the answer to decision 50?** The
   archive being local was the maintainer's call at 38.6 MB of blobs and five captures. This
   task makes that directory roughly twenty times larger and no better protected.

## Acceptance

- Every one of the 93 is attempted, and each is either captured or recorded as
  uncapturable with the reason.
- No historical capture claims an asset artefact it cannot have.
- `archive list` shows capture order, and the ordering is sane against the size
  evidence above.
- The real working-tree cost is measured and reported, not estimated.
- `changelog` runs between two adjacent historical captures and produces something
  a person can read.
- Tests, ruff, mypy clean.

## Depends on

Task A01, which is done. Should run **after** Task 4's first porting batch or well
before it, not during — a capture taken mid-port bakes a half-ported `data.json`
into an artefact that cannot be regenerated. That is the same hazard Task A10
recorded when it declined to re-capture 1.19.
