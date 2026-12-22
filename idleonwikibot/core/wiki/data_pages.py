"""The pages this project owns outright, as against the pages it renders.

Every other page here is one the wiki already has and people write on. The
data pages are different: **nothing but this bot writes them**, they are
created by it, and a person editing one is editing something the next run
replaces. They carry that warning on their face, because a warning anywhere
else is a warning nobody reads.

**The data page is not the JSON export.** The export is keyed by internal name
and carries every field a model has; this is ordered the way the game orders
companions, holds only what a page needs, and has the game's underscores taken
out of the text. It is a rendering, and it lives beside the wikitext for the
same reason.

**A page title is not a filename here**, which is the one way this differs from
`export.py`. ``Module:Companion/data.json`` holds a colon and a slash and cannot
be a file on Windows, so the titles travel in a manifest beside the files rather
than as their names.

**The title follows the wiki's own convention**, not one invented here:
`Module:Bribes/data.json` is a Lua module with its data on a ``/data.json``
subpage, and every page below is named the same way. `Module:Gemshop/data.json`
already existed under that convention and is written here rather than
duplicated under a new title.

**The data page is JSON and the wiki knows it.** A ``Module:*.json`` page has
the ``json`` content model, which the wiki validates on save -- so a data page
that is not valid JSON is refused there rather than published broken here.
"""

from __future__ import annotations

from collections.abc import Callable, Collection, Sequence
from dataclasses import dataclass, field
from functools import partial

from idleonwikibot import subjects as subjects_package
from idleonwikibot.core.export.kept_work import KeptWork
from idleonwikibot.core.wiki import reads_map, shared_names
from idleonwikibot.core.wiki.data_page import JSON_MODEL, DataPage
from idleonwikibot.core.wiki.page_build import PageResult
from idleonwikibot.core.wiki.page_run import (
    PageJob,
    add_repositories,
    reads_in_order,
    results,
)
from idleonwikibot.core.wiki.source import Source
from idleonwikibot.core.wiki.subject import Subject, discover
from idleonwikibot.subjects.npcs import npc, npc_dialogue, quest
from idleonwikibot.subjects.world_1.anvil import item_recipe

#: What a page this project may send has to be called. The wiki's own
#: convention for a Lua module's data, and the check below leans on it.
DATA_SUFFIX = "/data.json"


class NotOurs(ValueError):
    """A page the bot may not send."""


def only_data(pages: Sequence[DataPage]) -> list[DataPage]:
    """The pages, having checked every one is data rather than presentation.

    **The bot sends JSON and nothing else.** A module, a store template, a
    display template and a notes page are all written once by a person and then
    belong to whoever maintains the wiki; a run that overwrote one would undo
    an editor's work with no record that it had. The data pages are the only
    ones this project can regenerate, so they are the only ones it may send.

    Raises:
        NotOurs: If any page is not a ``Module:*/data.json`` under the JSON
            content model. **Refused rather than skipped**: a page reaching
            this list is a change somebody made deliberately, and silently
            dropping it would hide the decision rather than settle it.
    """
    for page in pages:
        if not page.title.endswith(DATA_SUFFIX) or page.content_model != JSON_MODEL:
            raise NotOurs(
                f"{page.title!r} is not a {DATA_SUFFIX} page under the "
                f"{JSON_MODEL!r} model; the bot sends data, not presentation"
            )
    return list(pages)


#: The builders of the subjects not yet declared as a `Subject`, one per
#: subject module, in the order the manifest lists them. A declared subject is
#: discovered (`declared`) and listed after them.
BUILDERS: tuple[Callable[[Source, str], DataPage], ...] = (
    quest.quest_data,
    npc.npc_data,
    npc_dialogue.dialogue_data,
    item_recipe.item_recipe_data,
)


#: Builders run only when a run asks for their page by name (``--only``); a
#: declared subject says so itself (``on_request``).
ON_REQUEST: dict[Callable[[Source, str], DataPage], str] = {}


def declared() -> list[type[Subject]]:
    """Every subject declared as a `Subject` class, found under the subjects package."""
    return discover(subjects_package)


def _wanted(title: str | None, only: str | None, titles: Collection[str] | None) -> bool:
    """Whether a page is built: named by ``titles`` when given, and by ``only`` as a part of its title."""
    if title is None:
        return True
    if titles is not None and title not in titles:
        return False
    return not only or only.lower() in title.lower()


