---
task: 49
bump: patch
format: false
---
- The plain rule page is fenced ```` ```python ````, so GitHub highlights it
  server-side where it strips the `style` a `<pre>` would carry. A Python lexer
  is wrong about the 763 of 13,744 lines this project deliberately made not
  Python -- `then`, `is not set`, `[71 = Dungeon XP]`, `?name` -- and right
  about the rest at no cost to the file.
- The changelog gets the same `--colour` toggle. Its plain form drops the spans,
  the gutter and the wash and keeps every mark: **155,946 characters to 48,278**,
  longest line **1,617 to 164**.

The changelog's plain form is still a `<pre>`, not a fence. A fence renders no
`<b>`, `<s>` or `<i>`, so fencing that surface would delete the marking rather
than simplify it -- the marks are the only thing the page exists to show. Both
modes are tested for all three states.
