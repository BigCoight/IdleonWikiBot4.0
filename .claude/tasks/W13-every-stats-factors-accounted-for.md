# Task W13 — Every stat's factors accounted for: the Bits caller's terms and a coverage check

**Model:** Opus · **Effort:** `medium` · **Size:** L — walk each stat's function and the functions that consume it, then make the gap a failing check.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## Source

GitHub [#13 Claude To-Do List (Part 8)](https://github.com/BigCoight/IdleonWikiBot4.0/issues/13), the box "Gaming Bonuses for Gaming Bits is also missing the multiplier from Superbits called `Bits per Achievement`". Tick it when it is live, with a comment on what was done.

## Why sources go missing

A stat is tied to one function, e.g. Gaming Bits to `GamingStatType.SproutValueNonPlantMulti`. The function that consumes it, `SproutValue`, multiplies more terms that no stat lists:
- `SproutValueBase`;
- the random doubling `SproutzVal`;
- `SproutzEvo` to the sprout's evolution;
- `1/(1+2*GamingSprout[29][1])`;
- `SproutzDNz`, which is 1.03^`_GenINFO[131]` when `SuperBitType == 1`. That is the Superbit "Bits per Achievement".

So the missing terms are in the caller nobody walked.

## The work

1. **Coverage check, every stat.** For each stat in `StatBonusRepo`, walk its function and every function that consumes its result, through the rules facts and `core/logic`, never a regex over code. Sort each factor into one of three:
   - a source with a bonus row;
   - a known non-bonus (a random roll, a base value, a game constant), listed in an override with its check;
   - unmapped.

   Publish this as a report, and as a test that fails on any unmapped factor. Its exception list only shrinks, so a new build's new term fails loudly.
2. **Gaming Bits first.** Give the outer factors of `SproutValue` their rows or their non-bonus entries. The Superbit "Bits per Achievement" becomes a Gaming Bits source.
3. **Report the other gaps** the check finds, grouped by stat, in your handoff. Fill what is quick. List the rest for the maintainer to file.

## Acceptance

- The coverage test runs on the newest build, and every stat's factor is a source, a listed non-bonus or a listed exception.
- Bits per Achievement is on Gaming Bonuses, drawn from the game, with its notes page empty.
- It is sandboxed at 375 px and on desktop, with a red/green change list and the readers listed.
- It gets the maintainer's go before each write.
- The #13 box is ticked when it is live. **CHECK, DON'T RECALL.**
