"""Tests for the wikitext serialiser and for the comparison against 3.0.

The rules pinned here are the ones a page is silently wrong about: a parameter
written when it should have been left out, a value invented where there is none,
and the difference between a note nobody wrote and a note that is empty.
"""

from __future__ import annotations

import json
from collections.abc import Callable
from types import SimpleNamespace

from idleonwikibot.core.wiki import template
from idleonwikibot.core.wiki.compare import Kind, classify, compare_page
from idleonwikibot.core.wiki.npc import (
    FILLER,
    _requirements,
    _said,
    _summary,
    dialogue_row,
    infobox,
    quest_row,
    spoken,
)
from idleonwikibot.core.wiki.prose import Prose
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subjects import item_source, item_uses, npc, quest
from idleonwikibot.models.npc.dialogue import DialogueLine, Quest
from idleonwikibot.models.npc.npc import Npc
from idleonwikibot.models.npc.npc_head import NpcHead
from idleonwikibot.repos.version import Version

#: An NPC whose page has not been read, so nothing is known about its prose --
#: `notes=None` rather than `""`, which would say the page carries the parameter
#: and nobody has filled it in. The two render differently and both occur.
EMPTY = Prose(title="Someone", notes=None, quests={})

#: An NPC whose page carries an empty `notes`, which is what most of the wiki's
#: own pages do.
BLANK_NOTES = Prose(title="Someone", notes="", quests={})


def test_a_parameter_with_no_value_is_left_out_entirely() -> None:
    # On the wiki an empty parameter and an absent one render differently, and
    # the templates were written against pages where the absent ones were absent.
    assert template.parameters([("world", "Blunder Hills"), ("location", "")]) == (
        "|world=Blunder Hills\n"
    )


def test_a_parameter_the_template_lays_out_around_is_written_when_empty() -> None:
    written = template.parameters([("notes", "")], always=("notes",))
    assert written == "|notes=\n"


def test_the_games_blank_marker_never_reaches_a_page() -> None:
    # `00` is what the game writes for "nothing here" in a text column. It is
    # neither zero nor empty, so without this it reaches the page as a value.
    assert template.parameters([("tier", "00")]) == ""


def test_a_lead_parameter_shares_the_opening_line() -> None:
    assert template.block("Quest", [], lead=("name", "A Quest")) == (
        "{{Quest|name=A Quest\n}}\n"
    )


def test_the_games_line_break_becomes_the_wikis() -> None:
    assert _said("First @ Second") == "First<br>Second"


def test_a_run_of_breaks_is_one_break() -> None:
    # The game pads a box with runs of them; the run is one line break.
    assert _said("the boost! @ @ @ @ You can view") == "the boost!<br>You can view"


def test_a_break_at_either_end_is_dropped() -> None:
    assert _said("@ First @") == "First"


def test_the_filler_line_is_not_dialogue() -> None:
    # The game gives it to totems, stations and buttons it registers as NPCs.
    npc = SimpleNamespace(dialogue=[
        SimpleNamespace(text="Hello."),
        SimpleNamespace(text=FILLER),
        SimpleNamespace(text="Goodbye."),
    ])
    assert [(at, str(one.text)) for at, one in spoken(npc)] == [(1, "Hello."), (3, "Goodbye.")]


def test_a_quests_summary_is_the_words_after_the_marker() -> None:
    said = "Go on then @ QUEST:Fetch me a bucket."
    assert _summary(said) == "Fetch me a bucket."


def test_a_line_that_is_not_a_quest_keeps_all_of_its_words() -> None:
    assert _summary("Nothing to ask of you.") == "Nothing to ask of you."


def _quest(**fields: object) -> Quest:
    base: dict[str, object] = {
        "index": 0,
        "internalName": "Someone0",
        "name": "A Quest",
        "difficulty": 2,
        "text": "Say hello @ QUEST:Fetch me a bucket.",
        "consumeItems": True,
    }
    return Quest.model_validate(base | fields)


class _NoLookups:
    """Stands in for the repositories a quest's rewards would be resolved against.

    The rows under test carry neither rewards nor requirements, so nothing here
    is called; it is present so the signature is honoured rather than the
    function reshaped for the test.
    """


def test_every_parameter_of_a_quest_row_is_written_even_when_empty() -> None:
    # The template lays the row out around them, so an absent one shifts what
    # follows and the rest of the row lands in the wrong fields.
    row = quest_row(_quest(text=""), EMPTY, _NoLookups())  # type: ignore[arg-type]
    assert row == (
        "{{Quest|name=A Quest\n"
        "|text=\n"
        "|difficulty=2\n"
        "|requirements=\n"
        "|consumed=Yes\n"
        "|rewards=\n"
        "|notes= \n"
        "}}\n"
    )


class _Problems:
    """A version that records the problems reported to it."""

    def __init__(self) -> None:
        self.seen: list[str] = []

    def problem(self, message: str) -> None:
        self.seen.append(message)


def _conditions(*rows: list[str]) -> tuple[str, list[str]]:
    """A custom quest's requirement text, and the problems it reported."""
    version = _Problems()
    looked = SimpleNamespace(version=version)
    conditions = [
        {"description": one[0], "target": one[1], "comparison": one[2], "start": one[3]}
        for one in rows
    ]
    text = _requirements(_quest(customRequirements=conditions), looked)  # type: ignore[arg-type]
    return text, version.seen


def test_a_condition_the_game_checks_as_at_least_is_written_with_its_sign() -> None:
    # The game passes `GreaterEqual` when the count equals the target.
    text, seen = _conditions(
        ["Poops_Defeated:", "40", "GreaterEqual", "0"],
        ["Time_Left:", "1", "GreaterEqual", "200"],
    )
    assert (text, seen) == ("Poops Defeated: ≥ 40, Time Left: ≥ 1", [])


