# Typed facts: measurements

Measured 2026-10-06 on `task-21-typed-builder`, against `main` at 3e5881d2.

## What there is

| | main | branch |
|---|---:|---:|
| Facts (records in `_customblocks.json`) | 184, listed by hand in `facts_pass.py` | 184, found by `facts/registry.py` |
| Reader modules | 124 in `core/extract/` | 124 in `facts/<system>/` |
| Facts with `block=None` / `at=WHOLE_FILE` | 121 | 121 |
| Facts giving `Rules` as they are | -- | 58 |
| Record model classes written | 0 | 125 facts' (generated from every build's records, then curated) |
| Classes reading a fact or a rule | 170 in 147 files, by `code_fact`, `game_rules` or `section().get` | all by `self.fact` / `self.rule` / `self.rules`; 0 string reads |
| One-row facts published with no class | -- | 20 |
| `…Facts` classes (code facts and rules only) | -- | 89 (20 published + 69 renamed) |
| Repositories | 424 | 424 |

Sources stamped in `sources.json`: table 189, derived 141, code 89, server 3,
hand 2. 14 classes read their facts optionally (`facts_optional`).

## The export

Exported 1.22, 1.00 and 1.00a with `main`'s code and with the branch's, from the
same sections (the 1.22 and 1.00 facts freshly read with `main`'s code). Every
file is byte-identical after the 89 renames, except:

- `sources.json`, new;
- `ItemUsageRepo` (repo and list): equal as parsed; three rows naming
  `AnvilPointCostFacts` pass the 96-character inline width and wrap.

The `origin` and `repository` values naming a renamed repository follow the
rename (354 `origin` values in `ItemSourceRepo` on 1.22).

Every record of 53 extracted builds, and of fresh 1.22 and 1.00, validates
against its model.

## The facts file

`_customblocks.json` from the branch equals `main`'s as parsed on 1.22 (184
records) and 1.00, except `tiny_cog_roll`, written flat by decision
(`{"gridBonus": 69, "jellyBonus": 29}` for `{"startBonuses": {...}}`). Records
are written sorted by name.

## Time

`extract --facts-only`, whole pass including the bundle's parse, on a machine
shared with other workers. 1.22 is bundle 49a106e5ea60, 1.00 is 0d4c0141de96.

| Build | main | branch, before shared queries | branch |
|---|---:|---:|---:|
| 1.22 | 527 s | 492 s | 262 s |
| 1.00 | 444 s | -- | 209 s |

Shared: tree-sitter queries (`code_literals.query`, `.matches`) by pattern and
node, and the scenes' behaviour bodies (`scene_code._bodies`), through the
pass-wide `remembered`. 1.00's 60 refusals are the same facts with the same
reasons.

`--only tiny_cog_roll` on 1.22: 7.0 s for the pass (the parse is most of it);
`--only tome_rules` 10.6 s.

Slowest facts after, 1.22: `companion_legacy_odds` 17.4 s (four Python walks of
the whole bundle; a brief is filed), `dialogue` 13.8 s, `scene_monsters`
12.3 s, `obol_rules` 11.2 s, `frog_cauldron` 10.7 s.
