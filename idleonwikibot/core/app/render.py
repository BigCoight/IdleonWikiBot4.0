"""Rendering pages: the templates, the navigation every page carries, and missing pages.

**Navigation is grouped by task**: Update, Data, Facts, Wiki, Tools. The Wiki
group lists the ``wiki-*`` commands themselves, read off the parser, so a wiki
command added to ``cli/`` appears in it with no other change.

**A page whose artefact is not made yet is a page, not an error.** It says what
is missing and offers the command that makes it, as a button to that command's
form; the person never meets a stack trace or an empty response.
"""

from __future__ import annotations

import json
from dataclasses import asdict
from functools import cache
from typing import Any

from jinja2 import Environment, FileSystemLoader, select_autoescape

from idleonwikibot import paths

_env = Environment(
    loader=FileSystemLoader(paths.TEMPLATES_ROOT),
    autoescape=select_autoescape(["html"]),
)

#: Which navigation entry each template belongs to, so the header can mark the
#: current one. Declared rather than derived from the URL: `/commands/update` and
#: `/changelog/data/ItemRepo` are both sub-pages, and a nav that lit up only on
#: the exact path would go dark exactly when you had navigated somewhere.
NAV_SECTION = {
    "changelog.html": "/changelog",
    "changelog_page.html": "/changelog",
    "rederiving.html": "/changelog",
    "rules.html": "/rules",
    "data.html": "/data",
    "find.html": "/find",
    "catalogue.html": "/catalogue",
    "catalogue_entry.html": "/catalogue",
    "review.html": "/review",
    "commands.html": "/commands",
    "command.html": "/commands",
    "not_yet_read_tables.html": "/not-yet-read/tables",
    "not_yet_read_code.html": "/not-yet-read/tables",
    "report.html": "/report",
    "update_checklist.html": "/report",
    "label.html": "/label",
    "label_list.html": "/label",
    "facts.html": "/facts",
    "capture.html": "/capture",
    "fact_code.html": "/facts",
    "jobs.html": "/jobs",
    "job.html": "/jobs",
    "commit.html": "/commit",
    "subject_builder.html": "/subjects/new",
}

#: The groups and their pages, in the order the header shows them. Wiki is
#: filled from the parser by :func:`nav`.
NAV_GROUPS: tuple[tuple[str, tuple[tuple[str, str], ...]], ...] = (
    ("Update", (
        ("/commands/update", "Run update"),
        ("/report", "Update day"),
        ("/changelog", "Changelog"),
        ("/review", "Review"),
        ("/not-yet-read/tables", "Not yet read"),
    )),
    ("Data", (
        ("/data", "Data"),
        ("/find", "Find"),
        ("/catalogue", "Catalogue"),
        ("/label", "Label"),
        ("/rules", "Rules"),
        ("/handlers", "Handlers"),
    )),
    ("Facts", (
        ("/facts", "Facts"),
        ("/capture", "Capture"),
    )),
    ("Wiki", ()),
    ("Tools", (
        ("/commands", "Commands"),
        ("/jobs", "Jobs"),
        ("/commit", "Commit"),
    )),
)

#: The command that makes what a route reads, by the route's first segment.
#: Shown on a page whose artefact is missing.
REMEDY: dict[str, tuple[str, str]] = {
    "": ("update", "A full update writes everything the pages read."),
    "changelog": ("update", "Captures the installed build; a changelog compares two captures."),
    "rules": ("logic", "Deciphers a build's logic; pass --markdown to write the rule pages."),
    "handlers": ("logic", "Writes the handler pages beside the rule pages, with --markdown."),
    "report": ("update-report", "Writes a captured build's update report again."),
    "not-yet-read": ("not-yet-read", "Lists what a build holds that nothing reads."),
    "data": ("export", "Exports a build's repositories."),
    "find": ("export", "Export writes the search index."),
    "catalogue": ("export", "Export writes what the catalogue reads."),
    "label": ("extract", "Extracts a build's sections, which labelling reads."),
    "capture": ("extract", "Extracts a build, whose code a capture reads."),
    "facts": ("facts-history", "Runs every fact on every archived build."),
    "review": ("naming", "Proposes names for review."),
}


@cache
def nav() -> tuple[tuple[str, tuple[tuple[str, str], ...]], ...]:
    """The navigation groups with the Wiki group filled from the parser."""
    from idleonwikibot.core.app import commands

    # The builder leads the group: it starts the work the commands then publish.
    wiki = (("/subjects/new", "New subject"),) + tuple(
        (f"/commands/{spec.slug}", spec.name)
        for group, specs in commands.by_group()
        if group is commands.Group.WIKI
        for spec in specs
    )
    return tuple(
        (name, wiki if name == "Wiki" else links) for name, links in NAV_GROUPS
    )


def section_for(href: str) -> str:
    """The navigation entry a command page belongs to: its own if listed."""
    listed = {link for _name, links in nav() for link, _title in links}
    return href if href in listed else "/commands"


def html(name: str, **context: Any) -> bytes:
    context.setdefault("nav_section", NAV_SECTION.get(name))
    context.setdefault("nav_groups", nav())
    return _env.get_template(name).render(**context).encode("utf-8")


def json_bytes(payload: Any) -> bytes:
    """A dataclass, a list of them, or plain JSON data, as UTF-8 bytes.

    The archive's own JSON (``data.json``) is passed straight through; the
    dataclasses `app.views` builds are not JSON-serialisable on their own, so
    those get `dataclasses.asdict` first.
    """
    if hasattr(payload, "__dataclass_fields__"):
        payload = asdict(payload)
    elif isinstance(payload, list):
        payload = [asdict(item) if hasattr(item, "__dataclass_fields__") else item for item in payload]
    return json.dumps(payload).encode("utf-8")


def text(error: object) -> bytes:
    return str(error).encode("utf-8")


def missing(path: str, reason: str, *, found: bool) -> bytes:
    """The page for something missing: what it is, and the command that makes it.

    Args:
        path: The address asked for.
        reason: What is missing, in the words of the error that said so.
        found: True when the route exists and what it reads is not made yet;
            False when nothing answers at this address.
    """
    first = path.strip("/").split("/")[0]
    command, why = REMEDY.get(first, REMEDY[""])
    return html(
        "missing.html",
        path=path,
        reason=reason.strip("'\""),
        found=found,
        command=command,
        why=why,
        nav_section=None,
    )


def failed(path: str, error: BaseException) -> bytes:
    """The page for a route that raised: the error, never the traceback."""
    return html(
        "failed.html",
        path=path,
        kind=type(error).__name__,
        reason=str(error),
        nav_section=None,
    )


__all__ = [
    "NAV_GROUPS",
    "NAV_SECTION",
    "REMEDY",
    "failed",
    "html",
    "json_bytes",
    "missing",
    "nav",
    "section_for",
    "text",
]
