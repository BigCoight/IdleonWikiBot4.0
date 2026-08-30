"""One row of the game's data, validated: pydantic v2 models, one per file.

A model's whole job is to say what a row means and to refuse a row that does not
mean it. Coercion lives here, not in the repositories -- a column that arrives as
the string `"1e34"` becomes a number at this boundary or nowhere.

**A model never reaches for a repository.** It is handed values and validates
them, which is what keeps it testable from a literal, and it is one of the two
stage boundaries the pipeline stands on.

Field names are `snake_case`; the camelCase the exports need comes from
`alias_generator=to_camel` rather than from hand-written aliases, so the two can
never disagree.
"""
