# Why the code facts broke on build 1.23

Measured on 2026-10-17 by extracting build 1.23 (bundle `a2657944c1f9`, Steam build 25991044) with `extract --facts-only` and running each fact against the bundle. 1.22 carried 237 fact records; 1.23 carries 231. Six facts refused. `wiki-update --version 1.23` aborted on the first one.

## What each break was

| Fact | What the 1.23 code does | Why the reader refused |
| --- | --- | --- |
| `tiny_cog_roll` | The loop limit is no longer the literal `9`: `limit = round(9 + MenagerieStuff("UnlockOwned", 21, 0))`, computed before the loop; the tier cap is `10` (was `9`). | The `climbs` hole is an `Int`; it met a local variable. The same constant became an expression. |
| `clamworks_names` | The name is indexed `split(" ")[round(this._DRI + 9 * this._GenINFO[179])]`: eighteen upgrades over two pages of nine (was nine, `[this._DRI]`). | The pattern fixed the index expression exactly; a term was added. |
| `clamworks_class_exp` | The class EXP multiplier term `1 + max(0, 5 * (promotions - 8)) / 100` is gone from the class EXP calculation. The promotions screen still holds the formula as dead code, and no promotion text carries the `}` mark any more (the `}x_Class_EXP_multi` row was replaced by four others). | Nothing to read: the game removed the rule. The refusal is the correct result. |
| `pet_arena_rules` | A second arena (Menagerie unlock 8, `OptionsListAccount[627]`) multiplies enemy health by `1e5 * 1.03 ^ round`. The setup writes two health formulas. | The reader demanded exactly one formula and counted two. |
| `research_grid_fills` | Three changes at once: each Legend Talent arm now assigns (`DNSM.h.LgdTalDN = floor(...)`) where it once produced a value; the last arm is a bare `cond && (assignment)` with no `: else`; a fifth rule raises nine Legend Talents by 3 with Menagerie unlock 19. | The piece's text no longer matched. After the first repair the piece matched **three of the four arms and returned a record without square 152, with no refusal.** |
| `coral_rules` | The Coral Kid has twelve upgrades, not six. Cost and bonus are chains of arms by index; the new arms read their level from `OptionsListAccount[616..621]` and use other formulas. The dances' text changed (`BUY_DANCE_FOR_` plus a cost reduced by a Spelunking upgrade; nine corals). | Three of its seven parts (cost, bonuses, dances) matched nothing. |

## Silent zeros: three repositories read nothing and refused nothing

`StatueFlairRepo` (32 to 0), `CookingMealLevelCostRepo` (160 to 0) and `SailingShipFrameFacts` (7 to 0) have one cause. The game gave a rule a term `MenagerieStuff("UnlockOwned", n, 0)`:

| Repository | Rule | New term |
| --- | --- | --- |
| `StatueFlairRepo` | `SF_maxLV` | `round(3 + min(1, UnlockOwned 17))`: a fourth flair tier (unlock text: max Flair LV of statues to Elegant) |
| `CookingMealLevelCostRepo` | `CookingMealMaxLVlol` | `+10` with unlock 20 |
| `SailingShipFrameFacts` | `BoatFrame` | an eighth frame from level 600 with unlock 13 (Sailing Ships become Nightmariners) |

The rule evaluator refused the unbound call, as it should, and the repository recorded a problem and returned no rows. The problem is filed under the repository in `problems_by_repository()`; the update report, the dry run and `wiki-update` did not show it, and the page built from the repository was emptied (Cooking `plates` 160 to 1, Royal Guardian `flairs` 24 to 0).

The repairs bind the unlock as owned, so the table shows the most the game gives, as the cooking repository already did for the Jade Emporium and the Grimoire. The unlock that gates each added row is not yet shown on the wiki.

Five server sections (`_server_vars`, `_server_tournament` and what reads them) are absent from 1.23: `archive-server/` holds no snapshot taken against this bundle. That is a missing capture, not a code change.

