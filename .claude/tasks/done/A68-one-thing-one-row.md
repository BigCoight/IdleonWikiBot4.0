# Task A68 — One thing, one row

168 repositories describe fewer than 168 things. Three of them are the same
2,461 items under three names, two are the same 409 enemies, two the same 68
pets — and a reader has to know which to open, and to join them by hand.

The maintainer, 2026-09-01: *"scour every repo and see where data can be
consolidated."*

**Everything below was measured on the 1.20d export, 2026-09-01. Re-take it.**

## The named example is right about the problem and wrong about the mechanism

The maintainer pointed at talents: *"TalentTree, TalentRepo, TalentEnhancement…
they all reference the same array."* They do not. They read four different
sections, and `category = "Talents"` — the thing that makes them look joined — is
an **output folder, not a source.**

| repo | rows | reads |
| --- | ---: | --- |
| `TalentRepo` | 680 | `TalentIconNames`, `TalentDescriptions` |
| `ActiveTalentRepo` | 93 | `AFKactivity`, `AFKrange`, `AFKtype` |
| `LegendTalentRepo` | 40 | `LegendTalents` |
| `TalentTreeRepo` | 33 | `ClassNames`, `TalentOrder` |
| `TalentEnhancementRepo` | 11 | `TalentEnhDisp` |

Only one pair shares any identity at all: `TalentEnhancementRepo` ∩ `TalentRepo`
= **11 rows**. They share a *subject*, not an array. **That is still a finding —
a reader looking for "what do we know about talent 210" opens five files — but
the fix is a join, not a merge, and the brief must not confuse the two.**

## Where rows really are the same thing

**Identical key sets, and the keys are names rather than positions:**

| | rows | |
| --- | ---: | --- |
| `ItemRepo` = `ItemDetailRepo` = `SpecificItemRepo` | **2,461** | three names, one identity |
| `EnemyRepo` = `MonsterRepo` | **409** | `ForgeA`, `Bandit_Bob` |
| `PetRepo` = `PetStatRepo` | **68** | `mushG`, `Pet0` |

**And five more pairs whose keys are identical and mean nothing:**
`ArenaBonus`/`RiftTask` (16), `CarryCapacity`/`OrionUpgrade` (9),
`SummonUnit`/`Worship` (8), `BellBonus`/`TaskUnlocks` (7),
`MapPortals`/`MapScene` (327) — **every one keyed `0..N`.** Two lists of the same
length share every key without sharing anything else. **Decision 24: a size
coincidence is not evidence, and it has produced wrong answers here twice.**
`MapPortals`/`MapScene` is the one worth a second look — both are indexed by map,
so it may be real identity wearing a numeric key. Establish it, do not assume it.

**The long tail**: **584 pairs** where the smaller repository's keys are ≥90%
contained in the larger. That is the corpus to scour, and most of it will be
*this is a subset of that*, which is a relationship worth recording rather than a
merge.

**Sections read by more than one repository: 12 of 168** — `Owlz` by three,
`RiftStuff` by three, `Research` by three. Shared input is a weaker signal than
shared identity and is listed because it points at the same families.

## What to build

**A report first, and no merging until it is read.** `reports/repo-overlap.md`:
every pair, what they share, and which of four kinds it is —

- **same identity** — merge candidate;
- **subset** — one is a view of the other, so cross-reference;
- **shared input, different subject** — leave alone;
- **coincidence** — numeric keys of equal length, named so nobody trips again.

**Then the merges the maintainer approves, and only those.** The item trio is the
obvious first: three files, one identity, 2,461 rows.

## The constraint that decides how far this goes

**The export is consumed.** Task A65 has just spent a task aligning our
TypeScript with the fork's vendored copy, which reads `model/`, `enum/` and
`data/` by name. Merging two repositories renames or removes a file that a
consumer imports.

- **A merge is a breaking change to a reader**, so it is declared where 65's
  differences are declared, not done quietly.
- **Task A66 writes wiki pages from 11 repositories.** Check them before moving
  any: `ItemRepo`, `EnemyRepo` and `NpcRepo` are all in that eleven.
- **Keeping a thin view under the old name is allowed and often right.** A merge
  that costs a consumer a rewrite for no gain is not an improvement.

## Already decided

Decisions 22, 24 and 94 stand. **The report is proposed, the merges are the
maintainer's** — a generated report proposes and a human confirms, which is a
working agreement, not a preference here.

## Acceptance

- **`reports/repo-overlap.md` covers all 168 repositories**, every pair above the
  threshold sorted into the four kinds, with the count in each.
- **The five numeric-key pairs are named as coincidence**, with `MapPortals`/
  `MapScene` resolved either way and its evidence stated.
- **The talent family is described as it is** — five repositories, one subject,
  11 rows of shared identity — and what a reader should open instead.
- **Every merge performed was approved**, and each says which consumer it
  affects: the fork, the wiki export, both, or neither.
- **No exported file disappears without a stated replacement.**
- The export is regenerated and a data diff shows only what the merges moved.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`repos/registry.py` for how repositories are declared; `repos/base.py:148` for
`section()` and `sections`; `repos/item/specific_item_repo.py` for how the item
trio already dispatches on type — it is the closest thing to a joined family and
the model for what a merge looks like; `tests/test_export_differences.py` and
`export_differences.toml` for where a change a consumer sees gets declared.
