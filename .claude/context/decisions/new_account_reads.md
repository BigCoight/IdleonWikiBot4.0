# A new account's value for an unbound save read; refused reads are never silent

The maintainer, 2026-10-21 (W78 question round). Measured on 1.23 against 1.22.

## Measured

- Sushi (`SushiUPG`) lost curves on rows 6, 22, 36, 37 and Jelly (`JellyUPG`) on 15, 17, 29, 34. All eight refused with "`a` is not bound" (the receiver of `a.engine.getGameAttribute("Spelunk")`), and neither repository recorded a problem.
- `Spelunk[52]` and `[53]` hold the upgrades a player has doubled. The game caps them at `MenagerieStuff("SushiDoublersOwned")` and `("JellyOpDoublersOwned")`, and the upgrade screen pushes the chosen index onto them. They are Menagerie doublers that the Spelunk save stores.
- There are 93 `except … RuleRefused` sites in 74 files. A scan of each catch's body found 5 that re-raise and about 15 that neither re-raise nor report.
- Some refusals are by design: Sushi 1, 8, 29 (`FuelCap`, `FuelGen`, `UniqueSushi`) and 25, 28 (`Sushi[4][…]`, "You have: N"); Jelly 9, 10, 23, 32, 33, 38. These are the player's own state, and the data page marks them `dollarReadsSave`.

## Decisions

1. **The fallback is the evaluator's default.** A game-attribute read (`getGameAttribute`, `gameAttributes.h`) or a `_customBlock_` call that nothing binds takes a fresh account's value. Locals and `this` still refuse. Every value filled in is recorded and reaches the build's problems as `<Repo>: read <term> as a new account's value`. That line is listed on the checklist and does not hold the changelog.
   *Why:* an opt-in flag would let the next unforeseen save read break a repository again.
2. **One table, keyed by term name**, in `core/logic/`. For example, `Spelunk` is a zero grid, `Spelunk[52]` and `[53]` are `[]`, and `MenagerieStuff(...)` is 0. A read the table does not list refuses with its real term name (`Spelunk[60]`, never `a`).
   *Why:* a generic zero value makes `D.contains([0, …], 0)` true, which would double upgrade 0 and publish a wrong value with nothing marking it.
3. **Two kinds of refusal.** A repository that refuses on purpose (the station's own state, or a fill that is text) raises `ReadsSave(RuleRefused)`, and catching that alone is allowed. Any other `RuleRefused` is reported through one `Repository` helper that names the row and the term, or it is re-raised. A test fails on a catch that does neither. The changelog holds a repository with any reported refusal.
   *Why:* reporting the by-design refusals would put 11 lines for Sushi and Jelly on every build's checklist and hold both off every changelog.
4. **The doubling note** is generated on every Sushi or Jelly row whose run read `Spelunk[52]` or `[53]`, taken from the recorded fill, never from a list of rows: "The game doubles this upgrade's bonus while one of the Menagerie's Sushi Doublers is on it." (Jelly: "Jelly Doublers"). If the game holds a display name, it replaces the code's key.
5. **The send flags a field that goes from a value to missing or null**, on rows present on both sides; removed rows are already listed.

## Later answers (the same round, after reporting every catch)

6. **The changelog holds a repository with any reported refusal**, including one that refuses on both builds. Reporting every catch surfaced 17 refused readouts on 1.22 and 20 on 1.23 (Compass, Fountain, Legend Talent, Sushi and Clamworks screens that show the player's own figures). Each one is declared by its repository as the player's own state (`player_state` / `player_states` in `core/logic/run_rule.py`), which turns it into a `ReadsSave` instead of a reported refusal. A block branch the repository has not declared (a branch new in a later build) stays reported.
7. **A readout carries a generated note saying what the game shows there** (the maintainer: "a note saying what it would show is perfect"), built in this task on the seven fill subjects: `dollarNote`, written as "The game shows <what> here."
8. **Minehead upgrades get the same doubling note**, from the same trace (`Spelunk[51]`, Menagerie boost 8 "Minehead Upgrade Doublers").
9. **What a refusal is.** A rule read a term the bot gave it no value for. On 1.23 every refusal came from one of two causes: a save read the game added (`Spelunk[51]`–`[53]`, now filled from the new-account table) or a screen readout of the player's own state (now declared). One real gap is left: Clamworks fill 0:1 reads `MenagerieStuff("ScurgeEXPgain")`, a branch the Menagerie rules fact does not hold; it is reported and holds Clamworks.
