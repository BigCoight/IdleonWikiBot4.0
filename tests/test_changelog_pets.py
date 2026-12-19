"""A pet on the changelog links the Pets page: no pet has a page of its own."""

from __future__ import annotations

from idleonwikibot.core.diff.presentation.model_style import style_for
from idleonwikibot.core.diff.subjects import SubjectKind
from idleonwikibot.core.wiki.subject_drawings import drawing, heading_kind, is_drawn


def test_a_companion_row_is_drawn_as_a_pet_not_as_its_monster() -> None:
    # Keyed in the monster namespace, so only the model's own kind keeps it
    # from being drawn as a monster with a page of its own.
    assert style_for("CompanionRepo").names is not None
    assert heading_kind(style_for("CompanionRepo")) is SubjectKind.Pet
    assert heading_kind(style_for("EnemyRepo")) is SubjectKind.Monster


def test_a_pet_links_the_pets_page_from_its_picture_and_its_name() -> None:
    drawn = drawing(SubjectKind.Pet, "Guppy")
    assert drawn == "[[File:Guppy Idle.gif|36px|link=Pets]] [[Pets|Guppy]]"
    assert "MonsterDisplay" not in drawn


def test_a_drawn_pet_is_not_given_a_second_picture() -> None:
    assert is_drawn(drawing(SubjectKind.Pet, "Guppy"))
    assert not is_drawn("Guppy")
