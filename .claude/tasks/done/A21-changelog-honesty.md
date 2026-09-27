# Task A21 — One edit per line, and no broken slices

**Status: ready.** A follow-up round on Task A19's phase 3. That phase built the
prose layer and it works; these are three defects found by reading its real
output on 1.19 → 1.20, not a redesign.

## 1. One edit per line, one mathematical object per line

Today two terms share a line:

```
- **Added** Companions 171 (Armadillo) and CardBonus 14 (+{% Crystal Mob Spawn Chance), additive
```

They are two objects and they are two changes — Armadillo is genuinely new,
`CardBonus 14` is not. Split them. **A line carries exactly one complete term**,
and its fragment is that term alone, balanced.

This is what makes the next two fixes possible: a line that holds two objects
cannot say that one of them moved.

## 2. An add and a remove of the same term is a *move*

The same pair, in full:

```
- **Added**   ... CardBonus 14 ..., additive
              + (Companions(171 = Armadillo) + CardBonus(14 = ...))
- **Removed** CardBonus 14 ..., as a percentage bonus
              * (1 + CardBonus(14 = ...) / 100)
```

**`CardBonus 14` was not removed.** Verified against the live formula: it is
still there, inside the shared pool —

```
(1 + (cache.DNSM.BoxRewards.CrystalSpawn
      + (Shrine(6) + (Companions(171) + CardBonus(14)))) / 100)
```

— having moved out of its own multiplier. A reader takes "Removed" as *this card
no longer helps crystal spawn*, which is false. **One event reported as two, and
the two contradict.**

So: when the same term is both added and removed in one rule, emit a single
**Moved** line saying what it moved from and to. Everything needed is already in
hand — both fragments, and the operator each sat under.

The corrected reading, for reference:

> **Moved** CardBonus 14 (+{% Crystal Mob Spawn Chance) from its own multiplier
> into the crystal-spawn pool — it now stacks additively rather than
> multiplicatively.
> **Added** Companions 171 (Armadillo) to the crystal-spawn pool.

**"Additive" is right and must survive.** `CompanionDB[171]`'s own effect text is
`{100%_additive_Crystal_Monster_Spawn_chance` — the game's own word for it. Do not
reword it to something that reads more neatly.

**Unverified, and worth checking while you are here:** `Companions(171)` resolves
to Armadillo exactly (`r0b` in `MonsterDefinitions`), but nothing confirmed the
`CardBonus(14) = +{% Crystal Mob Spawn Chance` mapping. The effect string is real
— cards `A10` and `G4` carry it — but the index-to-effect enumeration was not
found. Confirm it or mark the annotation unproven.

## 3. A slice that will not balance shows the whole rule

```
### `KillPerKill`
- **Added** `RoyalG("StatueBon", 2, 0) / 100) * (1 +)`
```

Unbalanced brackets and a trailing `* (1 +)`. That is a cut through the middle of
an expression, and it is printed in bold as if it were a finding.

`KillPerKill` is not a formula — it is a procedural rule, `if save.CurrentMap >=
100 … elif …` across many branches. Term-slicing assumes an expression tree and
cuts wherever the text diff landed. Task A19 knew (*"broken slices of restructured
rules"*) and counted them; counting is not enough when the broken thing is still
printed.

**The maintainer's call: show the entire rule.** A person can diff two rules by
eye; nobody can do anything with `* (1 +)`.

- **Bracket balance is the test.** A fragment whose brackets do not close is not a
  term. Cheap, total, and no parse tree needed.
- When a rule has any unbalanced edit, drop the per-term lines for that rule and
  show **the whole rule, before and after, with the changed lines marked**.
- Say why: *"the change could not be isolated to a term, so the rule is shown
  whole"*. Silence here is what produced the bold nonsense.

**Sizing, measured:** 1,070 rules, **median 1 line, 90th percentile 10**. Only
**14 exceed 40 lines**, the largest being `ArbitraryCode.AddChatMessage` at 196.
So whole-rule display is cheap almost everywhere. For the 14, mark the changed
lines and keep the unchanged ones collapsed rather than printing 196 lines twice
— but the rule is still *shown whole*, which is what was asked.

## Verification

- No line carries two terms; each fragment balances its own brackets.
- The `CrystalSpawn` pair renders as one **Moved** and one **Added**, and the word
  *additive* survives.
- `KillPerKill` shows its whole rule with the changed lines marked, and says why.
- The counts still reconcile: terms read as prose, terms shown as rules, and
  nothing silently dropped.
- Re-run against 1.19 → 1.20 and paste the `ArbitraryCode` page. It is two rules
  and it is the page this task exists because of.
- Tests, ruff, mypy clean.

## Do not

- Reword the game's own effect text.
- Print a fragment that does not balance.
- Report a move as an add and a remove.

## If you need more

Decisions 148–150 for what phase 3 built and why; `context/state/logic.md` for
the term matcher and what it masks.
