"""The bonus-notes check: a note row spelled unlike a bonus its list draws is a bonus drawn twice."""

from __future__ import annotations

from idleonwikibot.core.wiki.bonus_notes_check import (
    Finding,
    bonuses_of,
    findings,
    notes_page_of,
    undrawn,
)
from idleonwikibot.core.wiki.notes import NoteCall, note_calls

DATA = {
    "bonuses": {"More Coral": {}, "Coral Statue": {}, "Amarok Card": {}, "Included One": {}},
    "stats": {
        "Daily Coral": {"bonuses": ["More Coral", "Coral Statue"], "includes": ["Wider"]},
        "Wider": {"bonuses": ["Included One"], "includes": ["Daily Coral"]},
        "Skill AFK": {"bonuses": []},
    },
}
NOTES = """{| class="wikitable"
{{TableNote|Daily Coral|More coral|name=x|system=y|text=z}}
{{TableNote|Daily Coral|More Coral|text=exact name: a note on the row, not an added one}}
{{TableNote|Daily Coral|Billroy's shop|name=x|text=a hand row the data lacks}}
{{TableNote|Daily Coral|included-one|text=drawn through an included stat}}
{{TableNote|Other List|More coral|text=another list's row}}
|}"""


def _call(text: str) -> NoteCall:
    return note_calls(text, "BonusModifiers")[0][0]


def test_a_row_spelled_unlike_a_drawn_bonus_is_drawn_twice() -> None:
    texts = {"Coral Reef": "==Bonuses==\n{{BonusModifiers|title=Daily Coral|stat=Daily Coral}}"}
    got = findings(texts, {"Data:Coral Reef Notes": NOTES}, DATA)
    assert got == [
        Finding("same list", "Coral Reef", "Daily Coral", "Data:Coral Reef Notes", "More coral", "More Coral"),
        Finding("same list", "Coral Reef", "Daily Coral", "Data:Coral Reef Notes", "included-one", "Included One"),
    ]


def test_a_template_names_its_notes_page_and_an_article_has_its_own() -> None:
    assert notes_page_of("Coral Reef", _call("{{BonusModifiers|stat=A}}")) == "Data:Coral Reef Notes"
    assert notes_page_of("Template:Skillingbonus/General", _call("{{BonusModifiers|stat=A}}")) == ""
    assert notes_page_of("Template:Skillingbonus/General", _call("{{BonusModifiers|stat=A|notes=Data:Skilling Bonus Notes}}")) \
        == "Data:Skilling Bonus Notes"


def test_a_row_the_data_holds_under_another_stat_is_reported_apart() -> None:
    texts = {"Template:Skillingbonus/General": "{{BonusModifiers|title=Skill AFK|stat=Skill AFK|notes=Data:Skilling Bonus Notes}}"}
    notes = {"Data:Skilling Bonus Notes": "{{TableNote|Skill AFK|Amarok Card|text=x}}\n{{TableNote|Skill AFK|Unknown|text=y}}"}
    assert findings(texts, notes, DATA) == [
        Finding("other stat", "Template:Skillingbonus/General", "Skill AFK", "Data:Skilling Bonus Notes",
                "Amarok Card", "Amarok Card")]


def test_a_list_draws_its_stats_and_the_ones_they_include() -> None:
    assert bonuses_of(_call("{{BonusModifiers|stat=Daily Coral|bonuses=Amarok Card}}"), DATA) == {
        "More Coral", "Coral Statue", "Included One", "Amarok Card"}


def test_a_stat_with_bonuses_that_no_page_draws_is_listed() -> None:
    data = {"stats": {
        "Drawn": {"bonuses": ["A"], "includes": ["Through"]},
        "Through": {"bonuses": ["B"]},
        "Alone": {"bonuses": ["C"]},
        "Empty": {"bonuses": []},
        "OnlyIncluded": {"bonuses": []},
        "Parent": {"bonuses": [], "includes": ["OnlyIncluded"]},
    }}
    texts = {"Page": "{{BonusModifiers|title=x|stat=Drawn}}", "Other": "{{#invoke:Bonuses|list|stat = Missing}}"}
    assert undrawn(texts, data) == ["Alone", "OnlyIncluded"]
