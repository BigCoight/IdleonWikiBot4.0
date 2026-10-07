# Showing a fact on the code it reads

Decided with the maintainer, 2026-10-07, on real input (`tiny_cog_roll` on
1.22, 1.10 and 1.20a; `anvil_point_costs` on 1.22).

- **Pieces are outlined and numbered; holes are filled and labelled
  `name = value`.** **Why:** a piece can lie inside another (on 1.22 piece 1
  is inside piece 2); a fill would hide the inner one.
- **A threshold chain: each threshold literal is labelled `below N -> value`,
  and the chain is outlined with what it gives from the last threshold up.**
  **Why:** a band's value is an arm's result, not always one node; marking
  only some arms looks like a hole in the match.
- **A refusing build: the nearest candidate is marked whole, the pieces that
  matched are marked, and the differing parts are printed in the refusal text,
  not marked in the code.** **Why:** the difference is usually code the build
  lacks (on 1.10 the `JellyOperation` term), so there is no node to mark.
  Marking differing child nodes would widen `pattern.nearest`; not done.
- **A new page, `/facts/code`**, linked from `/facts?fact=` and the catalogue;
  it reads the build live (a parse is kept, as the capture view keeps one) and
  does not depend on the history files, which are not written on every disk.
- **The default build is the newest build the history says the fact read on;
  the newest build where no history is written.** The picker marks `read` and
  `refused` where the history has them.
- **Fills and keyed chains are marked by arm** (key and value read).
- **A hand reader shows the function it is pointed at, says it is read by
  hand and names the reader's file** as a repository path, not a link; a hand
  reader pointed at the whole bundle shows no function.
