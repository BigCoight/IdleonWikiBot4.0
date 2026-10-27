"""``logic`` -- rewrite the game's compiled formulas into something readable.

Without an argument it lists the logic functions; with one it lists that
function's named branches; with two it prints one rewritten rule. ``--markdown``
writes the lot to `exported/<version>/logic/`, which is also the artefact
``logic-diff`` compares -- old bundles cannot be re-fetched, so a version's rules
have to be written out while its bundle is still to hand.

**``--version`` names the build, and fetches it.** Naming only which sections
supply the annotator's names, while the bundle being parsed is whatever Steam has
on disk, is how ``logic --version 1.20 --markdown`` the morning after a patch
writes the *new* build's rules into ``exported/1.20/logic/`` under the old
build's name with nothing saying so. That artefact is what ``logic-diff``
compares and what the archive keeps, and an archived capture cannot be
regenerated.

**There is no refusal guarding it, and this is the one command where that is
safe.** A refusal is needed where the label and the bundle can disagree; here the
label *is* how the bundle is chosen -- ``--version 1.19`` reads
``archive/bundles/59ac69500c88.js.gz`` -- so the two cannot.

What survives is the reporting: which bundle was read is printed before anything
is written, every time. And a label the archive does not hold still falls back to
the installed build, so that path prints an unmissable block rather than a line
(:func:`core.cli.resolve.warn`) -- a fallback nobody notices is a report about a
build nobody asked for.

**``--with-proposals`` is opt-in and marks every name it shows.** Default
output -- printed or ``--markdown`` -- is unchanged; asking for it shows
**two** kinds of name nobody has confirmed: a save slot, marked
``save.Holes[11 ?Bell extra calculations]`` rather than ``=``, and a rule's
own input, marked ``save.Ninja[floor(?ninja)]`` rather than left as ``t``
-- a proposal that looked confirmed would be worse than the bare letter or
number it replaces. It can be combined with ``--markdown``, so
``_write_markdown`` prints a loud warning whenever it does, because that writes
into
``exported/<version>/logic/``, which ``archive capture`` reads verbatim: a
version captured before it is regenerated *without* the flag would bake
marked proposals into an archived capture that can never be regenerated.

**``--colour`` is opt-in, and the reason is the source.** The pages are read
rendered *and* as text -- grepped, opened in an editor, reviewed in a diff --
and a `<span style>` per token takes the 57 of them from 645,117 characters to
4,030,882 with a longest line of 6,921. So the export gets a fence unless
colour is asked for. Nothing else is affected: the app draws these rules in
their kinds whatever this flag says, because it has a stylesheet and pays no
such cost, and the changelog keeps its own spans because the marking is the
content there.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from idleonwikibot.core.cli import progress
from idleonwikibot.core.cli.common import add_archive_root, add_exported_root, fail
from idleonwikibot.core.cli.resolve import add_version, bundle_for
from idleonwikibot.core.extract.source import GameNotFound
from idleonwikibot.core.logic.handler_pages import PAGES, write_handler_export
from idleonwikibot.core.logic.markdown import write_all
from idleonwikibot.core.logic.report import Decipherer
from idleonwikibot.core.logic.residue import RESIDUE_FILE, counts
from idleonwikibot.core.store.archive import Archive
from idleonwikibot.core.store.archived_version import MissingArtefact
from idleonwikibot.paths import EXPORTED_ROOT
from idleonwikibot.repos._core.overrides import save_indexes

#: What ``--markdown`` reports as it goes. Without it, nothing is staged: the
#: command prints one function, or the list of them, in seconds.
MARKDOWN_STAGES = ("deciphering", "writing the rule pages", "writing the handler pages")


def add_parser(subcommands: argparse._SubParsersAction[argparse.ArgumentParser]) -> None:
    logic = subcommands.add_parser(
        "logic",
        help="Rewrite the game's compiled formulas into something readable.",
    )
    logic.add_argument(
        "--bundle",
        type=Path,
        help="An explicit N.js, overriding --version. Omit to read the bundle "
        "--version names.",
    )
    add_version(logic)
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
    logic.add_argument(
        "--colour",
        action="store_true",
        help="Draw each rule in its kinds -- keywords, the three data roots, "
        "calls, strings, a confirmed slot name against a proposed one. Needs a "
        "viewer that renders inline HTML; GitHub strips it. Off by default "
        "because it is written into the page as a `<span style>` per token, "
        "which takes the 57 logic pages from 645,117 characters to 4,030,882 "
        "and the longest line from 984 to 6,921 -- unreadable and ungreppable "
        "as text, which the source is also read as. The app colours these "
        "rules whatever this says.",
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
    # `--markdown` writes into EXPORTED_ROOT, so the root it writes under is
    # nameable; and resolving `--version` through the archive needs the archive.
    add_exported_root(logic)
    add_archive_root(logic)
    logic.set_defaults(handler=run)


def run(args: argparse.Namespace) -> int:
    archive = Archive(args.archive_root)
    if hasattr(args, "markdown"):
        progress.stages(*MARKDOWN_STAGES)
    try:
        resolved = bundle_for(archive, args.version, args.bundle)
        resolved.report()
        source = resolved.source
        assert source is not None
        args.version = resolved.label or source.short_hash
        if hasattr(args, "markdown"):
            progress.stage(MARKDOWN_STAGES[0])
        decipherer = Decipherer(
            args.version, source.data, with_proposals=args.with_proposals
        )
    except (GameNotFound, MissingArtefact, FileNotFoundError, OSError) as error:
        return fail(error)

    if hasattr(args, "markdown"):
        result = _write_markdown(args, decipherer)
    elif args.function is None:
        result = _list_functions(decipherer)
    else:
        result = _print_branches(args, decipherer)

    _report_refusals(decipherer, naming_each=hasattr(args, "markdown"))
    if args.with_proposals:
        _report_proposals(decipherer)
    return result


def _report_refusals(decipherer: Decipherer, naming_each: bool) -> None:
    """Say how many branches the bundle holds that the corpus does not.

    Counted on every run rather than behind a flag: these are branches of the
    game's own dispatch functions, and the only thing between them and the
    corpus is a guard the dispatch key does not settle.

    Args:
        decipherer: The run to report on.
        naming_each: Name every refusal with its guard. True for the run that
            writes the corpus, where the list is what a reader would act on;
            false for a single rule, where seventy-odd lines about other rules
            would bury the one that was asked for.
    """
    if not decipherer.refused_branches:
        return
    print(
        f"branches the guard keeps out: {len(decipherer.refused_branches)} "
        "(the bundle holds them; the dispatch key alone does not reach them)"
    )
    if naming_each:
        for refused in decipherer.refused_branches:
            print(f"  {refused}")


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


def _write_markdown(args: argparse.Namespace, decipherer: Decipherer) -> int:
    destination = args.markdown or (EXPORTED_ROOT / args.version / "logic")
    progress.stage(MARKDOWN_STAGES[1])
    written = write_all(args.version, destination, decipherer, args.colour)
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
    # sink the build, but the count is never left silent. Every
    # category is printed, including the ones at zero -- a closed category has to
    # be visibly closed rather than merely absent.
    print(f"  engine residue    : {len(flagged)} rules still carry it")
    for name, count in sorted(counts(flagged).items()):
        print(f"    {name:20} {count:5}")
    _report_spans(decipherer)
    progress.stage(MARKDOWN_STAGES[2])
    handlers = write_handler_export(args.version, destination, decipherer)
    # Two of the paths are the index and the records; the rest are pages.
    print(f"wrote {len(handlers) - 2} handler pages to {destination / PAGES}")
    return 0


def _report_spans(decipherer: Decipherer) -> None:
    """What the span pass wrote, and every way it declined to.

    **The refusals are the honest ceiling.** A reader has to be able to tell
    "nothing here could be resolved" from "the resolver stopped looking". Seven tenths of what looks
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
