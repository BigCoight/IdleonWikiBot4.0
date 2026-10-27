"""Compare two versions of a rule by its structure, not its token stream.

The token matcher in :mod:`diff.logic` reads a rule as a flat run of tokens, so
anything structural defeats it: a term appended to the tail of a right-nested
sum moves every closing bracket after it, a condition split into branches
reads as a run of half-statements, and a new gate around a whole expression is
an unbalanced ``if … then``. None of those is a change without a reading.

Here each side is parsed into statements -- an ``if``/``elif``/``else`` chain,
a ``return``, an assignment -- and each statement's expression into a tree.
Sums and products are flattened, so the brackets the compiler nests them in do
not matter, and their terms are matched by the game calls they name. What comes
back is the same :class:`logic.TermEdit` list the token route produces, each
edit a whole term, a whole branch or a whole gate.

**A rewrite is not a term change.** A statement whose whole expression was
replaced by an unrelated one comes back as None, and the rule is shown whole.

The rules of the reading:

* An if/elif chain is compared case by case: a condition joined with ``or`` is
  split into its cases, and a case whose result changed is named by its
  condition.
* A retuned constant is read in its term. A call whose rule returns only 0 or
  1 is a switch, so ``(1 + 20 * X)`` is a factor of 21 when it is on; any other
  input makes the constant a rate per unit. A larger result is a buff, except
  in a rule whose result is a cost, requirement or time, where it is a nerf.
* Game text is the call's own annotation (``EtcBonus("108" = % RESEARCH
  EXP)``). Where the text states a multiplier, the reading says whether the
  code now matches it.
* A call to a rule that is new in the same patch has that rule's body read
  beside it.
"""
