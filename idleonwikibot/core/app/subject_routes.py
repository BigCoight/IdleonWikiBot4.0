"""The subject builder: a wiki subject drafted from repositories, previewed as the wiki draws it.

``/subjects/new`` is the page. A person picks repositories (each one's fields
with rows 0 to 4 beside them), shapes each table -- columns chosen, ordered,
renamed, each a kind with its options (``core/wiki/draft_schema.py``), the
table's options -- and saves the choices as a draft,
``generated/subject_drafts/<Subject>.json``.

**Nothing here writes to the wiki.** *Preview* saves the draft and runs
``wiki-preview <Subject> --draft ... --render ...`` as a job: the table drawn
by the live ``Module:GameTable`` through ``action=parse``, nothing saved. The
page then shows the render at phone and desktop width, and what the render
shows wrong or which pictures the wiki lacks. Publishing -- the sandbox page,
the data page -- is the publishing page's, with its change list and a go per
batch.

**Write the subject** writes what ``new-subject --draft`` writes, through the
same function (``new_subject.write``), into the checkout the app serves;
nothing is overwritten, and a file in the way is a refusal naming it. The
draft is then removed (the module is the subject from here on) and the
written test runs as a job.

**No request does long work.** The repositories' list and one repository's
rows take seconds the first time; both are prepared values
(:mod:`app.preparing`), answered "preparing" until made. A render is a job.
"""

from __future__ import annotations

import json
import sys
from http import HTTPStatus
from pathlib import Path
from typing import Any

from idleonwikibot import paths
from idleonwikibot.core.app import jobs, preparing, runner
from idleonwikibot.core.app.views.versions import version_choices
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.cli import new_subject
from idleonwikibot.core.wiki import draft_schema
from idleonwikibot.core.wiki.draft_guess import draft_table
from idleonwikibot.core.wiki.subject_draft import SubjectDraft, subject_class

#: How many rows a repository shows beside its fields.
SHOWN_ROWS = 5
#: The routes that take a POST here.
POSTS = ("/subjects/draft", "/subjects/preview", "/subjects/write")


def drafts(root: Path) -> Path:
    """Where the checkout ``root`` keeps drafts: generated, so never committed."""
    return paths.generated_of(root) / "subject_drafts"


def _draft_path(root: Path, name: str) -> Path:
    if not name.isidentifier():
        raise ValueError(f"{name!r} is not a subject's class name")
    return drafts(root) / f"{name}.json"


def repositories() -> list[dict[str, Any]]:
    """Every repository a table can draw, with its model's fields: the picker's list."""
    from idleonwikibot.repos._core import registry

    out = []
    for repo in sorted(registry.all_repositories(), key=lambda one: one.__name__):
        model = repo.model_class()
        out.append({"name": repo.__name__, "model": model.__name__, "module": repo.__module__,
                    "fields": [name for name in model.model_fields if not name.startswith("_")]})
    return out


def _shown(value: Any) -> str:
    text = str(getattr(value, "raw", value))
    return text if len(text) <= 80 else text[:79] + "…"


def repository(sections_root: Path, label: str, name: str) -> dict[str, Any]:
    """One repository on one build: the first guess at its table, and rows 0 to 4 of each field."""
    from idleonwikibot.core.wiki.source import Source
    from idleonwikibot.repos._core import registry
    from idleonwikibot.repos._core.version import Version

    repo = registry.by_name(name)
    source = Source.for_version(Version(label, sections_root))
    rows = [one for _key, one in source.repo(repo).items()]
    table = draft_table("Draft", repo, source)

    def read(row: Any, path: str) -> Any:
        for step in path.split("."):
            row = None if row is None else getattr(row, step, None)
        return row

    paths = [one.field for one in table.columns if one.field]
    return {"table": table.as_json(), "count": len(rows), "build": label,
            "samples": {path: [_shown(read(row, path)) for row in rows[:SHOWN_ROWS]] for path in paths}}


def checked(body: str) -> SubjectDraft:
    """The draft a POST carries, built once so a draft that cannot make a subject is refused.

    Raises:
        ValueError: Naming what is wrong, for an empty body or a draft that cannot be made.
    """
    if not body.strip():
        raise ValueError("The request holds no draft: send the builder's JSON.")
    try:
        sent = json.loads(body)
    except json.JSONDecodeError as error:
        raise ValueError(f"The draft is not JSON: {error}") from error
    if not isinstance(sent, dict):
        raise ValueError("The draft is not a JSON object.")
    draft = SubjectDraft.of(sent)
    subject_class(draft)
    return draft


