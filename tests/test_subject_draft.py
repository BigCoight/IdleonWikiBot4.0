"""A subject drafted as JSON: what it guesses, what it refuses, and that the
file written from it publishes the page the live class does.

The rows are a small literal repository, so the draft's guesses are checked
against types written here; ``check_drafts`` over every repository of a real
build is the command-line measure (the change note gives its count).
"""

from __future__ import annotations

import json
import sys
from types import ModuleType
from typing import Any, cast

import pytest
from pydantic import BaseModel

from idleonwikibot.core.tools.checks.subject_shape import departures
from idleonwikibot.core.wiki import columns as col
from idleonwikibot.core.wiki import draft_guess, draft_schema, draft_source, subject_draft
from idleonwikibot.core.wiki.part import Part
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject_draft import ColumnDraft, SubjectDraft, TableDraft
from idleonwikibot.repos._core import registry
from idleonwikibot.repos._core.base import Repository
from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts


class Scale(BaseModel):
    func: str
    x1: float


class Cost(BaseModel):
    item: str
    qty: int


class Upgrade(BaseModel):
    name: str
    description: str
    max_level: int
    scaling: Scale | None
    costs: list[Cost]
    levels: list[int]
    by_name: dict[str, Cost]


ROWS = [
    Upgrade(name="Guild_Gifts", description="+{%_extra_gift", max_level=100,
            scaling=Scale(func="decay", x1=700.0), costs=[Cost(item="Copper", qty=3), Cost(item="Iron", qty=1)],
            levels=[1, 2], by_name={}),
    Upgrade(name="Stat_Runes", description="+{_Total_All_Stats", max_level=50, scaling=None, costs=[],
            levels=[], by_name={}),
]


class UpgradeRepo:
    """Stands in for a repository: its model and its rows, nothing else a draft reads."""

    @classmethod
    def model_class(cls) -> type[Upgrade]:
        return Upgrade


class Built:
    def items(self) -> list[tuple[str, Upgrade]]:
        return [(one.name, one) for one in ROWS]


class Rows:
    def repo(self, _repo: Any) -> Built:
        return Built()


SOURCE = cast(Source, Rows())
REPO = cast(type[Repository[Any]], UpgradeRepo)


@pytest.fixture
def known(monkeypatch: pytest.MonkeyPatch) -> None:
    real = registry.by_name
    monkeypatch.setattr(registry, "by_name", lambda name: REPO if name == "UpgradeRepo" else real(name))


def _draft() -> SubjectDraft:
    return SubjectDraft("GuildBonuses", "1.22", [draft_guess.draft_table("GuildBonuses", REPO, SOURCE)])


def _written_class(draft: SubjectDraft, text: str) -> Any:
    # The written imports name the repository's module and the View module; here the stand-in
    # repository is handed to the View module, run as a module of its own, and its Views to the subject.
    views = ModuleType(draft_source.views_module(draft.name))
    views.__dict__["UpgradeRepo"] = REPO
    sys.modules[views.__name__] = views
    source = [one for one in draft_source.views_source(draft).split("\n") if "import UpgradeRepo" not in one]
    exec(compile("\n".join(source), "written_views.py", "exec"), views.__dict__)
    lines = [one for one in text.split("\n") if "import UpgradeRepo" not in one and views.__name__ not in one]
    written = ModuleType("written_subject")
    written.__dict__.update({name: value for name, value in views.__dict__.items() if name.endswith("View")})
    sys.modules[written.__name__] = written
    exec(compile("\n".join(lines), "written.py", "exec"), written.__dict__)
    return written.__dict__[draft.name]


def test_every_kind_the_columns_register_has_its_options_typed() -> None:
    # A kind added to columns.py without its line in the schema would be one
    # the builder's form cannot offer.
    drawn = {draft_schema.KINDS[name].part for name in draft_schema.KINDS}
    assert set(Part.kinds.values()) == drawn
    for one in draft_schema.KINDS.values():
        assert set(one.options) <= set(one.part.options) | {"file", "template", "args", "named", "heads"}


