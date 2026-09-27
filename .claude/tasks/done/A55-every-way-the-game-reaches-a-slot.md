# Task A55 — Every way the game reaches a slot

Two defects, one cause. **The naming routes look at one access path out of at
least three, and one index shape out of at least seven** — so slots the game
plainly reaches never get seen. And of the names that *are* produced, **five in
six are never written down**, so `--with-proposals` has almost nothing to show.

The maintainer, 2026-08-31: *"I still want the proposals flag, but I want it to
write all proposals. I want all code to be searched for any indirect indexing."*

## Phase 1 — Every proposal is written down

| | |
| --- | --- |
| `naming` reports as proposed (save slot) | **1,191** |
| recorded in `overrides/names/save_indexes/*.toml` | **228** |

`logic` reads the files, so **963 proposals exist only inside a report** and can
never appear in the rendered logic whatever flag is passed. `naming` has
`--report` and no way to write a proposal down; the review view writes one entry
at a time and 1,191 of them is not a route.

- **Every computed proposal is persisted**, with its confidence and the route
  that produced it, in the existing schema.
- **`--with-proposals` stays a flag and stays off by default.** This is about
  supply, not about binding — `proposed` still does not bind, and a `?` marker
  still marks it. Do not promote anything to `confirmed` by machine.
- **`update` does not silently start writing `?` names into exported markdown.**
  The flag's own help warns that a proposal baked into a capture cannot be
  regenerated away. Ask before changing what the pipeline writes.

## Phase 2 — Every way the game reaches a slot

Measured on 1.20d. **Index shapes, of 49,536 `getGameAttribute("X")[...]` reads:**

| shape | count | |
| --- | ---: | --- |
| `X[5]` literal | 38,961 | 78.7% — the only one currently handled |
| `X[getGameAttribute(..)]` | 3,212 | the index is itself a save value |
| other | 2,489 | |
| `X[i]` bare variable | 2,298 | |
| `X[f(..)]` | 1,560 | |
| `X[i*2-1]` arithmetic | 714 | |
| `X[9+i]` offset | 302 | |

**10,575 of 49,536 — 21.3% — are not a plain literal.** And two whole access
paths are additional to all of that:

- **`var v = getGameAttribute("X")`, then `v[i] = ...`** — **9,512 sites**. The
  write never names the container.
- **`gameAttributes.h.X`** — **14,206 sites, 240 distinct containers.**

`save.TowerInfo` is the worked example: of its six writes, **one** uses a literal
index. The rest are `[54+s]`, `[54+Math.floor(..)]`, `[62+l]`, `[62+s]`, `[_]`.
This is why `save/evidence.py` finds 848 slots "read and never written" — some
genuinely are server-supplied, and some are written by a path nothing looks at.
**Establish which is which; the two are currently indistinguishable and that is
the defect.**

## Phase 3 — The paired index, which is the route that settles TowerInfo

**The game names a save slot by reading a named shipped table at the same index
in the same expression.** Nothing looks for this. From `AtomCollider`:

```js
(1 + (asNumber(getGameAttribute("TowerInfo")[9+t|0]) - 1)
   * asNumber(getGameAttribute("CustomLists").h.TowerInfo[9+t|0][2]) / 100)
```

`save.TowerInfo[9+t]` is a level; `CustomLists.TowerInfo[9+t]` is that tower's
row, column 2 its per-level bonus. Same `t`, same offset, **19 sites**. Elsewhere
the game draws `CustomLists.TowerInfo[9+n][0]` — the name column — on screen.

**This is the bundle's own word, and it is not circular**: it owes nothing to
Idleon Efficiency and nothing to a `*Repo.ts`. It is exactly the evidence class
`SectionIndex` already defines — *the game reading the same entry somewhere that
carries a name*.

Measured, the loose form (same index variable, within 300 characters) reaches
**13 save containers**:

```
save.TowerInfo[9+v]     <-> CustomLists.TowerInfo          19
save.SteamAchieve[v]    <-> CustomLists.SteamAchieves       6
save.AnvilPA[v]         <-> CustomLists.AnvilProductionInfo 4
save.CauldronInfo[v]    <-> CustomLists.AlchemyCoords       4
save.SaltLick[v]        <-> CustomLists.SaltLicks           2
save.PrayersUnlocked[v] <-> CustomLists.PrayerInfo          2
save.ShrineInfo[v]      <-> CustomLists.ShrineInfo          2
```

**Some are false positives** — `GetPlayersUsernames <-> NinjaInfo` at one site is
not a binding. That is what verdicts and confidence are for; a route that only
fires when it is certain is not the ask.

**`save.TowerInfo[9..17]` is expected to come out named by this phase**, and to
leave the developer question list. If it does not, say why.

## Already decided

Decisions 22, 24 and 94 stand. **Decision 22 is not weakened by this task:**
proposals still do not bind, `confirmed` is still a person's act. Decision 24
still refuses size coincidence — a shared *index expression* is not a shared row
count. **`*Repo.ts` in Idleon Efficiency is generated from this bot and is never
evidence**; that rule is unchanged and unrelated to the bundle-internal routes
above.

## Acceptance

- **`naming` and the override files agree.** Every proposal the report counts is
  in a file, with its confidence and route. Paste both counts.
- **`logic --with-proposals` shows a `?` name for a slot that only phase 1 wrote.**
  Paste a rule before and after.
- **Each of the seven index shapes is handled or explicitly declined with a
  reason.** Paste the table re-measured, with what each now reaches.
- **The aliased and `gameAttributes.h.X` paths are reached**, or it is stated
  plainly which are not and what that costs. 9,512 and 14,206 sites.
- **The write-inference distinguishes "never written" from "written by a path we
  could not follow."** Paste the new split of the 848.
- **`save.TowerInfo[9..17]` carries a name**, sourced from the bundle, and
  `reports/questions-for-the-developer.md` no longer asks about it.
- Tests, `ruff`, `mypy --strict` clean; test count has not fallen.

## If you need more

`core/naming/` for the routes and the store; `core/save/evidence.py` for the 848
and the rule that a value refutes but does not confirm;
`overrides/names/save_indexes/README.md` for what evidence an entry needs;
`core/logic/annotate.py:249` for where a name reaches the rendered rule.