class SubjectRoutes(WorkRoutes):
    """The subject builder's routes, mixed into the app's request handler."""

    def _subjects_get(self, parts: list[str], query: dict[str, str]) -> None:
        """``/subjects/new``, ``/subjects/rendered/<Subject>`` and ``/api/subjects/...``.

        Raises:
            KeyError: For an address the builder does not answer (a 404).
        """
        root = self.server.repo_root
        if parts == ["subjects", "new"]:
            saved = sorted(one.stem for one in drafts(root).glob("*.json")) if drafts(root).is_dir() else []
            self._page("subject_builder.html", versions=version_choices(self.server.archive),
                       saved=saved, posts=POSTS)
        elif parts[:2] == ["subjects", "rendered"] and len(parts) == 3:
            self._rendered(root, parts[2])
        elif parts == ["api", "subjects", "repos"]:
            listed = preparing.ready("subject-repos", "all", "Listing the repositories", repositories)
            self._send_json(listed)
        elif parts == ["api", "subjects", "repo"]:
            label, name = query.get("version", ""), query.get("name", "")
            if not (label and name):
                raise KeyError("ask for a repository with ?version=<build>&name=<Repo>")
            one = preparing.ready("subject-repo", (str(self.server.sections_root), label, name),
                                   f"Reading {name} on {label}",
                                   lambda: repository(self.server.sections_root, label, name))
            self._send_json(one)
        elif parts == ["api", "subjects", "schema"]:
            self._send_json(draft_schema.schema())
        elif parts[:3] == ["api", "subjects", "draft"] and len(parts) == 4:
            self._send_json(json.loads(_draft_path(root, parts[3]).read_text(encoding="utf-8")))
        elif parts[:3] == ["api", "subjects", "report"] and len(parts) == 4:
            report = drafts(root) / "render" / f"{parts[3]}.json"
            self._send_json(json.loads(report.read_text(encoding="utf-8")))
        else:
            raise KeyError(f"/{'/'.join(parts)}")

    def _rendered(self, root: Path, name: str) -> None:
        """The last render of a draft as a page of its own, with the wiki's site styles, for a frame."""
        folder = drafts(root) / "render"
        if not name.isidentifier():
            raise ValueError(f"{name!r} is not a subject's class name")
        body = (folder / f"{name}.html").read_text(encoding="utf-8")
        css = (folder / f"{name}.css").read_text(encoding="utf-8")
        page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
                '<meta name="viewport" content="width=device-width, initial-scale=1">'
                f"<title>{name}</title><style>{css}</style>"
                "<style>body{margin:0;padding:12px;background:var(--base-0,#fff);color:var(--contrast-0,#202122);"
                "font-family:sans-serif}</style></head>"
                '<body class="mediawiki skin-timeless"><div id="mw-content-text" class="mw-body-content">'
                f"{body}</div></body></html>")
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", page.encode("utf-8"))

    def _subjects_post(self, path: str, body: str) -> None:
        """Save a draft; save it and render it as a job; or write the subject and test it as a job."""
        root = self.server.repo_root
        try:
            draft = checked(body)
            saved = _draft_path(root, draft.name)
            draft.write(saved)
            if path == "/subjects/draft":
                self._send_json({"ok": True, "saved": saved.relative_to(root).as_posix()})
                return
            if path == "/subjects/preview":
                argv = [sys.executable, "-m", "idleonwikibot", "wiki-preview", draft.name,
                        "--draft", str(saved), "--render", str(drafts(root) / "render"),
                        "--sections-root", str(self.server.sections_root),
                        "--archive-root", str(self.server.archive.root),
                        *(["--version", draft.build] if draft.build else [])]
                job = self.server.jobs.submit("wiki-preview", argv, runner.display(argv))
                self._send_json({"ok": True, "job": job.summary()})
                return
            written = new_subject.write(draft, root)
            saved.unlink()
            test = new_subject.test_path(draft.name, root)
            argv = [sys.executable, "-m", "pytest", "-q", test.relative_to(root).as_posix()]
            job = self.server.jobs.submit("subject test", argv, runner.display(argv))
            self._send_json({"ok": True, "written": [one.relative_to(root).as_posix() for one in written],
                             "job": job.summary()})
        except new_subject.AlreadyThere as error:
            self._refuse(HTTPStatus.CONFLICT, error)
        except jobs.Refused as error:
            self._refuse(HTTPStatus.CONFLICT, error)
        except (ValueError, KeyError) as error:
            self._refuse(HTTPStatus.BAD_REQUEST, error)


__all__ = ["POSTS", "SubjectRoutes", "checked", "drafts", "repositories", "repository"]
