# Lua shared helpers, numbers and world names

The maintainer, 2026-10-26. Settles the open points of the Lua batch.

| Question | Answer | Reason |
| --- | --- | --- |
| What `T.figure` writes | The value to ten significant digits, written out in full where that form is an exponent. | Identical to the four `%.10g` copies wherever they print no exponent. `Module:GameTable`'s ten-decimal form shows float noise on large values (`126827618.03` as `126827618.0300000012`) and drops digits on small ones (`7.33e-05` as `0.0000733248`). |
| Where the helpers live | A small new module, `Module:Values`, holds `text`, `given`, `blank`, `figure`, `commas`; `Module:GameTable` re-exports them as `T.text` and the others. | Eleven of the modules that need them do not load `Module:GameTable` (130 KB). |
| `T.text` and booleans | `T.text` is the fifteen-copy body (`tostring`). `Module:Talent` and `Module:TalentTab` keep a four-line local that maps `true` and `false` to `1` and `0`. | Output identical everywhere. |
| World names | Read from the `worlds` table of `Module:Area/data.json`; the match ignores hyphen against space; `Module:Anvil` keeps the Tasks page slug. Bestiary's header picture file stays typed by world number; its caption is the name and ` Enemies`. | `Tasks/Yum Yum Desert` exists and `Tasks/Yum-Yum Desert` does not. 122 articles still write `Yum Yum Desert`. The Bestiary World 2 box is empty today (category `Yum Yum Desert` against the data's `Yum-Yum Desert`). |
