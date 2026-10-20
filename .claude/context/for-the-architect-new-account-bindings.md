# For the Master Architect: a new account's value for an unbound save read

**The rule asked for.** A formula reading a save value the bot has never bound uses a new account's value, and the read is listed on the update-day checklist, instead of refusing the whole repository.

**Why it is the evaluator's.** `core/logic/run_rule.py` raises `RuleRefused("`…` is not bound")` from `_eval_identifier`, `_eval_member_expression` and the `BLOCK` branch of `_eval_call_expression`. Each repository that hit this wrote its own `NEW_ACCOUNT` dict:

- `repos/world7/minehead_opponent_fight_repo.py` (`Spelunk`, `GamingStatType(...)`, `Dreamstuff(...)`, `Ninja(...)`)
- `repos/misc/card_pack_card_repo.py`
- `subjects/card_pack.py`

On 1.23 three repositories broke this way (`StatueFlairRepo`, `CookingMealLevelCostRepo`: `MenagerieStuff("UnlockOwned",…)` is not bound; `MineheadOpponentFightRepo`: `Spelunk[18][40]`), along with the fact `SailingShipFrameFacts`.

**The change, as proposed.**

1. One shared new-account binding in `core/logic/` (a save family, such as `MenagerieStuff(...)` or `Spelunk`, maps to what a fresh account holds: 0, an empty list, a zero grid). The per-repository `NEW_ACCOUNT` dicts read from it.
2. `run_rule(..., new_account=True)` (or a binding mode) falls back to that value for a save read nothing else binds, and records the term it filled.
3. The recorded terms reach the build's problems as one line per repository (`<Repo>: read <term> as a new account's value`), worded so that the changelog's hold rule (`is not bound`, `is not in _customblocks`) does **not** match it: the repository then publishes, and the checklist lists the read.

**What the changelog side does today.** A repository whose problem says `is not bound` on a build where it has rows is held off `Changelog/<build>` and listed on `update-checklist` under 3c. Once the evaluator fills such reads, those repositories publish with no change on the changelog side.
