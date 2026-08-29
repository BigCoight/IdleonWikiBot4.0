"""``logic`` -- rewrite the game's compiled formulas into something readable.

Without an argument it lists the logic functions; with one it lists that
function's named branches; with two it prints one rewritten rule. ``--markdown``
writes the lot to `exported/<version>/logic/`, which is also the artefact
``logic-diff`` compares -- old bundles cannot be re-fetched, so a version's rules
have to be written out while its bundle is still to hand.

**``--version`` names the build, and this command checks that it does.** It used
to name only which sections supplied the annotator's names, while the bundle
being parsed was whatever Steam had on disk -- so the morning after a patch,
``logic --version 1.20 --markdown`` wrote the *new* build's rules into
``exported/1.20/logic/`` under the old build's name, and nothing said so. That
artefact is what ``logic-diff`` compares and what the archive keeps, and an
archived capture cannot be regenerated: this is decision 90's shape exactly, and
the pipeline was the only caller safe from it because ``store/update.py`` and
``store/rederive.py`` pass their bundle explicitly.

So a mismatch is refused rather than reconciled, ``--bundle`` is how an older
version is deciphered, and which bundle was read is printed either way.

**``--with-proposals`` is opt-in and marks every name it shows.** Default
output -- printed or ``--markdown`` -- is unchanged; asking for it shows
**two** kinds of name nobody has confirmed: a save slot, marked
``save.Holes[11 ?Bell extra calculations]`` rather than ``=``, and a rule's
own input, marked ``save.Ninja[floor(?ninja)]`` rather than left as ``t``
(decision 22: a proposal that looked confirmed would be worse than the bare
letter or number it replaces). It can be combined with ``--markdown``, on the
maintainer's explicit call, 2026-08-27 -- so ``_write_markdown`` prints a
loud warning whenever it does, because that writes into
``exported/<version>/logic/``, which ``archive capture`` reads verbatim: a
version captured before it is regenerated *without* the flag would bake
marked proposals into an archived capture that can never be regenerated.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from idleonwikibot.core.cli.common import fail
from idleonwikibot.core.extract.source import BundleSource, GameNotFound, load_bundle
from idleonwikibot.core.logic.markdown import write_all
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.logic.residue import RESIDUE_FILE, counts
from idleonwikibot.core.store.versions import VersionTable
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos.overrides import save_indexes


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    logic = subcommands.add_parser(
        "logic",
        help="Rewrite the game's compiled formulas into something readable.",
    )
    logic.add_argument(
        "--bundle",
        type=Path,
        help="An N.js to decipher. Omit to read it from the Steam install.",
    )
    logic.add_argument(
        "--version", required=True, help="Version to resolve ids against."
    )
    logic.add_argument("function", nargs="?", help="Logic function, e.g. ArbitraryCode.")
    logic.add_argument("branch", nargs="?", help="One named branch of it.")
    logic.add_argument(
        "--all", action="store_true", help="Rewrite every branch of the function."
    )
    logic.add_argument(
        "--with-proposals",
        action="store_true",
        help="Also show save-slot names and rule-input names nobody has "
        "confirmed, each marked with a `?` (e.g. "
        "`save.OptionsListAccount[369 ?Emperor kills]`, `save.Ninja[floor(?ninja)]`) "
        "so neither can be mistaken for a confirmed name. Off by default: "
        "default output is unchanged. Combining this with --markdown writes "
        "marked proposals into the exported pages and _rules.json -- regenerate "
        "without this flag before `archive capture`, or a proposal is baked into "
        "a capture that can never be regenerated.",
    )
    # `--markdown` on its own means "the default directory", and `--markdown DIR`
    # means DIR, so the flag's presence cannot be read off its value: both give
    # None. SUPPRESS leaves the attribute off the namespace entirely when the flag
    # was not passed, which is the only distinction argparse itself can carry.
    # Sniffing `sys.argv` instead -- as this did -- silently never fired for a
    # programmatic `main([...])` call, because that argv belongs to the process.
    logic.add_argument(
        "--markdown",
        nargs="?",
        const=None,
        type=Path,
        metavar="DIR",
        default=argparse.SUPPRESS,
        help="Write every rule to markdown instead of printing. Defaults to "
        "exported/<version>/logic/.",
    )
    logic.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    try:
        # An explicit bundle is how an older version gets deciphered: its rules
        # have to be written out while its bundle is still to hand, because
        # `logic-diff` compares the saved rules rather than re-reading a bundle
        # that may no longer exist.
        if args.bundle:
            source = args.bundle.read_bytes()
            print(f"reading {args.bundle}")
        else:
            installed = load_bundle()
            label = VersionTable().label_of(installed.sha256)
            mismatch = _mismatch(args.version, installed, label)
            if mismatch is not None:
                return fail(mismatch)
            print(f"reading the installed game: {installed.origin}")
            source = installed.data
        decipherer = Decipherer(args.version, source, with_proposals=args.with_proposals)
    except (GameNotFound, FileNotFoundError, OSError) as error:
        return fail(error)

    if hasattr(args, "markdown"):
        result = _write_markdown(args, decipherer)
    elif args.function is None:
        result = _list_functions(decipherer)
    else:
        result = _print_branches(args, decipherer)

    if args.with_proposals:
        _report_proposals(decipherer)
    return result


def _report_proposals(decipherer: Decipherer) -> None:
    """Say how much of what was just shown is somebody's word and how much a guess.

    Both kinds are reported, because both are opt-in and both are marked the
    same way: a reader who sees ten `?` marks on a page needs to know whether
    they were slots, inputs or a mix before deciding how much of it to trust.
    """
    print(
        f"save-slot names shown: {decipherer.annotator.confirmed_save_names} "
        f"confirmed, {decipherer.annotator.proposed_save_names} proposed "
        "(marked with `?`, not yet confirmed)"
    )
    _report_atlas()
    print(
        f"input names shown: {decipherer.confirmed_input_names} confirmed, "
        f"{decipherer.proposed_input_names} proposed "
        "(marked with `?`, not yet confirmed)"
    )
    for shadowed in decipherer.shadowed_inputs:
        # Not a soft failure: the entry names something the rule uses for two
        # different values, so it is refused and said out loud rather than
        # applied to whichever of the two came first.
        print(
            f"  refused {shadowed}: the rule assigns to that letter, so it is "
            "the input for part of the rule and a temporary for the rest"
        )


def _report_atlas() -> None:
    """How much of the atlas is behind those names, and how well evidenced.

    A count of marks says how much was shown; it does not say how much there is
    to show. The atlas covers five containers because that is how far the
    transcription reached, and the write inference -- which reaches 66 -- has no
    *name* for any slot the transcription missed: it derives the container a
    value came from, which is the system a slot belongs to and not the slot's
    own meaning. Printing the reach here is what stops "197 names" reading as
    "197 of what there is".
    """
    try:
        atlas = save_indexes()
    except FileNotFoundError:
        return
    containers = {container for container, _ in atlas}
    reached = sum(1 for entry in atlas.values() if entry.corroborated_by)
    unmatched = sum(1 for entry in atlas.values() if entry.unmatched)
    print(
        f"  the atlas holds {len(atlas)} names across {len(containers)} "
        f"containers; the game's own writes reach {reached} of them "
        f"independently, {unmatched} of those sharing no word with the name"
    )


def _mismatch(version: str, installed: BundleSource, label: str | None) -> str | None:
    """Why ``--version`` cannot be trusted against the installed bundle, or None.

    The label is an annotation on a hash (decision 27), so the question is
    whether *this* hash is the one carrying the name asked for. An unlabelled
    install is refused too: it might be the named build and it might be the one
    Steam updated an hour ago, and there is nothing to tell them apart.

    The label is passed in rather than looked up so that this stays a decision
    about two strings, testable without a bundle or a version table.
    """
    if label == version:
        return None
    named = f"is {label!r}" if label else "has no label yet"
    return (
        f"--version {version} does not name the installed build, which "
        f"{named} ({installed.short_hash}).\n"
        f"Deciphering it anyway would write one build's rules under another "
        f"build's name, and an archived capture cannot be regenerated.\n"
        f"Either decipher the installed build:\n"
        f"    python -m idleonwikibot logic --version {label or '<label>'}\n"
        f"or point at the bundle you mean:\n"
        f"    python -m idleonwikibot logic --version {version} --bundle <N.js>"
    )


def _write_markdown(args: argparse.Namespace, decipherer: Decipherer) -> int:
    destination = args.markdown or (EXPORTED_ROOT / args.version / "logic")
    written = write_all(args.version, destination, decipherer)
    if decipherer.annotator.with_proposals:
        # `_rules.json` is what `archive capture` reads verbatim, and a capture
        # cannot be regenerated once taken -- so a marked proposal that ends up
        # in one is there for good unless this is re-run without the flag first.
        print(
            "WARNING: proposed names (marked `?`) -- save slots and rule inputs "
            f"alike -- were written into {destination}. Regenerate without "
            "--with-proposals before `archive capture`, or a proposal is baked "
            "into a capture that can never be regenerated."
        )
    print(f"wrote {len(written)} pages to {destination}")
    print(f"  index: {written[0]}")
    flagged = json.loads((destination / RESIDUE_FILE).read_text(encoding="utf-8"))
    # Reported like the extraction run reports its problems: a bad row does not
    # sink the build, but the count is never left silent (decision 41). Every
    # category is printed, including the ones at zero -- a closed category has to
    # be visibly closed rather than merely absent.
    print(f"  engine residue    : {len(flagged)} rules still carry it")
    for name, count in sorted(counts(flagged).items()):
        print(f"    {name:20} {count:5}")
    _report_spans(decipherer)
    return 0


def _report_spans(decipherer: Decipherer) -> None:
    """What the span pass wrote, and every way it declined to.

    Decision 41's shape applied to a different pass: the refusals are the
    honest ceiling, and a reader has to be able to tell "nothing here could be
    resolved" from "the resolver stopped looking". Seven tenths of what looks
    like a loop variable is the rule's own input, so most of what is printed
    here is a pointer at `--with-proposals` rather than at a gap.
    """
    spans = decipherer.spans
    print(f"  indexed save reads: {spans.written} written as a span of slots")
    for label, count in (
        ("not a loop variable", spans.not_a_loop_variable),
        ("the whole container", spans.whole_container),
        ("arithmetic, not a span", spans.not_a_span),
        ("loop variable reassigned", spans.reassigned),
    ):
        print(f"    left as it was, {label:26} {count:5}")


def _list_functions(decipherer: Decipherer) -> int:
    rows = decipherer.names()
    for name, count in rows:
        print(f"  {name:34} {count:4} branches")
    print()
    print(
        f"{len(rows)} logic functions, "
        f"{sum(count for _, count in rows)} named branches"
    )
    return 0


def _print_branches(args: argparse.Namespace, decipherer: Decipherer) -> int:
    try:
        if args.branch is None:
            if args.all:
                for item in decipherer.decipher_all(args.function):
                    print(item.render())
                    print()
                return 0
            for branch in decipherer.keys(args.function):
                print(f"  {branch.key:38} {branch.size:7} chars")
            return 0
        print(decipherer.decipher(args.function, args.branch).render())
    except KeyError as error:
        return fail(error)
    return 0