def test_a_record_opens_into_sub_fields_and_a_list_of_records_into_one_column(known: None) -> None:
    table = _draft().tables[0]
    assert table.key == "name"
    assert [(one.kind, one.field) for one in table.columns] == [
        ("plain", "name"), ("text", "description"), ("amount", "max_level"),
        ("plain", "scaling.func"), ("amount", "scaling.x1"), ("list_of", "costs"), ("list_of", "levels"),
    ]
    each = table.columns[5].options["each"]
    assert (each["field"], [one["field"] for one in each["options"]["then"]]) == ("item", ["qty"])
    # A mapping of records has no kind: it is named, not dropped silently.
    assert table.left_out == ["by_name"]


def test_the_written_module_publishes_the_page_the_live_class_does(known: None) -> None:
    draft = _draft()
    text = draft_source.module_source(draft, "Guild bonuses.", "Guild bonuses.")
    assert 'value=lambda row: None if row.scaling is None else row.scaling.x1' in text
    assert "# Left out, no kind draws them as they stand: by_name" in text
    live = subject_draft.subject_class(draft)(SOURCE, "1.22").page().text
    written = _written_class(draft, text)(SOURCE, "1.22").page().text
    assert written == live
    # A drafted subject is written in the subject shape: its tables over Views, its rows typed.
    assert departures(text) == {}
    rows = json.loads(live)["_tables"]["upgrade"]["rows"]
    # The second row has no record: its sub-fields are empty, not an error.
    assert rows[0]["scaling_x1"] == 700 and rows[1].get("scaling_x1") is None


def test_a_draft_survives_its_json(known: None) -> None:
    draft = _draft()
    again = SubjectDraft.of(json.loads(json.dumps(draft.as_json())))
    assert again.as_json() == draft.as_json()


def test_every_kind_is_made_alike_live_and_written() -> None:
    needs: dict[str, dict[str, Any]] = {
        "picture": {"file": "Gem {name}.png", "size": 40},
        "template": {"template": "ClassIcon", "args": ["{name}"], "named": {"size": "38"}},
        "list_of": {"each": {"kind": "amount"}, "sep": {"field": "sep"}},
        "spread": {"heads": ["a", "b"], "each": {"kind": "amount"}},
        "text": {"fill": {"{": {"kind": "number", "field": "x", "options": {"format": "%.10g"}}, "#": ""}},
        "link": {"to": {"noted": "link"}},
        "level_group": {"max": {"field": "max_level"}, "body": [{"kind": "amount", "field": "x"}]},
    }
    for name in draft_schema.KINDS:
        draft = ColumnDraft(name, "Head", "value", needs.get(name, {}))
        live = subject_draft.build_part(draft, name)
        written = eval(draft_source.part_source(draft), {"col": col})
        assert type(written) is type(live), name
        assert written.declaration(lambda _row, _name: None, []) == live.declaration(lambda _row, _name: None, []), name


@pytest.mark.parametrize(("column", "said"), [
    (ColumnDraft("amount", "A", "a", {"commas": True}), "amount takes no option commas"),
    (ColumnDraft("picture", "P", None), "picture needs file"),
    (ColumnDraft("amount", "A", "a", {"whole": "yes"}), "whole takes a bool"),
    (ColumnDraft("sparkle", "A", "a"), "no column kind 'sparkle'"),
])
def test_a_draft_refuses_what_it_cannot_make(column: ColumnDraft, said: str) -> None:
    with pytest.raises(ValueError, match=said):
        subject_draft.build_part(column, "T.t[0]")


def test_a_table_refuses_an_option_a_table_does_not_take(known: None) -> None:
    draft = SubjectDraft("GuildBonuses", "1.22", [TableDraft("t", "UpgradeRepo", "name", [], {"sparkly": True})])
    with pytest.raises(ValueError, match="a table takes no option sparkly"):
        subject_draft.subject_class(draft)


def test_a_fact_repository_is_written_as_the_subjects_read_one() -> None:
    reference, imports = draft_source.repo_reference(BossRulesFacts)
    assert reference == "BossRulesFacts"
    assert imports == ["from idleonwikibot.repos.enemies.bosses.boss_rules_facts import BossRulesFacts"]


def test_a_subject_name_is_a_class_name() -> None:
    with pytest.raises(ValueError, match="CamelCase"):
        SubjectDraft.of({"name": "guild bonuses", "tables": [{}]})
