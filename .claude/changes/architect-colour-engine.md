---
task: architect
bump: patch
format: false
---
- Task 49's colour engine is ours, and it is smaller than it sounds:
  `core/logic/tokens.py` already tokenises a rendered rule and six modules import
  it. Tested — a dotted container path comes out as **one token**, a quoted
  string comes out whole, and `then` is a token, so unlike a Python lexer ours
  can colour it. **The work is a `kind` per token, not a tokeniser.**
- One classifier, three renderers. Decision 150 already learned that two
  implementations of one judgement disagree invisibly.
- **Flagged rather than glossed: on GitHub our engine produces no colour at all**
  — it emits `<span style>` and GitHub strips `style`, while a ```` ```python ````
  fence is highlighted server-side. The changelog must be ours because it carries
  marks; the rule pages carry none, so where they are read decides.
