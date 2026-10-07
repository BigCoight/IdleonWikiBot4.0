"""A notes page read as Module:Notes reads it, and the notes rule held against declared tables."""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.notes import audit, note_calls

PAGE = """{{MessageBox|content=How to add a note}}
<code><nowiki>{{TableNote|table|row|column=text}}</nowiki></code>
<!-- {{TableNote|styles|Kinesis|text=commented out}} -->
{| class="wikitable"
{{TableNote|styles|Kinesis|text=See [[Divinity#Styles|the styles]] and {{Icons|Coins|text=x}}}}
{{tableNote|styles|Chakra|note=Only in [[World 5]]}}
{{TableNote|styles|Focus|text=never closed
{{TableNote|styles|Mantra|level=10}}
|}
"""

TABLES: dict[str, Any] = {
    "styles": {
        "key": "name",
        "columns": [
            {"id": "text", "kind": "text", "field": "desc"},
            {"id": "level", "kind": "amount", "field": "level_required"},
            {"id": "remark", "kind": "note"},
        ],
        "rows": [
            {"name": "Kinesis", "desc": "Gives 1 Divinity", "level_required": 0},
            {"name": "Chakra", "desc": "Gives 2 Divinity", "level_required": 5},
            {"name": "Mantra", "desc": "Gives 1 EXP", "level_required": None},
        ],
    }
}


def test_a_page_is_read_as_the_wiki_reads_it() -> None:
    calls, problems = note_calls(PAGE)
    # The <nowiki> example and the commented line are not notes; a link's and a
    # template's own pipes stay inside the argument.
    assert [call.args for call in calls] == [("styles", "Kinesis"), ("styles", "Chakra"), ("styles", "Mantra")]
    assert calls[0].named == {"text": "See [[Divinity#Styles|the styles]] and {{Icons|Coins|text=x}}"}
    # The template's name is matched as MediaWiki matches it: either case of
    # its first letter only.
    assert calls[1].named == {"note": "Only in [[World 5]]"}
    # One call left open is reported with its line, and the rest are still read.
    assert problems == ["line 7: a TableNote call has no closing braces"]


def test_a_note_filling_what_the_data_leaves_empty_is_refused() -> None:
    # Mantra's level is None in the data: the note is the only place the value
    # is, and a table must stand with its notes page emptied of game facts.
    calls, _problems = note_calls(PAGE)
    found = audit(TABLES, calls, "Data:Divinity Notes")
    assert found == ["Data:Divinity Notes line 8: styles|Mantra fills level, which the data leaves empty; "
                     "the value belongs in the data"]


def test_the_editors_own_fields_and_columns_are_theirs() -> None:
    page = ("{{TableNote|styles|Kinesis|remark=Seen first}}\n{{TableNote|styles|Chakra|note=x|row=style='a'}}\n"
            "{{TableNote|styles|Chakra|text=Reworded}}\n")
    calls, _problems = note_calls(page)
    assert audit(TABLES, calls, "Data:X Notes") == []


def test_a_note_on_no_row_or_no_column_is_named() -> None:
    page = "{{TableNote|styles|Nobody|text=x}}\n{{TableNote|styles|Kinesis|colour=red}}\n"
    calls, _problems = note_calls(page)
    assert audit(TABLES, calls, "Data:X Notes") == [
        "Data:X Notes line 1: styles|Nobody matches no row",
        "Data:X Notes line 2: styles|Kinesis sets colour, which the table does not declare",
    ]
