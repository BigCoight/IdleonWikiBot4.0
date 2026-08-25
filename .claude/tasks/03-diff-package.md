# Task 03 — Gather the four diffs into one package

## Problem

Four comparisons live in three packages:

| What | Where |
| --- | --- |
| sections | `extract/diff.py` |
| assets | `extract/asset_diff.py` |
| logic | `logic/diff.py` |
| data | `export/diff.py` |

They already share a shape — every one has `render()` and `needs_attention` — but
nothing declares it, so a reader has to find all four to notice. Task 01's
`changelog` command needs to treat them uniformly, which is what makes this worth
doing now rather than later.

## Design

```
diff/
  __init__.py      the Comparison protocol, and a combined report
  sections.py      from extract/diff.py
  assets.py        from extract/asset_diff.py
  logic.py         from logic/diff.py
  data.py          from export/diff.py
  tokens.py        the formula tokeniser, lifted out of logic/diff.py
```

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

### Why `tokens.py` splits out

`logic/diff.py` is 374 lines doing three jobs: tokenising formulas, finding minimal
edits, and rendering. The tokeniser (`TOKEN`, `_tokens`, `_render`, `_balance`,
`_meaningful`, `_span`) is self-contained, is the fiddliest part, and is the part
most likely to be reused — a term-level view of a *single* rule would want it.

## Migration notes

- These are moves, not rewrites. Behaviour must not change; the tests in
  `tests/test_diffs.py` are the contract and should pass untouched apart from
  import lines.
- `extract/diff.py` is imported by `cli.py` and `tests/test_runner.py`.
- Keep the docstrings. They carry the normalisation reasoning — masked minified
  names, the bracketing bucket, key-not-position matching — and that reasoning is
  the most valuable text in these modules.
- `logic/diff.py` also owns `write_rules`/`load_rules`, which are archive concerns
  rather than comparison concerns. Coordinate with Task 01: they may belong in the
  archive module instead.

## Sequencing with Task 06

Task 06 teaches `logic/diff.py` to normalise both sides before comparing, so that
its reformat of 467 rules cannot masquerade as a game change (decision 40). This
task moves that same module to `diff/logic.py`.

The two must not run at once. Either finish Task 06 and move the finished module
here, or finish this move and let Task 06 write into `diff/logic.py`. **Ask the maintainer
which order before starting**, and check the board — whichever runs second inherits
a module the first one changed.

## Acceptance

- `tests/test_diffs.py` passes with only import changes.
- `changelog` renders all four through one loop.
- No module in `diff/` exceeds 250 lines.
- `pyproject.toml` mypy `files` list gains `diff`.
