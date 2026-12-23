"""A section a build lacks is a read, so what was built without it is rebuilt once it appears."""

from __future__ import annotations

from conftest import MakesBuild

from idleonwikibot.repos._core.reads import Reads, recording


def test_asking_for_a_missing_section_records_it(tmp_build: MakesBuild) -> None:
    build = tmp_build(Present=[1])
    reads = Reads()
    with recording(reads):
        assert not build.has_section("_server_vars")
        assert build.has_section("Present")
    assert any("_server_vars" in one for one in reads.inputs)
