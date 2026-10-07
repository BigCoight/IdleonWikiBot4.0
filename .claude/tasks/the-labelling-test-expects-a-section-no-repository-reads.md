# The labelling test expects a section no repository reads

**Model:** Sonnet 5.5 · **Effort:** `low` · **Size:** S · **Touches:**
`tests/test_app_labelling.py`

`tests/test_app_labelling.py::test_a_section_opens_with_every_column_undecided_and_no_type_chosen`
opens `/label?version=1.22&section=EvolvingBundles` and expects four columns with
no type. It fails on `main` at `a2d5e3c5`:

```
assert [one["type"] for one in context["labels"]["columns"]] == ["", "", "", ""]
At index 0 diff: 'Count' != ''
```

`idleonwikibot/repos/misc/gem_shop_evolving_bundle_repo.py` now reads
`EvolvingBundles`, so the screen opens that repository already labelled
(`Count`, ..., `DisplayText`). The test needs a section that no repository
reads: choose one from the "Tables no repository reads" list and keep the
assertion.
