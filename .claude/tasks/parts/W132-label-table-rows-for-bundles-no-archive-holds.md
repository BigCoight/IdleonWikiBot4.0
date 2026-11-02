# Task W132 — Settle the label-table rows for O2.28, O2.32 and O2.35, whose bundles no archive holds

**Model:** Sonnet 5.5 · **Effort:** `low` · **Size:** S · **Touches:**
`idleonwikibot/overrides/archive/versions.toml`

## What was measured (2026-10-02, main at `0655c0d9`)

`overrides/archive/versions.toml` opens with three rows:

| label | sha256 (short) | in `archive/index.json` | bundle in `archive/` | bundle in `archive-old/` |
|---|---|---|---|---|
| O2.28 | `cf2cc5b44c78` | no | no | no |
| O2.32 | `daa8ac92be7d` | no | no | no |
| O2.35 | `489aa2330cbd` | no | no | no |

`archive-old/versions.toml` names three different captures with the same labels:
O2.28 `dd3bfdebe880`, O2.32 `3315da0ae8dd`, O2.35 `559dfae42f02`, each held
there with its bundle.

## What reads them

- Label lookup does not: an `O` label is resolved in `archive-old/` alone, so
  `--version O2.35` reads `559dfae42f02`.
- `sweep`'s naming pass does: `_name` passes every row with no manifest as
  `taken`, so a sweep of `archive/` avoids these three labels. No build after
  the renumbering carries an `O` label, so the avoidance never applies.

## To decide

Whether the three rows are removed, or kept as the record of the 3.0 codefiles'
bundles, which decision 37 declined to archive. Removal is one edit to the
table; nothing else refers to these hashes.
