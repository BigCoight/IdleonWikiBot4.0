---
task: architect
bump: patch
format: false
---
- Added Task 49: syntax highlighting for the logic output. **541 of 1,069 rules
  parse as Python** — but highlighters are lexers, not parsers, so the bar is
  lower: **~530 of 5,971 lines** carry a non-Python construct and **24% of
  identifier tokens are Python keywords or builtins**.
- The rule pages fence with no language tag, so ```` ```python ```` is a one-word
  change with no dependency.
- **The changelog cannot have both.** Task 45 put it in a `<pre>` because a fence
  renders no emphasis, and a fence would colour the code while destroying every
  mark. That is the decision in the task.
