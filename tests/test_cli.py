"""What the command line promises, pinned so a package split cannot quietly move it.

`cli/` is seventeen commands across thirteen modules. Nothing else in the tree
notices if one stops being registered, changes its place in `--help`, or loses a
flag, because argparse builds the whole surface at runtime out of whatever the
modules happen to do.
"""

from __future__ import annotations

import argparse
import re
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from idleonwikibot.core.cli import COMMAND_MODULES, build_parser
from idleonwikibot.paths import ARCHIVE_ROOT, EXPORTED_ROOT, SECTIONS_ROOT
from idleonwikibot.repos._core import overrides
from idleonwikibot.repos._core.version import Version

#: Every command, in the order `--help` lists them. The order is a decision --
#: pipeline, then comparisons, then patch day -- not an alphabetisation, so it is
#: written out rather than derived.
COMMANDS = (
    "extract",
    "export",
    "validate",
    "wiki",
    "wiki-changes",
    "wiki-diff",
    "wiki-upload",
    "wiki-prose",
    "wiki-data",
    "wiki-update",
    "wiki-publish",
    "wiki-preview",
    "wiki-module",
    "wiki-pages",
    "wiki-edit-once",
    "wiki-item-migrate",
    "wiki-build-names", "wiki-history-calls",
    "wiki-files",
    "wiki-pictures",
    "wiki-animations",
    "unread-bonuses",
    "wiki-sailing-map",
    "wiki-world-maps",
    "wiki-glyphs",
    "wiki-star-maps",
    "wiki-lab-board",
    "wiki-sandbox",
    "wiki-purge",
    "wiki-check",
    "wiki-help-index",
    "update-checklist",
    "logic",
    "sections",
    "new-repo",
    "new-fact",
    "new-subject",
    "sections-diff",
    "assets-diff",
    "logic-diff",
    "data-diff", "output-compare", "check", "library", "health", "known-failures", "install-hooks", "guards", "precommit", "review-measure", "move-places",
    "game",
    "server",
    "commands",
    "naming",
    "app",
    "update", "promote-overlay", "update-report",
    "not-yet-read",
    "facts-history",
    "archive", "bonus-evidence", "bonus-sweep", "try-rule",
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
    "export", "bonus-evidence", "bonus-sweep",
    "update-checklist",
    "validate",
    # All four wiki commands live under `exported/<version>/wikitext/`: one
    # writes it, one writes the changelog beside it, one scores it against a
    # reference, and one reads it back to decide what to send.
    "wiki",
    "wiki-changes",
    "wiki-diff",
    "wiki-upload",
    # Reads the History index `wiki-changes` writes beside the changelog.
    "wiki-history-calls",
    # Writes the build's picture index, `exported/<version>/pictures.json`.
    "wiki-pictures",
    # `logic --markdown` writes into `exported/<version>/logic/` and had no
    # `--exported-root` to say so -- a root it wrote under but could not be
    # pointed at. Rule 5: roots follow use.
    "logic",
    # `naming` reads the deciphered corpus out of `exported/<version>/logic/`
    # to count how many rules a name would appear in, so it is pointable at the
    # same root the corpus was written under.
    "naming",
    "assets-diff",
    "logic-diff",
    "data-diff",
    "update",
    # Writes the build's update report beside its export.
    "update-report",
    # Reads the build's rules and handlers and writes its lists beside them.
    "not-yet-read",
    "changelog",
    "images",
    "sprites",
    "sweep",
    # All read the `images` export: one uploads from it, the others draw the
    # Sailing map, the world maps, the glyphs and the star maps from it into
    # `exported/<version>/wiki/files/`.
    "wiki-files",
    "wiki-sailing-map",
    "wiki-world-maps",
    "wiki-glyphs",
    "wiki-star-maps",
    "wiki-lab-board",
    # Reads the changelog pages under `exported/<version>/wikitext/`.
    "wiki-publish",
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
    # Whole words, not substrings: the program's own name holds `wiki`, and a
    # plain search finds that first and calls every command out of order.
    positions = [_where(text, name) for name in COMMANDS]
    assert positions == sorted(positions), "commands are out of their stated order"


def _where(text: str, name: str) -> int:
    found = re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", text)
    assert found is not None, f"{name} is not in the help at all"
    return found.start()


def test_the_stated_commands_are_all_of_them() -> None:
    # Ordering alone is not enough, and this test is why the tuple above gained
    # A command that is registered but unlisted satisfies an assertion that
    # only looks up the names it was given -- which is how `sprites` stayed
    # missing from the list from the day it landed, with nothing saying so.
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
    # A guard against overwriting is written for pages that are flat files
    # named for the label. Keyed to the capture, re-reading a comparison writes
    # exactly the page it should, so writing is the default.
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
    """The combination is allowed rather than refused, so a proposal can be
    exported to disk. The warning is what carries the risk.
    """

    def test_a_written_proposal_is_marked_and_warned_about(
        self,
        tmp_path: Path,
        monkeypatch: pytest.MonkeyPatch,
        capsys: pytest.CaptureFixture[str],
        newest: Callable[[], Version],
    ) -> None:
        from conftest import fake_overrides

        from idleonwikibot.core.cli.logic import run

        # `logic_inputs` is the second kind of name `--with-proposals` shows,
        # so a decipher reads it too.
        fake = fake_overrides(
            tmp_path,
            copy=("logic_ids", "placeholders", "section_indexes", "logic_inputs"),
            write={
                "save_indexes": '[[entry]]\n'
                'container = "OptionsListAccount"\n'
                "index = 42\n"
                'name = "Some guess"\n'
                'verdict = "proposed"\n'
                'source = "write"\n'
                'evidence = "test"\n'
            },
        )
        monkeypatch.setattr("idleonwikibot.repos._core.overrides.loader.OVERRIDES_DIR", fake)
        overrides.forget_everything_read()

        bundle = tmp_path / "N.js"
        bundle.write_bytes(
            b'r._customBlock_Demo = function (e) {'
            b'if ("T" == e) return a.engine.getGameAttribute("OptionsListAccount")[42];'
            b"};"
        )
        destination = tmp_path / "out"
        args = argparse.Namespace(
            bundle=bundle,
            version=newest().version,
            with_proposals=True,
            colour=False,
            markdown=destination,
            # `logic` resolves `--version` through the archive now, so it needs
            # to be told which archive even when `--bundle` wins outright.
            archive_root=ARCHIVE_ROOT,
        )

        try:
            assert run(args) == 0
        finally:
            # Two things have to happen in this order, and naming three caches
            # by hand did neither. Put the real overrides back *first*: clearing
            # while the fake is still patched in leaves the next read to refill
            # from it. Then clear *every* cached reader, not the three this test
            # happens to know about -- `forget_everything_read` exists because
            # the list only grows, and the readers left holding the fake are the
            # ones nobody thought of. Leaking either way gives every later test
            # in the process an override tree with one invented
            # `OptionsListAccount` row and none of the real ones, which surfaces
            # as `test_save_slots.py` failing on a `Holes` entry that is on disk
            # -- and only when the two files land in the same worker.
            monkeypatch.undo()
            overrides.forget_everything_read()

        out = capsys.readouterr().out
        assert "WARNING" in out
        assert str(destination) in out
        # The warning has to name both kinds of proposal, or a reader who only
        # turned the flag on for input names will not know what else went in.
        assert "save slots and rule inputs" in out
        # Read with the highlighting taken back off: the proposal is split
        # into a slot number, its `?` and the proposed name, each its own kind,
        # and what this test is about is that the mark reached the page at all.
        page = re.sub(
            r"</?span[^>]*>", "", (destination / "Demo.md").read_text(encoding="utf-8")
        )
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
        "new-repo": ["new-repo", "Thing", "--section", "Stuff"],
        "commands": ["commands"],
        "sections-diff": ["sections-diff", *pair],
        "assets-diff": ["assets-diff", *pair],
        "logic-diff": ["logic-diff", *pair],
        "data-diff": ["data-diff", *pair],
        "game": ["game"],
        "app": ["app"],
        # `--label` is retired and `--version` is an override,
        # so the shortest `update` is now the bare word: it reads the installed
        # build and names it out of RANDOlist.
        "update": ["update"],
        "archive list": ["archive", "list"],
        # `--from` names the extracted directory and `--version` the capture;
        # with only `--version` the directory is assumed to share the name.
        "archive capture": ["archive", "capture", *version],
        "archive relabel": ["archive", "relabel", "1.19", "1.19a"],
        "archive forget": ["archive", "forget", *version],
        "changelog": ["changelog"],
        "images": ["images", *version],
        "release": ["release"],
        "promote-overlay": ["promote-overlay", "claude/merged"],
    }


