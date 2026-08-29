"""What the command line promises, pinned so a package split cannot quietly move it.

`cli/` is seventeen commands across thirteen modules. Nothing else in the tree
notices if one stops being registered, changes its place in `--help`, or loses a
flag, because argparse builds the whole surface at runtime out of whatever the
modules happen to do.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pytest

from idleonwikibot.core.cli import COMMAND_MODULES, build_parser
from idleonwikibot.core.cli.logic import _mismatch
from idleonwikibot.core.extract.source import BundleSource
from idleonwikibot.paths import EXPORTED_ROOT, SECTIONS_ROOT

#: Every command, in the order `--help` lists them. The order is a decision --
#: pipeline, then comparisons, then patch day -- not an alphabetisation, so it is
#: written out rather than derived.
COMMANDS = (
    "extract",
    "export",
    "validate",
    "logic",
    "sections",
    "sections-diff",
    "assets-diff",
    "logic-diff",
    "data-diff",
    "game",
    "app",
    "update",
    "archive",
    "changelog",
    "images",
    "sprites",
    "recover",
    "sweep",
    "release",
)

#: The commands that read or write `exported/`. Three of the diffs once had
#: `--exported-root` added by hand and four others that use the directory never
#: declared it at all, so the set is pinned rather than left to whoever edits a
#: parser next.
READS_THE_EXPORT = (
    "export",
    "validate",
    "assets-diff",
    "logic-diff",
    "data-diff",
    "update",
    "changelog",
    "images",
    "sprites",
    "sweep",
)


def _help(*command: str) -> None:
    """Print one command's help, which argparse does on its way to exiting."""
    with pytest.raises(SystemExit):
        build_parser().parse_args([*command, "--help"])


def test_help_lists_the_seventeen_commands_in_order(
    capsys: pytest.CaptureFixture[str],
) -> None:
    # A command module left out of COMMAND_MODULES disappears with no error at
    # all -- argparse only knows what it was told -- and a reordered tuple
    # silently reshuffles the help of the one document a new reader starts from.
    _help()
    text = capsys.readouterr().out
    positions = [text.index(name) for name in COMMANDS]
    assert positions == sorted(positions), "commands are out of their stated order"


def test_the_stated_commands_are_all_of_them() -> None:
    # Ordering alone is not enough, and this test is why the tuple above gained
    # `sprites` in Task 20: a command that is registered but unlisted satisfied
    # every assertion here, because `index` only looks up the names it was
    # given. `sprites` had been missing since it landed and nothing said so.
    parser = build_parser()
    registered = {
        name
        for action in parser._actions
        if isinstance(action, argparse._SubParsersAction)
        for name in action.choices
    }
    assert registered == set(COMMANDS)


def test_every_command_module_registers_itself() -> None:
    for module in COMMAND_MODULES:
        assert callable(module.add_parser), f"{module.__name__} has no add_parser"


def test_every_command_sets_a_callable_handler() -> None:
    # `main` asserts this at run time; asserting it here means a command whose
    # handler was never wired up fails the suite rather than the operator.
    for command, argv in _minimal_invocations().items():
        args = build_parser().parse_args(argv)
        assert callable(args.handler), f"{command} left no handler"


def test_the_export_root_is_declared_wherever_the_export_is_used(
    capsys: pytest.CaptureFixture[str],
) -> None:
    for command in COMMANDS:
        _help(command)
        text = capsys.readouterr().out
        declared = "--exported-root" in text
        assert declared == (command in READS_THE_EXPORT), (
            f"{command} {'declares' if declared else 'does not declare'} "
            f"--exported-root, which is not what READS_THE_EXPORT says"
        )


def test_archive_capture_declares_the_export_root_too(
    capsys: pytest.CaptureFixture[str],
) -> None:
    # `archive capture` is a subcommand, so it is not in COMMANDS, but it reads
    # `exported/<version>/` exactly as `update` does.
    _help("archive", "capture")
    assert "--exported-root" in capsys.readouterr().out


def test_the_roots_default_to_the_repository_and_not_the_working_directory() -> None:
    # Run from anywhere, the defaults have to point at this checkout. A relative
    # default would silently extract into whatever directory happened to be current.
    assert SECTIONS_ROOT.is_absolute()
    assert EXPORTED_ROOT.is_absolute()
    args = build_parser().parse_args(["sections", "--version", "1.19"])
    assert args.sections_root == SECTIONS_ROOT


def test_a_bare_markdown_flag_is_distinguishable_from_no_flag_at_all() -> None:
    # `--markdown` means "the default directory" and `--markdown DIR` means DIR,
    # so both a bare flag and an absent one give None and the value cannot say
    # which happened. This used to be settled by looking at `sys.argv`, which is
    # the process's argv -- so `main(["logic", ..., "--markdown"])` wrote nothing
    # and reported success. SUPPRESS leaves the attribute off instead.
    parser = build_parser()
    absent = parser.parse_args(["logic", "--version", "1.19"])
    assert not hasattr(absent, "markdown")

    bare = parser.parse_args(["logic", "--version", "1.19", "--markdown"])
    assert hasattr(bare, "markdown")
    assert bare.markdown is None

    explicit = parser.parse_args(
        ["logic", "--version", "1.19", "--markdown", "somewhere"]
    )
    assert explicit.markdown == Path("somewhere")


def test_a_changelog_writes_its_pages_into_the_export_by_default() -> None:
    # Off by default until Task 26, so `changelog 1.19 1.20` touched no pages at
    # all. The guard was written when a page was a flat file named for the
    # label; keyed to the capture, re-reading a comparison writes exactly the
    # page it should.
    args = build_parser().parse_args(["changelog", "1.19", "1.20"])
    assert args.markdown is None
    assert not args.no_markdown
    assert args.exported_root == EXPORTED_ROOT


