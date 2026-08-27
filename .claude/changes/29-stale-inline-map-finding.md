---
task: 27
bump: patch
format: false
---
- Corrected a finding Task 27 recorded a wrong diagnosis for, and raised it as
  its own task. The rewriter carries **one rule's temporaries into the next**:
  `rewrite()` clears its inline map with the very assignment that fills it, so
  `_collect_inlinable` renders every candidate value through the *previous*
  rule's map. Measured over the 57 logic functions, each in a fresh decipherer,
  **19 of them change what a later rule renders as**; two show it on the page.
  Both candidate fixes were built and measured, and neither is safe alone --
  the second returns an empty string from a handler used in expression position
  and leaves a line ending on a bare `or`. Documentation only: no code changed
  and the deciphered corpus is byte-identical to 4.28.1.
