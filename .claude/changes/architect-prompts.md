---
task: architect
bump: patch
format: false
---
- Task 37 has a dispatch prompt. It was raised by Task 35 as a brief only, and
  a brief without a prompt cannot be dispatched.
- Task 40's prompt body was Task 35's, copied and never retailored: it told a
  GUI worker to read `docs/save-slots.md` and not to commit the account's save.
  Rewritten against the app.