def pages(source: Source, version: str, only: str | None = None) -> list[DataPage]:
    """Every page this project owns, for one build.

    Only the data page is generated. The module, the store template and the
    page that runs it are written once by a person and do not change with a
    build, so they are not rewritten every run -- a page nothing has to say
    anything new about should not appear in a diff.

    Args:
        only: The text ``--only`` names, or None. **Only the pages whose title holds it
            are built**; a builder in `ON_REQUEST`, or a subject built on request,
            runs only when this text is in its page's title.
    """
    wanted = (only or "").lower()
    built = [
        build(source, version)
        for build in BUILDERS
        if (build not in ON_REQUEST or (wanted and wanted in ON_REQUEST[build].lower()))
        and _wanted(reads_map.builder_title(build), only, None)
    ]
    return built + [subject(source, version).page() for subject in declared()
                    if (not subject.on_request or (wanted and wanted in subject.title().lower()))
                    and _wanted(subject.title(), only, None)]


@dataclass
class Built:
    """The pages one run built, those it refused, those it left alone, and what each read."""

    pages: list[DataPage] = field(default_factory=list)
    #: A page's title to why it could not be built; one refused never stops another.
    refused: dict[str, str] = field(default_factory=dict)
    #: A page's title to the code fact it read that the build lacks (the page is built, but not to be sent).
    broken: dict[str, list[str]] = field(default_factory=dict)
    #: A page's title to where it names a renamed item by the game's name (`shared_names.misnamed`).
    misnamed: dict[str, list[str]] = field(default_factory=dict)
    reads: reads_map.ReadsMap = field(default_factory=reads_map.ReadsMap)


def titles_of(only: str | None = None) -> list[str]:
    """The title of every page the project can build, narrowed by ``only``; a builder with no literal title is left out."""
    found = [reads_map.builder_title(one) for one in BUILDERS if one not in ON_REQUEST]
    found += [one.title() for one in declared() if not one.on_request]
    return sorted(t for t in found if t and _wanted(t, only, None))


def _subject_page(subject: type[Subject], source: Source, version: str) -> DataPage:
    return subject(source, version).page()


def subject_job(subject: type[Subject]) -> PageJob:
    """A declared subject's page as a job."""
    return PageJob(subject.title(), subject.__module__, partial(_subject_page, subject))


def _jobs(only: str | None, titles: Collection[str] | None) -> list[PageJob]:
    """The pages a run builds, in the order it lists them."""
    wanted = (only or "").lower()
    found = [PageJob(reads_map.builder_title(build), build.__module__, build) for build in BUILDERS
             if build not in ON_REQUEST or (wanted and wanted in ON_REQUEST[build].lower())]
    found += [subject_job(subject) for subject in declared()
              if not subject.on_request or (wanted and wanted in subject.title().lower())]
    return [one for one in found if _wanted(one.title, only, titles)]


def build_each(
    source: Source,
    version: str,
    only: str | None = None,
    titles: Collection[str] | None = None,
    kept: KeptWork[PageResult] | None = None,
    workers: int | None = 1,
) -> Built:
    """Build the pages, each inside a recorder.

    **A page that cannot be built is refused and the others still build**: a subject
    reading something this build lacks stops its own page only. A page whose reads
    include a code fact the build lacks is built and listed in ``broken``.

    Args:
        only: As for :func:`pages`.
        titles: Build just these pages (a page not named is neither built nor refused).
        kept: Where a page is kept while what it read is unchanged; None builds every page.
        workers: Processes building pages; ``1`` builds them here, ``None`` as many as cores and memory allow.
    """
    done = Built()
    items = shared_names.renamed(source)
    worked_out = set(source.joins)
    jobs = _jobs(only, titles)
    found = results(source, version, jobs, kept, workers)
    for job, result, reads in zip(jobs, found, reads_in_order(found, worked_out), strict=True):
        page = result.data_page
        if page is None:
            done.refused[job.title or job.owner] = result.refused
            continue
        done.pages.append(page)
        if wrong := shared_names.misnamed(page.text, items):
            done.misnamed[page.title] = wrong
        done.reads.pages[page.title] = reads
        reads_map.record_code(done.reads, page.title, job.owner)
    add_repositories(done.reads, source, found)
    for module in set(done.reads.repository_modules.values()):
        done.reads.hashes[module] = reads_map.module_hash(module)
    done.reads.framework = reads_map.framework_hash()
    done.reads.overrides = reads_map.overrides_hash()
    for title in done.reads.pages:
        if gone := reads_map.broken_facts(done.reads.closure(title)):
            done.broken[title] = gone
    return done