def test_a_condition_the_game_checks_as_at_most_is_written_with_its_sign() -> None:
    assert _conditions(["Hits_Taken:", "3", "LesserEqual", "0"]) == (
        "Hits Taken: ≤ 3", [])


def test_a_comparison_the_game_does_not_check_is_reported_and_shown() -> None:
    text, seen = _conditions(["Kills:", "5", "Greater", "0"])
    assert text == "Kills: Greater 5"
    assert len(seen) == 1 and "'Greater'" in seen[0]


def test_a_quest_nobody_wrote_a_note_for_is_not_a_quest_with_an_empty_note() -> None:
    # A space says nobody has written one; nothing says somebody looked and had
    # nothing to say. Collapsing the two claims every unwritten note was checked.
    written = Prose(title="Someone", notes="", quests={"A Quest": ""})
    assert "|notes=\n" in quest_row(_quest(), written, _NoLookups())  # type: ignore[arg-type]
    assert "|notes= \n" in quest_row(_quest(), EMPTY, _NoLookups())  # type: ignore[arg-type]


def test_a_dialogue_line_that_offers_a_quest_names_it() -> None:
    line = DialogueLine.model_validate(
        {"index": 3, "kind": "None", "text": "Hello", "nextIndex": 4, "name": "A Quest"}
    )
    assert dialogue_row(line) == "{{dialogue/row|text=Hello|quest=A Quest}}\n"


def test_a_dialogue_line_that_offers_nothing_carries_no_quest() -> None:
    line = DialogueLine.model_validate(
        {"index": 3, "kind": "None", "text": "Hello", "nextIndex": 4}
    )
    assert dialogue_row(line) == "{{dialogue/row|text=Hello}}\n"


def test_an_npc_with_nothing_known_about_it_states_nothing() -> None:
    # The reference writes `Unknown` into every field it has no value for, which
    # reaches the page looking exactly like an answer.
    npc = Npc.model_validate({"internalName": "Someone", "name": "Someone"})
    assert infobox(npc, EMPTY) == "{{npc\n}}\n"


def test_the_quest_count_is_counted_rather_than_carried() -> None:
    npc = Npc.model_validate(
        {
            "internalName": "Someone",
            "name": "Someone",
            "head": NpcHead(world="Blunder Hills"),
            "quests": [_quest(), _quest(index=1)],
        }
    )
    assert "|noquest=2\n" in infobox(npc, EMPTY)


def test_a_birth_weight_keeps_its_decimal_part() -> None:
    npc = Npc.model_validate(
        {
            "internalName": "Someone",
            "name": "Someone",
            "head": NpcHead(world="Blunder Hills", birth_weight=12),
        }
    )
    assert "|birthweight=12.0\n" in infobox(npc, EMPTY)


def test_punctuation_the_reference_lost_is_not_a_difference_in_the_data() -> None:
    kind = classify(
        "{{dialogue/row|text=Well now what}}",
        "{{dialogue/row|text=Well now, what}}",
    )
    assert kind is Kind.PUNCTUATION


def test_a_value_the_reference_truncated_is_named_as_its_own() -> None:
    assert classify("|starsign=eo", "|starsign=Leo") is Kind.TRUNCATION


def test_the_references_placeholder_is_not_a_value_we_are_missing() -> None:
    assert classify("|npcType=Unknown", "") is Kind.PLACEHOLDER


def test_a_value_that_is_simply_different_is_left_for_a_person() -> None:
    # Nothing in the two files says whether the game moved or we render it
    # differently, and a tool that guessed would be believed.
    assert classify("|noquest=3", "|noquest=4") is Kind.VALUE


def test_comparing_a_page_reports_one_difference_per_line() -> None:
    found = compare_page("Someone", "|world=A\n|location=B\n", "|world=A\n|location=C\n")
    assert [(one.kind, one.reference, one.ours) for one in found] == [
        (Kind.VALUE, "|location=B", "|location=C")
    ]


def test_an_npc_is_published_under_its_pages_title(extracted: Callable[[str], Version]) -> None:
    # `wiki_names` gives `Dog_Bone` the page `Dog Bone (NPC)`, since an item
    # holds the name, and `D._Coral` the page `Dancing Coral`. Every row that
    # names an NPC links to it, so every row carries the page's title.
    source = Source.for_version(extracted("1.22"))
    names = {row["name"] for row in npc.npc_rows(source)}
    assert {"Dog Bone (NPC)", "Dancing Coral"} <= names
    assert not {"Dog Bone", "D. Coral"} & names
    assert {row["npc"] for row in quest.quest_rows(source)} >= {"Dog Bone (NPC)"}
    sources = json.loads(item_source.item_source_data(source, "1.22").text)["sources"]
    assert "Dog Bone" not in {row.get("reference") for row in sources if row.get("kind") == "Quest"}
    uses = json.loads(item_uses.item_uses_data(source, "1.22").text)["uses"]
    assert not [row for row in uses if str(row.get("key")).startswith("Dog Bone: ")]


def test_only_bandit_bob_hands_over_cards_at_the_first_meeting(extracted: Callable[[str], Version]) -> None:
    rows = npc.npc_rows(Source.for_version(extracted("1.22")))
    granted = {row["name"]: row["cardGrant"] for row in rows if "cardGrant" in row}
    assert granted == {"Bandit Bob": {"card": "Bandit Bob Card", "quantity": 10.0,
                                      "condition": "first_meeting", "platform": 0}}
