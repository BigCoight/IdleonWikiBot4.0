---
task: architect
bump: patch
format: false
---
- Task 49 gains a second half: **250 units repeated three or more times in one
  rule, across 40 of 57 logic files, spending 39,500 characters.**
- The mechanism already exists — Task 33 built it — and three things stop it
  firing. Its threshold is on the read's **length** (`_LONG_READ = 40`), which is
  true of one occurrence and false of forty-seven: `save.UserInfo[0]` is 17
  characters and spends 799. It counts the read without its pure call, so it
  would hoist `save.AnvilPAselect[index]` and leave `floor(...)` spelled 13
  times. And it will only lift to the top of a rule.
- **That last one is a correct argument with too narrow a conclusion.** Lifting
  above a loop would be one value standing for many; lifting *into the body* is
  not, because `index` is fixed within an iteration. **86 of the 250 sit in
  rules with a loop.**
