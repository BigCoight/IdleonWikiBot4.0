# Fact shapes and capturing a fact by clicking

The maintainer's answers of 2026-10-06, taken in the question round of the fact
shapes and the capture view. Unnumbered: other workers are live.

## How a shape's pattern is written

- **JavaScript text in the rule runner's names, with `$name` holes and `$_` for
  anything.** The pattern is parsed by tree-sitter and canonicalised exactly as
  the code is, so the two meet in one tree. Hole types and ranges are declared
  beside the pattern (`holes={"startCap": Int(1, 9), "climbChance": Chance()}`).
  **Why:** it reads like the rendered logic, and the capture view writes it
  directly. Python builder calls are three times longer and generate code
  nobody reads; an S-expression is a third notation beside the bundle and the
  page.

## Where a click lands

- **The capture view draws the body itself, from the canonical tree, in source
  order; every token carries its node.** `/rules` and `/handlers` link each
  body to it. The body is re-parsed from the newest archived bundle (8.4 s on
  1.22) and cached for the app's life. The rule pages' text is not touched.
  **Why:** `simplify`, `annotate` and `layout` rewrite the rendered *text*, so
  a code position does not survive them: the Tiny Cog loop
  `9>d&&(_=d++,.5>c.randomFloat())` reaches the page as
  `for index5 in range(9): if randomFloat() >= 0.5: break`. Threading markers
  through those passes risks moving 1,722 rules' text; aligning a selection on
  the page by its literals is ambiguous where a literal repeats or is absent.

## The threshold-chain acceptance

- **Met on `RunCodeOfType.Costs2TypeAnvilPA`**, the threshold chain on `/rules`
  that `anvil_point_costs` already reads; its record on 1.22 is the reference.
- **A `/code` entry opens any body by a string literal it holds**, so code in
  neither `/rules` nor `/handlers` can be captured (the Birthday gift chain,
  `"Gift"==this._Ani`, is in neither, and in no fact).
- **No Birthday gift fact is saved by this work.** W41 owns it.

## Sorting the operands of `+`

- **`*` is always flattened and sorted. `+` is flattened and sorted only when
  no operand is a string literal, a string conversion (`str()`, `h.string()`),
  or a concatenation already known to be a string**; otherwise it keeps its
  order. **Why:** `+` is also string concatenation here, where order is the
  meaning: `"CogSm" + Number2Letter[..] + max(..)` must not match its
  reordering.

## Taken as proposed, not overruled

- **Value history** is a generated file, `generated/facts/history.json`, rebuilt
  incrementally and keyed by declaration hash and bundle hash. A changed value
  shows in the app's history view and in the update report. No accept state is
  stored.
- **A migrated fact that reads where the old reader refused is kept and
  listed.** Byte-identical output is required where the old reader worked.
- **Screen fills (`$`-replace) and rolls (`core.extract.rolls`) count as
  shapes**: their readers already share one helper and take only data.
- **A declaration may map its holes to its record** with a small function
  (`tiny_cog_roll` exports `kinds = lastKind + 1`), since byte-identical output
  rules out renaming the exported field.
- **The canonical tree is built only around an anchor**, found by one
  tree-sitter query; never by a Python walk of the whole bundle (10.7 M nodes).
