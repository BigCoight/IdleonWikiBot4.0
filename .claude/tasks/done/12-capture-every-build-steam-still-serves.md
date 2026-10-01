# Task 12 — Capture every build Steam still serves, for a full catalogue

**Model:** Opus · **Effort:** `medium` · **Size:** L · **Touches:** `archive/`,
`idleonwikibot/overrides/archive/versions.toml`, `docs/steam-manifests.md`,
`core/store/sweep.py`

## What and why

The maintainer, 2026-10-01: gather the rest of the game's builds from Steam, so
the archive is a full catalogue. **Measured on 2026-10-01:**
`docs/steam-manifests.md` lists **225 depot manifests**, 2 April 2021 to
25 August 2026 (6 on beta branches); the archive holds **53 captures**, 49 of them
by manifest id. **176 listed manifests are not held.** Not every one is a new
build — a manifest changes when any depot file does, and the archive is keyed by
the bundle's hash, so a manifest whose `N.js` is already held adds nothing.

`python -m idleonwikibot sweep` already fetches, captures and names a depot's
history, resumably. It stopped where it did by design: **by default it walks back
until a build whose `RANDOlist` states no version, and stops** (`core/store/sweep.py`).
A full catalogue goes past that edge.

## What to build

1. **Refresh the manifest list.** SteamDB serves 403 to a programmatic fetch and
   a browser attempt crashed the client, so the list is the maintainer's paste.
   Ask for a fresh one: the list ends at 25 August 2026, before 1.21 and 1.22.
2. **Account for every listed manifest**: held, a duplicate of a held bundle,
   fetched and captured, refused by Steam, or a beta. One record, committed.
   **Known oddity:** manifest `4343855851225792230` (6 July 2025) was fetched by an
   earlier sweep and extracted as `1a45d0b87905`, but never archived — find why
   before sweeping again.
3. **Go past the version banner.** A build with no version in `RANDOlist` still
   needs a label. Settle the scheme in the question round, on real pre-banner
   builds; `versions.toml` must keep resolving every capture to a label.
4. **Run the sweep** over everything not held.

## Settle in the question round

- **Storage.** Each capture's pak is 30–45 MB in Git LFS (53 now, `archive/`
  is 3.1 GB). Up to about a hundred more is several GB more LFS on GitHub.
  Options: every pak, paks only for builds with a version, or bundles only for
  pre-banner builds. **The archive is the only copy there will ever be**, so a
  pak not kept is gone once Steam stops serving it.
- **Betas**: in or out.
- **Who runs it.** `sweep` reads the Steam account from `$IDLEON_STEAM_USER`
  and runs `steamcmd`. **No worker types or handles a password.** If steamcmd
  needs a sign-in, the maintainer does it; the worker can run a sweep only
  against a session the maintainer already signed in.

## Already decided

The archive is tracked in git with paks in LFS (decision 140). A capture is
identified by its bundle's hash and named by a label beside it (decision 218).
**Nothing in this repository links to anything**: a junction into `archive/`
destroyed seven captures once.

## Acceptance

- Every manifest in the refreshed list has a verdict in a committed record.
- Every distinct bundle Steam serves is captured, or reported with why not.
- Every capture resolves to a label through `versions.toml`; the labelling of
  pre-banner builds as the maintainer approved.
- `archive/index.json` consistent; `python -m idleonwikibot archive list` shows
  the full catalogue. Tests on what you touch.
