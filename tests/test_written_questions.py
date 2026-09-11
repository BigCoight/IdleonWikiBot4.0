"""A question a person wrote down survives every regeneration of the report.

The other ten kinds of question are derived by sweeping the models and the
bundle, which is why the document says *do not hand-edit*. These are the ones no
sweep can raise, and the property that matters is that regenerating keeps them:
a hand-written question that a regeneration silently drops is worse than one
sitting in a note, because nobody finds out it has gone.
"""

from __future__ import annotations

import pytest

from idleonwikibot.core.tools.reports.question_finders import (
    WrittenQuestion,
    written_questions,
)
from idleonwikibot.core.tools.reports.question_renderers import (
    WRITTEN_AT,
    check_vocabulary,
    written_question,
)

#: The four findings that were sitting in task briefs for want of a home, and
#: the fifth this task added. Named by what they are about, because that is the
#: half of an entry a reader recognises.
EXPECTED = ("Qindicator", "PetStats", "GuildBonuses", "CoralReef", "NinjaInfo")


def test_the_findings_that_had_nowhere_to_live_are_in_it() -> None:
    about = " ".join(one.about for one in written_questions())
    for named in EXPECTED:
        assert named in about


def test_every_written_question_says_why_it_cannot_be_derived() -> None:
    # Without this the file becomes where a derivable question goes to stop
    # being re-taken: the sweep would find it on the next build and nobody
    # would notice it had been answered by hand instead.
    for one in written_questions():
        assert one.underived.strip()
        assert one.known.strip()
        assert one.ask.strip().endswith(("?", ".")), one.ask


def test_a_written_question_uses_only_the_game_s_own_words() -> None:
    # The document goes to somebody who has never seen this project, and the
    # rendered text is checked as a whole before anything is written. Checked
    # per entry as well, so a refusal names the entry rather than the document.
    for one in written_questions():
        text = f"{one.about} {one.ask} {one.known} {one.underived}"
        assert not check_vocabulary(text), one.about


def test_the_hand_written_section_says_that_it_is_hand_written() -> None:
    # A reader has to be able to tell which questions the code found and which
    # a person added. One section of its own, headed as such, is how.
    written = [
        WrittenQuestion(
            about="ExampleSection",
            ask="What is column 4 of ExampleSection?",
            known="Nothing reads it.",
            underived="nothing reads it, so there is no reader to name it by",
        )
    ]
    rendered = "\n".join(written_question(written))
    assert f"## {WRITTEN_AT}. Questions added by hand" in rendered
    assert "written out one at a time" in rendered
    assert "What is column 4 of ExampleSection?" in rendered
    assert "nothing reads it, so there is no reader to name it by" in rendered


def test_a_report_with_no_written_questions_has_no_such_section() -> None:
    # Adding the first entry cannot change how the rest of the document reads,
    # and taking the last one out leaves it as it was.
    assert written_question([]) == []


@pytest.mark.parametrize("field", ["about", "ask", "known", "underived"])
def test_an_entry_missing_a_key_is_refused_rather_than_skipped(
    field: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Skipping would drop a question in silence, which is the failure the file
    # exists to end.
    entry = {
        "about": "ExampleSection",
        "ask": "What is it?",
        "known": "Nothing.",
        "underived": "nothing reads it",
    }
    del entry[field]
    monkeypatch.setattr(
        "idleonwikibot.core.tools.reports.question_finders.load",
        lambda name: {"question": [entry]},
    )
    with pytest.raises(ValueError, match=field):
        written_questions()
