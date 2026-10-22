# Nobisect's Blessing calculator (2026-10-22)

1. **Inputs are the rule's own terms, one box each**: All Skill Efficiency, Mining and Choppin Efficiency bubbles, STR, AGI, WIS. Reason: the factor's input s is not shown anywhere in the game, and the formula stays exactly the game's arithmetic with nothing typed. (The maintainer chose sums; the rule adds the terms in written form, so a sum box would put a hand-written sum into the formula. Separate boxes are the rule's text.)
2. **Without the gadget** the table shows today's value, 5 a level (the factor's low bound 0.1), with the generated note.
3. **Scope**: Nobisect's row on the blessings and divines tables; other gods keep the plain per-level curve. The formula is read from the rule by a new binding, never typed; `GodsInfo[2][14]` comes from the repository.
4. **A curve may carry `formula`** (over `L` and the page's fields) instead of a new curve kind: no new shape in the Python, Lua and gadget mirrors, one optional field read by the gadget.
5. **The boxes are drawn once above the table** (`{{#invoke:Divinity|blessingInputs}}`), because page fields are page-wide.
6. Factor measured: 1.8 up to s ≈ 13.9, 0.1 from s ≈ 62.7, falling between.
