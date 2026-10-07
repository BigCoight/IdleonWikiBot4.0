# The app fixes found by following the guide

Decided with the maintainer before code.

- **A `Function.Function` rule is the whole function.** `?rule=` opens the
  function's body; a capture from it saves `at=Block(F)`. A `Function.Key` rule
  saves `at=Branch(F, K)`. Neither carries an anchor by default: the read starts
  from that one function, where an anchor across the bundle read 67.4 s.
- **`?find=` names each function and says when it stops.** Name: the handler
  name, else `_customBlock_X`, else the pair key or declarator, with its size.
  Limit 200, and "first 200 of N" when it stops. Order stays the source's.
- **Keyed chains.** `S == n ? v` and `&&` arms read as one record
  `{reads, keys, otherwise}`, offered beside the pieces and threshold offers.
  `Fills` is offered where the chain's arms replace a mark of a text assigned by
  a statement before it in the same block; that statement is the start.
- **Not data.** `overrides/names/not_data.toml`: sections by fnmatch pattern;
  code entries by `kind` plus a `sample` prefix; every entry carries a reason.
  The lists leave them out and count them.
- **Update report for a captured build.** `update-report --version V` reads the
  build's `not_yet_read.json` and writes `update_report.json`; no capture.
  Failed repositories are not saved for a captured build and read as none, and
  the report says so.
- `export --latest` mirrors the build onto `latest/`.
