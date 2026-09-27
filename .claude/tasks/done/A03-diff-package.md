# Task A03 — Gather the four diffs into one package

## Problem

Four comparisons live in three packages:

| What | Where |
| --- | --- |
| sections | `extract/diff.py` |
| assets | `extract/asset_diff.py` |
| logic | `logic/diff.py` |
| data | `export/diff.py` |

They already share a shape — every one has `render()` and `needs_attention` — but
nothing declares it, so a reader has to find all four to notice. Task A01's
`changelog` command needs to treat them uniformly, which is what makes this worth
doing now rather than later.

## Design, as built

```
diff/
  __init__.py      the Comparison protocol, and CombinedReport
  sections.py      from extract/diff.py
  assets.py        from extract/asset_diff.py
  logic.py         from logic/diff.py (minus write_rules/rules_of/load_rules)
  data.py          from export/diff.py
  tokens.py        the formula tokeniser, lifted out of logic/diff.py
  canonical.py     the notation canonicaliser, lifted out of logic/diff.py --
                   not in the original design; Task A06 added it after this
                   brief was written, and it is the same shape as tokens.py

logic/
  rules.py         RULES_FILE, rules_of, write_rules, load_rules -- moved out
                   of logic/diff.py but not into diff/; see below
```

`logic/diff.py` had grown to 600 lines by the time this task ran (Task A06 added
the canonicaliser, decision 40), so `diff/logic.py` alone could not fit under
this brief's 250-line cap without a second split. `diff/canonical.py` is that
split, for the same reason `tokens.py` gets one: self-contained, fiddly, and a
plausible thing to reuse on its own.

The protocol states what is currently implied:

```python
class Comparison(Protocol):
    old_version: str
    new_version: str

    @property
    def needs_attention(self) -> bool: ...
    def render(self) -> str: ...
```

`changelog` then holds a list of comparisons and renders them in order, rather than
four bespoke call sites.

### The protocol is real — verified, not assumed

Checked on 2026-08-24 rather than taken from the brief. All four classes
(`SectionDiff`, `AssetDiff`, `LogicDiff`, `ExportDiff`) already declare
`old_version: str` and `new_version: str` as dataclass fields, expose
`needs_attention` as a property, and open `render()` with the same
`"<Label>: {old} -> {new}"` line. The protocol above describes what is there.

One thing it does not describe. The four `render()` signatures differ in their
optional arguments:

```
SectionDiff.render(self)
AssetDiff.render(self, limit: int = 40)
ExportDiff.render(self, limit: int = 20, fields: bool = True)
LogicDiff.render(self, ...)
```

Extra defaulted parameters are protocol-compatible, so `mypy --strict` will accept
these against a `render(self) -> str` protocol. The problem is not typing, it is
that a combined report driving them through one loop can then only ever call
`render()` with no arguments, and the per-diff limits become unreachable. Decide
deliberately: either the limits move to construction time so `render()` genuinely
takes nothing, or the protocol carries them. Do not add `**kwargs` to make the
signatures agree — that hides the difference rather than resolving it. Say which
you chose and why.

**Decided, 2026-08-25: neither.** Every `render()` keeps its own extra,
defaulted parameters exactly as they stood. `cli.py`'s four standalone
commands expose `--limit`/`--context`/`--full`/`--names-only` as genuine
per-invocation CLI flags, not fixed per-comparison defaults — moving them into
the constructors would only relocate the same parameter while coupling *what
changed* to *how much to print*. `Comparison.render(self) -> str` only needs
to be callable with zero arguments, which was already true of all four; a new
`tests/test_diff_package.py` builds a real `list[Comparison]` out of all four
diffs and lets `mypy --strict` check the protocol structurally, rather than
resting on the brief's own claim. Full reasoning in `decisions_log.md`, "Task
03 — the diff package, worker's findings".

### Why `tokens.py` splits out

`logic/diff.py` is 374 lines doing three jobs: tokenising formulas, finding minimal
edits, and rendering. The tokeniser (`TOKEN`, `_tokens`, `_render`, `_balance`,
`_meaningful`, `_span`) is self-contained, is the fiddliest part, and is the part
most likely to be reused — a term-level view of a *single* rule would want it.

