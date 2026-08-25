---
task: 16
bump: patch
format: false
---
- `release` kept only the first line of a multi-line bullet, so 4.1.0 went into
  `RELEASES.md` as a column of half-sentences. A bullet now keeps the lines that
  continue it, and a paragraph after a blank line is workings rather than release
  notes and stays in the fragment. 4.1.0's entry has been rewritten from the
  fragment it was made from.