def test_with_proposals_defaults_off_and_parses() -> None:
    parser = build_parser()
    default = parser.parse_args(["logic", "--version", "1.19"])
    assert default.with_proposals is False

    asked = parser.parse_args(["logic", "--version", "1.19", "--with-proposals"])
    assert asked.with_proposals is True


class TestWithProposalsAndMarkdown:
    """Task 25 Part A, reversed 2026-08-27: the maintainer chose to allow this
    combination rather than refuse it, so a proposal can be exported to disk.
    """

    def test_a_written_proposal_is_marked_and_warned_about(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
        newest_capture_label: str,
    ) -> None:
        import shutil

        from idleonwikibot.core.cli.logic import run
        from idleonwikibot.repos.overrides import OVERRIDES_DIR, load
        from idleonwikibot.repos.overrides import logic_inputs as logic_inputs_table
        from idleonwikibot.repos.overrides import save_indexes as save_indexes_table

        fake = tmp_path / "overrides"
        fake.mkdir()
        (fake / "save_indexes.toml").write_text(
            '[[entry]]\n'
            'container = "OptionsListAccount"\n'
            "index = 42\n"
            'name = "Some guess"\n'
            'verdict = "proposed"\n'
            'source = "write"\n'
            'evidence = "test"\n',
            encoding="utf-8",
        )
        # `logic_inputs` joined the files a decipher reads when Task 27 gave
        # `--with-proposals` its second kind of name.
        for name in ("logic_ids", "placeholders", "section_indexes", "logic_inputs"):
            source_file = OVERRIDES_DIR / f"{name}.toml"
            if source_file.exists():
                shutil.copy(source_file, fake / f"{name}.toml")
        monkeypatch.setattr("idleonwikibot.repos.overrides.OVERRIDES_DIR", fake)
        load.cache_clear()
        save_indexes_table.cache_clear()
        logic_inputs_table.cache_clear()

        bundle = tmp_path / "N.js"
        bundle.write_bytes(
            b'r._customBlock_Demo = function (e) {'
            b'if ("T" == e) return a.engine.getGameAttribute("OptionsListAccount")[42];'
            b"};"
        )
        destination = tmp_path / "out"
        args = argparse.Namespace(
            bundle=bundle,
            version=newest_capture_label,
            with_proposals=True,
            markdown=destination,
        )

        try:
            assert run(args) == 0
        finally:
            load.cache_clear()
            save_indexes_table.cache_clear()
            logic_inputs_table.cache_clear()

        out = capsys.readouterr().out
        assert "WARNING" in out
        assert str(destination) in out
        # The warning has to name both kinds of proposal, or a reader who only
        # turned the flag on for input names will not know what else went in.
        assert "save slots and rule inputs" in out
        page = (destination / "Demo.md").read_text(encoding="utf-8")
        assert "42 ?Some guess" in page


def test_an_unknown_command_is_rejected_rather_than_ignored() -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["nosuchcommand"])


def _minimal_invocations() -> dict[str, list[str]]:
    """The shortest argument list each command accepts, for parser-level checks."""
    version = ["--version", "1.19"]
    pair = ["1.18", "1.19"]
    return {
        "extract": ["extract", *version],
        "export": ["export", *version],
        "validate": ["validate", *version, "--reference", "somewhere"],
        "logic": ["logic", *version],
        "sections": ["sections", *version],
        "sections-diff": ["sections-diff", *pair],
        "assets-diff": ["assets-diff", *pair],
        "logic-diff": ["logic-diff", *pair],
        "data-diff": ["data-diff", *pair],
        "game": ["game"],
        "app": ["app"],
        "update": ["update", "--label", "1.20"],
        "archive list": ["archive", "list"],
        "archive capture": ["archive", "capture", *version],
        "archive relabel": ["archive", "relabel", "1.19", "1.19a"],
        "archive forget": ["archive", "forget", "1.19"],
        "changelog": ["changelog"],
        "images": ["images", *version],
        "release": ["release"],
    }


def test_the_parser_is_built_fresh_each_time() -> None:
    # argparse parsers hold mutable state; a shared one would accumulate defaults
    # between calls, which matters because the tests and `main` both build one.
    assert build_parser() is not build_parser()
    assert isinstance(build_parser(), argparse.ArgumentParser)


class TestLogicRefusesAMismatchedVersion:
    """`--version` names the build, and the command checks that it does.

    It used to name only which sections supplied the annotator's names, while
    the bundle parsed was whatever Steam had on disk. The morning after a patch,
    `logic --version 1.20 --markdown` therefore wrote the *new* build's rules
    into `exported/1.20/logic/` under the old build's name, silently -- and that
    artefact is what `logic-diff` compares and what the archive keeps, in the one
    directory that cannot be rebuilt from anything.
    """

    def installed(self) -> BundleSource:
        return BundleSource(data=b"", origin="app.asar", sha256="abc123def456")

    def test_the_installed_build_is_accepted(self) -> None:
        assert _mismatch("1.20a", self.installed(), "1.20a") is None

    def test_another_version_is_refused_and_told_what_is_installed(self) -> None:
        message = _mismatch("1.19", self.installed(), "1.20a")
        assert message is not None
        assert "1.19 does not name the installed build" in message
        assert "'1.20a'" in message
        assert "abc123def456" in message
        assert "--bundle" in message

    def test_an_unlabelled_install_is_refused_too(self) -> None:
        # It might be the named build and it might be the one Steam updated an
        # hour ago. Nothing tells them apart, so nothing may assume one.
        message = _mismatch("1.19", self.installed(), None)
        assert message is not None
        assert "has no label yet" in message