def test_the_parser_is_built_fresh_each_time() -> None:
    # argparse parsers hold mutable state; a shared one would accumulate defaults
    # between calls, which matters because the tests and `main` both build one.
    assert build_parser() is not build_parser()
    assert isinstance(build_parser(), argparse.ArgumentParser)


class TestLogicResolvesTheVersionThroughTheArchive:
    """`--version` names the build, and now *fetches* it.

    It used to name only which sections supplied the annotator's names, while
    the bundle parsed was whatever Steam had on disk. The morning after a patch,
    `logic --version 1.20 --markdown` therefore wrote the *new* build's rules
    into `exported/1.20/logic/` under the old build's name, silently -- and that
    artefact is what `logic-diff` compares and what the archive keeps, in the one
    directory that cannot be rebuilt from anything.

    **There is no refusal, because there is no case to refuse**: the label is
    how the bundle is chosen, so the label and the bundle cannot disagree. These
    tests pin the replacement rather than a guard, because the guarantee is the
    same one --
    a build's rules are never written under another build's name -- and only the
    mechanism changed.
    """

    def archive(self, tmp_path: Path) -> Any:
        """An archive holding exactly one capture, 1.19, with its bundle.

        The label goes through `versions.toml` rather than onto the entry,
        because that is where a label lives -- an entry's `label`
        is resolved from the table when the register is read, and falls back to
        the short hash. Setting it directly would build a fixture the real code
        never produces.
        """
        from idleonwikibot.core.store.archive import Archive
        from idleonwikibot.core.store.entry import VersionEntry
        from idleonwikibot.core.store.versions import VersionLabel

        archive = Archive(tmp_path / "archive")
        archive.versions.record(VersionLabel(sha256="a" * 64, label="1.19"))
        archive.register(
            VersionEntry(
                sha256="a" * 64,
                label="1.19",
                captured="2026-01-01",
                directory="a" * 12,
            )
        )
        archive.store_bundle("a" * 64, b"// 1.19's bundle")
        return archive

    def test_a_captured_label_reads_that_capture_s_own_bundle(
        self, tmp_path: Path
    ) -> None:
        # The whole point. `--version 1.19` used to mean "call the output 1.19";
        # it now means "read 1.19", so the two can no longer come apart.
        from idleonwikibot.core.cli.resolve import bundle_for

        resolved = bundle_for(self.archive(tmp_path), "1.19")
        assert resolved.label == "1.19"
        assert resolved.source is not None
        assert resolved.source.data == b"// 1.19's bundle"
        assert "1.19" in resolved.source.origin
        assert not resolved.fell_back

    def test_no_label_reads_the_newest_capture_rather_than_the_installed_build(
        self, tmp_path: Path
    ) -> None:
        # Rule 4, and `bundle_for` was the one route that skipped it. Bare
        # `logic` read whatever Steam had installed, named the build by its
        # bundle hash, and then looked for `generated/sections/<hash>` -- which
        # nothing writes. Five commands of six got this right.
        from idleonwikibot.core.cli.resolve import bundle_for

        resolved = bundle_for(self.archive(tmp_path), None)
        assert resolved.label == "1.19"
        assert resolved.defaulted
        assert resolved.source is not None
        assert resolved.source.data == b"// 1.19's bundle"

    def test_an_uncaptured_label_warns_rather_than_refusing(
        self, tmp_path: Path
    ) -> None:
        # Rule 2: warn and fall back. The refusal is gone, so the *warning* is
        # now the only thing standing between a reader and a wrong assumption --
        # which is why the next test pins how loudly it is said.
        from idleonwikibot.core.cli.resolve import resolve

        found, resolution = resolve(self.archive(tmp_path), "9.99")
        assert found is None
        assert "9.99" in resolution.fell_back
        assert "1.19" in resolution.fell_back  # says what it does hold

    def test_the_fallback_warning_cannot_be_scrolled_past(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        # "A warning that scrolls past is not a warning." Replacing a refusal
        # with one more line in a command that prints two hundred would be
        # strictly worse than leaving the refusal alone, so this asserts the
        # shape of the block and that it goes to stderr -- where it survives a
        # run whose stdout is piped into a file.
        from idleonwikibot.core.cli.resolve import RULE, resolve

        _, resolution = resolve(self.archive(tmp_path), "9.99")
        resolution.report()
        err = capsys.readouterr().err
        assert "!" * RULE in err
        assert err.count("!" * RULE) == 2  # opened and closed
        assert "9.99" in err

    def test_a_bare_version_takes_the_newest_capture_in_build_order(
        self, tmp_path: Path
    ) -> None:
        # Build order, not capture order. 48 builds were recovered and
        # re-captured in one afternoon, so the register runs newest-CAPTURE
        # first and its last row is the OLDEST build. Registered here in that
        # same wrong-looking order on purpose: a tidy fixture would let a
        # `reversed(entries())` implementation pass, and that implementation is
        # exactly the defect this found in the app's rule browser.
        from idleonwikibot.core.cli.resolve import resolve
        from idleonwikibot.core.store.archive import Archive
        from idleonwikibot.core.store.entry import VersionEntry
        from idleonwikibot.core.store.versions import VersionLabel

        archive = Archive(tmp_path / "archive")

        shas = {"1.19": "2" * 64, "1.20": "1" * 64, "1.20b": "0" * 64}
        # The table is written oldest build first, which is what makes its file
        # order the build order.
        for label in ("1.19", "1.20", "1.20b"):
            archive.versions.record(VersionLabel(sha256=shas[label], label=label))
        # The register is written newest capture first, as the real one is.
        for day, label in enumerate(("1.20b", "1.20", "1.19"), start=1):
            archive.register(
                VersionEntry(
                    sha256=shas[label],
                    label=label,
                    captured=f"2026-01-0{day}",
                    directory=shas[label][:12],
                )
            )

        found, resolution = resolve(archive, None)
        assert resolution.defaulted
        assert found is not None
        assert found.label == "1.20b", "took the last row rather than the newest build"