**As built: `logic/diff.py` was 600 lines by the time this task ran, not 374**
— Task A06 added a ~250-line notation canonicaliser (decision 40) after this
brief was written. `diff/tokens.py` alone was not enough to bring `diff/logic.py`
under the package's 250-line cap, so the canonicaliser got the same treatment
as the tokeniser and split into `diff/canonical.py`, for the same stated reason.

## Migration notes

- These are moves, not rewrites. Behaviour must not change; the tests in
  `tests/test_diffs.py` are the contract and should pass untouched apart from
  import lines.
- `extract/diff.py` is imported by `cli.py` and `tests/test_runner.py`.
  **Verified, still true.**
- Keep the docstrings. They carry the normalisation reasoning — masked minified
  names, the bracketing bucket, key-not-position matching — and that reasoning is
  the most valuable text in these modules.
- `logic/diff.py` also owns `write_rules`/`load_rules`, which are archive concerns
  rather than comparison concerns. Coordinate with Task A01: they may belong in the
  archive module instead.

  **Decided, 2026-08-25: neither `diff/` nor `store/` — a new `logic/rules.py`.**
  Measured by grep: `store/capture.py` only wants the `RULES_FILE` constant,
  and `store/report.py` only wants `diff_rules`. It is `logic/markdown.py`
  that calls `rules_of`/`write_rules` as part of writing the pipeline's own
  output, so they stay inside `logic/`, beside `logic/residue.py` (the same
  sidecar-artefact shape). Reasoning in `decisions_log.md`.

## Sequencing with Task A06

Task A06 teaches `logic/diff.py` to normalise both sides before comparing, so that
its reformat of 467 rules cannot masquerade as a game change (decision 40). This
task moves that same module to `diff/logic.py`.

The two must not run at once. **Settled by decision 49: Task A06 landed first**
(it owned `logic/diff.py` while in flight), and this task then moved the
finished module, canonicaliser included, rather than either running blind to
the other's changes.

## Acceptance

- `tests/test_diffs.py` passes with only import changes.
- `changelog` renders all four through one loop.
- No module in `diff/` exceeds 250 lines.
- `pyproject.toml` mypy `files` list gains `diff`.

## Done, 2026-08-25

All four verified. `tests/test_diffs.py` passes with only import-line changes
(420 tests total, whole suite, including two new in `tests/test_diff_package.py`
that exercise `diff.Comparison`/`diff.CombinedReport` against real instances of
all four diffs so mypy checks the protocol structurally rather than on faith).
`store/report.py`'s `Changelog.render()` already looped over all four before
this task touched it (see the worker's note in `decisions_log.md` about the
two different `Comparison` names); `diff.CombinedReport` is the new, smaller
version of the same loop for a caller that only has built comparisons in hand.
Every `diff/` module is under 250 lines (`diff/canonical.py` the tightest, at
249, after two rounds of trimming). `diff` is in `pyproject.toml`'s mypy
`files` list. `ruff check .` and `mypy` both clean over 251 files. The real
pipeline still runs: `sections-diff` and `data-diff` against 1.18 → 1.19
reproduce the documented baseline exactly (5 of 61 repositories changed),
`assets-diff` still correctly refuses because 1.18 has no asset list,
`changelog 1.18 1.19` runs end to end through the archive, and
`export --version 1.19` still reports 61 repositories, 253 files, 12 problems.

**`logic-diff 1.18 1.19` now reports 278 changed rules, not the long-quoted
13 — measured, and not a regression from this task.** `diff/canonical.py` is a
byte-verbatim copy of the canonicalisation this task moved, so the algorithm
did not change; only which rule sets it is comparing did. This is exactly the
boundary decision 52 already named and left open: rules whose 1.18→1.19
reformat was *structural* (a loop rewritten as a range) rather than notation
converge only once both sides are captured by the post-Task-06 pipeline, and
by the time this task ran, the 1.19 side already had been -- the archive's
1.19 capture is in the new format, 1.18's is not. Unlike the 93 fully
historical bundles, 1.18's own bundle is not gone -- it is
`idleon1.18.txt` in the 3.0 fork's `codefiles/` (decision 53's port source),
so 1.18 *could* be re-run through the current pipeline and re-captured. Left
alone here regardless: re-capturing is decision 52's follow-up, owned by
whoever finishes that, not this move, and the 278 is fully explained rather
than a mystery for them to re-diagnose.
