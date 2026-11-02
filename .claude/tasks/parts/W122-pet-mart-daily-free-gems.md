# Task W122 — The Pet Mart's daily free gems, recorded and computed

**Model:** Opus · **Effort:** `medium` · **Size:** M · **Touches:**
`core/server/record.py`, `facts/` (a new fact), `repos/server/`, `models/server/`,
`tests/test_server_record.py`

## What and why

GitHub issue #6 (2026-10-15), passed on by the wiki agent: the automatic server
recording tracks the Pet Mart's daily free blue gems beside the shop rotation
and the leaderboards, for `Pet Mart/History`.

## Measured (1.22, installed bundle)

The claim is in `Stuff2`'s `"GemRewardfromPetMart"` branch, called with the shop
day:

    u.makeRandom(Math.round(shopDay)); r = u.getRandom();
    gems = Math.round(Math.min(500, Math.min(150, Math.max(10,
             10 + Math.floor(130 * r^10) + 10 * r)) * getServerVarLoad("GemPM_x")))

- `makeRandom(seed)` makes `new dc(seed)`; `dc.prototype` is a two-seed
  multiply-with-carry generator (`36969`, `18e3`, `dc.hash(seed)` for the second
  seed). `getRandom()` is `rng.rand()`.
- The free gems can be claimed while `.1 <= GemPM_x`; `OptionsListAccount[516]`
  holds the last day claimed.
- `GemPM_x` is a `_vars` field (1 on 2026-10-14). It is not recorded today:
  `VARS_KEPT` in `record.py` keeps only the season fields.
- No copy of the generator exists in the bot.

So the amount is a pure function of the shop day and `GemPM_x`: every past
day can be computed, not only the days a run saw.

## What to build

1. **Record `GemPM_x`** in each day's line (`VARS_KEPT`), so a change of the
   multiplier is dated.
2. **The rule as a fact**: the gem formula and the `dc` generator read from the
   bundle (a shape or rule fact, per `docs/adding-a-data-type.md`), never
   hard-coded constants.
3. **The amount per day in a history repository**: the Pet Mart's free gems for
   each recorded shop day, computed from the day and that day's `GemPM_x` (1
   where a day predates its recording). Say whether the wiki may also show
   days with no line, and ask the maintainer before adding them.
4. **Check against the game**: the amount the maintainer's account was offered on
   one known day equals the computed one. Ask him for one day and amount.

## Acceptance

- The fact reads on 1.22 and on the builds where `GemRewardfromPetMart` exists.
- The repository exports, and its rows for days 238 and later match what the game
  offered on the day the maintainer names.
- The touched tests (`-m "not slow"`), `ruff`, and `mypy --strict` on what you
  touch.