## What the breaks have in common

1. **A shape names the code exactly, so every addition to the code is a refusal.** A literal that becomes an expression, an index that gains a term, a list that gains an arm, a formula that gains a mode: each is correct to refuse, and each costs a repair. The game's new content (the Menagerie) lands in exactly the functions the facts read, so one update broke six.
2. **The dangerous break is the one that does not refuse.** An `Each` piece matched the arms it could and dropped the one it could not (`research_grid_fills`, square 152). The record was valid and short. Nothing compared it with what the code holds.
3. **A subject asserts a fact exists.** `Construction` carries `assert roll is not None`, so one missing fact stops every data page's build, including the ninety that do not depend on it. The subjects that read a missing fact degrade (`Clamworks` prints no multiplier); the assertion does not.
4. **A refusal does not block a capture.** The 1.23 capture was committed with six facts refused and five server sections missing. The report lists them; nothing gates the capture, the merge, or `wiki-update` on the list being empty.
5. **A new field breaks the older build.** A model that requires the new field cannot read 1.22's stored record. Each repair here adds the field as optional, so both builds load.
6. **The facts are the only record of the older rule.** `clamworks_class_exp` now refuses on 1.23 by design; deleting it would orphan 1.22's stored record.

## Proposed hardening (not built; each is a task of its own)

- **A completeness count on every `Each` piece.** Declare how many arms the code must hold (from a list the data holds, or the highest index plus one) and refuse when the piece matched fewer. `research_grid_fills` would have refused on square 152.
- **A fact may be declared `retired_in`.** A rule the game removed is recorded as removed, not as a failure, so the report separates "the game removed it" from "the reader broke".
- **Subjects read facts through one helper that records a problem and returns None**, never `assert`. A page whose fact is missing is skipped and reported; the other pages still build.
- **A gate on the update.** `wiki-update` and the merge of a capture stop while the update report lists a fact that read on the previous build and refuses on this one, unless the fact is retired. The report already holds the list.
- **Hole types that accept a bounded expression for a constant.** `Int` for a limit that may become `round(9 + owned_unlock)` could be a `Limit` hole reading either a number or `number + MenagerieStuff("UnlockOwned", n)`, and recording the unlock; the next such change then reads instead of refusing.
- **A repository that records a problem and builds no rows should say so where the update is read.** Three of the breaks above were visible only in `problems_by_repository()`.
- **A rule evaluator default for `MenagerieStuff("UnlockOwned", n, 0)`** (owned or not owned, declared once beside the rule evaluator) would have kept all three readers running; the choice of owned or not is a decision per repository and stays theirs.
- **Check repositories against the previous build on capture.** The probe used here (every repository's row count on 1.22 against 1.23; 17 of 471 fell to zero or an error) is cheap, found the silent zeros, and could run in `update`.
- **Take the server snapshot as part of `update`**, or have the report say plainly that the build has none.

## State after the repairs

`extract --facts-only --version 1.23` reads 236 records (237 on 1.22). The one refusal is `clamworks_class_exp`, a rule the game removed. 465 of 471 repositories read at least 80% of their 1.22 rows; the 11 that do not are the five server-section repositories, `ServerVarRepo`, `DivinityOfferingCostRepo`, `GamingFertilizerRepo` and `MineheadOpponentFightRepo` (no server snapshot for 1.23), `ClamworksClassExpFacts` (rule removed) and `SailingShipFrameFacts` before its repair. Six data pages still cannot be built for 1.23 for the same reason: Divinity, FriendBonuses, Gaming, Minehead, PetMart, Tournament.

New content the repairs read but no page shows yet: Crucible Mode in the endless arena (`hp_hard_by_cycle`), twelve Coral Kid upgrades, nine dancing corals, Legend Talent levels from unlock 19, a fourth flair tier, an eighth ship frame, a Tiny Cog tier 11, eighteen Clamworks upgrade names (the text and growth of the second nine are not in `Spelunky[27..29]`, so the repository reads nine).
