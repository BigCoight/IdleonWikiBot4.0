# Task 30: Show a fact on the code it reads

**Model:** Sonnet 5.5 · **Effort:** `medium` · **Size:** M · **Touches:**
`facts/shapes/` (the matcher returns the spans it matched), `core/app/`
(the facts page and the capture view's drawing), `tests/`, `docs/maintaining.md`

## What and why

The maintainer, 2026-10-07: "I also want to be able to see how a fact captures
certain text in the app." `/facts?fact=<name>` shows a fact's value per build,
but not **where in the code** each value comes from. The capture view draws code
with every node clickable, and the canonical tree keeps each node's original
code position (Task 25), so the positions exist. The shape matcher does not
return them.

## What to build

1. **The matcher reports what it matched.** A declared shape (`Pieces`, `Chain`,
   `Fills`, keyed chains) read on a build returns, beside its record, each
   piece's span and each hole's span with the value it read.
2. **A "show in code" view**, from `/facts?fact=<name>` (and a link on each
   catalogue entry built from that fact):
   - draws the function the fact's anchor names, as the capture view draws code;
   - highlights each matched piece, and each hole labelled with its name and the
     value read (`climb_chance = 0.5` on the `0.5`);
   - offers a build picker, so the same fact can be seen on an older capture;
   - shows a refusing build's nearest candidate with the differing parts marked,
     the same diff the refusal prints.
3. **Hand-written readers:** the view shows the anchor's function and says the
   fact is read by hand, with a link to its reader's file. No guessed
   highlighting.
4. **`docs/maintaining.md`** section 6 (keeping facts healthy) uses the view.

## Acceptance

- `tiny_cog_roll` on 1.22 shows its seven holes highlighted with their values.
- A threshold chain (`anvil_point_costs`) shows each step's threshold and value.
- A build where a shape fact refuses shows its nearest candidate marked.
- A hand reader shows its function and the "read by hand" note.
- A test renders the view for one shape fact; the template test passes.
- The touched tests, `ruff`, and `mypy --strict` on what you touch.
