"""What a build gets called, when nobody types it.

The CLI's standing claim was that the game reads its version from the server and
so a name must be supplied. Measured across the whole archive on 2026-08-29, that
is false: **49 of 49 captures state a version in `RANDOlist` -- 21 matching their
label exactly, 28 agreeing via a hotfix suffix, none silent, none ambiguous.**
Decision 174 rests on that measurement and these tests pin what it turns on.

The dangerous half is the lettering, so most of this file is about when it is
*refused*. A wrong letter is a claim about where a build sits in the sequence,
`overrides/versions.toml`'s file order **is** that sequence, and the changelog
reads it -- so a mislettered capture silently reorders what came before what, in
the one directory nothing can regenerate.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.naming import CannotName, derive, next_letter
from idleonwikibot.core.store.versions import VersionLabel


def _archive(tmp_path: Path, *labels: str) -> Archive:
    """An archive that holds these labels and nothing else."""
    archive = Archive(tmp_path / "archive")
    for index, label in enumerate(labels):
        archive.versions.record(VersionLabel(sha256=str(index) * 64, label=label))
    return archive


def _rows(banner: str) -> list[list[str]]:
    """A `RANDOlist` shaped like the real one: the banner among other cells."""
    return [["Halloween_event", "Lv0"], [f"Royal_Guardian_{banner}", "Lv3"]]


class TestTheNameIsRead:
    def test_a_new_base_version_is_taken_as_it_stands(self, tmp_path: Path) -> None:
        name = derive(_archive(tmp_path, "1.19", "1.20"), _rows("v1.21"), letter=True)
        assert name.label == "1.21"
        assert not name.lettered

    def test_the_evidence_is_reported_with_the_name(self, tmp_path: Path) -> None:
        # A name nobody typed is a name nobody has checked, so the command says
        # what it read and what it concluded rather than only the answer.
        name = derive(_archive(tmp_path, "1.19"), _rows("v1.20"), letter=True)
        assert "1.20" in name.render()
        assert "states" in name.render()


class TestTheLetterIsInferred:
    def test_a_captured_base_makes_this_the_next_hotfix(self, tmp_path: Path) -> None:
        archive = _archive(tmp_path, "1.20", "1.20a", "1.20b")
        name = derive(archive, _rows("v1.20"), letter=True)
        assert name.label == "1.20c"
        assert name.lettered

    def test_a_gap_is_filled_rather_than_counted_past(self, tmp_path: Path) -> None:
        # Counting how many labels start with the base would give `1.20c` here
        # and claim this build comes after a `1.20b` that does not exist. The
        # letters are walked instead, so the first unused one wins.
        archive = _archive(tmp_path, "1.20", "1.20b")
        assert next_letter("1.20", {"1.20", "1.20b"}) == "1.20a"
        assert derive(archive, _rows("v1.20"), letter=True).label == "1.20a"

    def test_running_out_of_letters_stops_rather_than_reusing_one(self) -> None:
        taken = {"1.20"} | {f"1.20{c}" for c in "abcdefghijklmnopqrstuvwxyz"}
        with pytest.raises(CannotName, match="already captured"):
            next_letter("1.20", taken)


class TestTheLetterIsRefusedWhereOrderIsNotKnown:
    """`letter=False` is the whole of decision 175, and it is the safe default.

    `update` reads the *installed* build, which is by definition the newest
    thing Steam has, so "the next unused letter" is a fact there. Everywhere
    else -- `archive capture` on a recovered directory, and `sweep` and
    `recover`, which do not letter at all -- the build's place in the sequence
    is unknown, and a letter would be a guess dressed as a reading.
    """

    def test_a_captured_base_stops_the_command(self, tmp_path: Path) -> None:
        archive = _archive(tmp_path, "1.20", "1.20a")
        with pytest.raises(CannotName) as caught:
            derive(archive, _rows("v1.20"), letter=False)
        message = str(caught.value)
        assert "1.20a" in message  # says what it already holds
        assert "--version 1.20b" in message  # and what to type
        assert "--no-label" in message  # and the other way out

    def test_an_uncaptured_base_still_names_itself(self, tmp_path: Path) -> None:
        # Only the *lettering* is refused. A build whose stated version nothing
        # has claimed is unambiguous however it arrived, so it names itself and
        # `archive capture` needs no argument at all.
        archive = _archive(tmp_path, "1.19")
        assert derive(archive, _rows("v1.20"), letter=False).label == "1.20"


class TestABuildThatSaysNothing:
    def test_it_is_refused_rather_than_guessed_at(self, tmp_path: Path) -> None:
        # Decision 22 at the level of a whole build: a plausible label on a
        # capture is worse than no label, because the archive is committed and
        # every comparison made afterwards inherits it.
        with pytest.raises(CannotName) as caught:
            derive(_archive(tmp_path, "1.19"), [["PatchNotesInfo"], ["V1.00"]], letter=True)
        assert "--no-label" in str(caught.value)

    def test_a_bare_v_inside_a_word_does_not_count(self, tmp_path: Path) -> None:
        # The pattern is anchored on `_v`. `revamp1.20` was the real string that
        # made that necessary, and it is still in the game's data.
        with pytest.raises(CannotName):
            derive(
                _archive(tmp_path, "1.19"),
                [["Halloween_event", "Lv0", "revamp1.20"]],
                letter=True,
            )
