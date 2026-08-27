---
task: architect
bump: patch
format: false
---
- Dispatch template rewritten as bullets: 1,417 to ~1,190 tokens per prompt,
  while adding the format-bump rule.
- Workers never push; the architect pushes and handles releases (decision 136).
- Step 8 spells out what `format: true` means and how to measure it (137).
