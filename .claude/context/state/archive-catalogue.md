# The full catalogue (Task 12)

**Measured 2026-10-02, after the sweep. Re-measure before trusting it.**

## Where it is

| | Captures | Size | In git |
| --- | ---: | ---: | --- |
| `archive/` | 53, `1.00` to `1.22` | 3.1 GB | yes |
| `archive-old/` | 167, `2021-04-02` to `O2.41` | 6.8 GB | no: local copy, ignored, never tested |

`archive-old/` holds its own `index.json` and `versions.toml`. Every capture
in both has its bundle; 167 of the 220 have a pak, and no `Z.js` build ships
one.

## Labels

| | Rows |
| --- | ---: |
| `overrides/archive/versions.toml` | 56: the 53 new-series captures and `O2.28`, `O2.32`, `O2.35` from the 3.0 codefiles |
| `archive-old/versions.toml` | 167: 103 old-series (`O1.x`, `O2.x`), 64 by date |

Every release in both is lettered without gaps. The version banner runs from
`O1.81` (29 April 2023); every build before it states no version and is named by
date. `O2.41` (6 July 2025) is the last old-series build; `1.00` follows on
6 November 2025.

## Manifests

All 225 in `docs/steam-manifests.md` have a verdict in `docs/steam-catalogue.md`:
167 captured, 49 held before, 6 betas not fetched, 2 refused by Steam
(`1463315648887496942`, 10 February 2023; `8613501862248014734`, 13 December
2021), 1 duplicate (`4676034847122054638`, 4 April 2021, serves `2021-04-02`'s
bundle). `archive/index.json` records a manifest for 49 of its 53; `1.20c`,
`1.20d`, `1.21` and `1.22` were captured by `update` and have none.

## What an old capture holds

| Build | Bundle | Sections extracted | Repositories built | Absent | Failed |
| --- | --- | ---: | ---: | ---: | ---: |
| 1.22 | `N.js` | 315 | | | |
| `O2.36` | `N.js` | | 275 | 60 | 0 |
| January 2023 | `Z.js` | 224 | 195 | 140 | 0 |
| April 2021 | `Z.js` | 157 | 139 | 194 | 2 |

`ItemRepo` builds on every build: 1,770 items in January 2023, 930 in April
2021. The captures in `archive-old/` were exported before that change and do not
carry it until re-captured from their archived bundles.
