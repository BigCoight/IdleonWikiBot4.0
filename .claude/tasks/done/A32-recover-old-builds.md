# Task A32 — Get the lost builds back from Steam, and let them name themselves

**Status: ready. Try one first; do not plan for sixty-two.** The archive was
destroyed on 2026-08-28 and holds a single capture. This is the only route to
any comparison history at all — and the changelog cannot say anything with one
capture, so several things downstream are currently being built in a vacuum.

## What was lost, and what can be asked for

| Label | sha256 | Steam build | Reachable? |
| --- | --- | --- | --- |
| **1.19** | `1251d9b28be3…` | **23860451** | maybe — this is the one to try |
| **1.20** | `25daf0ee63c5…` | **24933264** | maybe |
| 1.20a | `f189f5ea7665…` | 24938667 | **held** — the surviving capture |
| 1.18 | `44e982ebabc3…` | none | no — never came from Steam |
| 2.28, 2.32, 2.35 | recorded | none | no — codefiles |

`idleonwikibot/overrides/versions.toml` survived the loss because it is tracked,
so **every hash and Steam build id above is already written down.** That file is
decision 88 earning its place.

App `1476970`, depot **`1476971`**, current manifest `7476548045608738099`
(measured from `appmanifest_1476970.acf`). The local depot cache is **empty**, so
nothing is recoverable without asking Steam.

## The method, and what is unverified about it

```
steam://open/console
download_depot 1476970 1476971 <manifestid>
```

Manifest ids per build come from SteamDB — `steamdb.info/depot/1476971/manifests/`
— which publishes ids and dates but hosts no content. `DepotDownloader` (SteamRE)
does the same non-interactively. The game is owned, so this is fetching a build
already paid for.

**Unverified, and it is the whole question: Valve prunes old manifests, and
availability varies by title.** A frequently-updated game is pruned harder. This
was not measured and could not be from inside the project — **try 23860451 and
report what happened** rather than planning a campaign around a guess.

Downloads land in `steamapps/content/app_1476970/depot_1476971/`. What is wanted
is `resources/app.asar` — `N.js` and `default.pak` come out of it with
`extract/source.py` and `extract/pak.py`, which already read from an asar.

## A recovered bundle names itself — three ways

**1. The hash.** Look it up in `versions.toml`. A match is proof, not a
resemblance: this is the first time decision 27's "the sha256 is the identity"
has been load-bearing.

**2. The Steam build id**, which is what SteamDB indexes, so it is how you find
the manifest in the first place.

**3. `RANDOlist` — the game states its own version, and nobody had looked.**

```
1.19  ['Summer_Event_v1.19',   '*The_Summer_Event_is_HERE!...']
1.20  ['Royal_Guardian_v1.20', '*The_newest_masterclass_is_here...']
```

**Search `RANDOlist` for a key matching `_v\d+\.\d+`. Do not read a fixed
index** — it sits at 61 of 115 today and will move. Where no row matches, say so
plainly rather than guessing.

Two limits on it. It gives the **major version, not the hotfix**: 1.20a's bundle
says `v1.20`, correctly, because it *is* 1.20 plus a hotfix — the suffix stays a
human annotation, which is what `archive relabel` exists for. And
`PatchNotesInfo` is **not** the source: 20 rows ending at V1.00, a historical
list not updated per patch. It was the obvious place to look and it is wrong.

## Order

1. **One build: 23860451.** Confirm the download works at all.
2. If it does, verify three ways — hash against `versions.toml`, `RANDOlist`
   reading `Summer_Event_v1.19`, and the pak present beside the bundle.
3. Archive it, capture it, and **check the changelog can compare 1.19 to 1.20a**.
   That is the point of the exercise; everything before it is plumbing.
4. Then, and only then, ask whether to pull 24933264 and how much further to go.

**Stop at step 1 if it fails**, and say so. A pruned manifest is an answer, and
the `minif/` bundles remain as a worse fallback — 62 full bundles, no paks, so no
images and no asset diffs.

## Do not

- Assume a label. A bundle whose hash is not in `versions.toml` is a build never
  captured; label it by Steam build id and let `archive relabel` fix it later.
  Decision 88 exists because the developer's numbering is inconsistent.
- Trust a filename. `minif/1.21.js` is somebody's note, not evidence.
- Commit a recovered pak before checking with the maintainer. The archive is
  tracked now (decision 140) and each pak is ~43 MB that git never forgets.

## Verification

- The attempt on 23860451 is reported either way, with what Steam said.
- Any recovered build is identified by hash **and** `RANDOlist`, and the two
  agree; a disagreement is a finding and stops the run.
- `changelog 1.19 1.20a` produces a real report.
- The version search is by pattern, not by index, and says so when it finds
  nothing.
- Tests, ruff, mypy clean.

## If you need more

Decisions 27 and 88 for hash-as-identity and the version table; 140 for the
archive being committed; 85 for why a lost bundle cannot be re-fetched — which
is the assumption this task is testing.
