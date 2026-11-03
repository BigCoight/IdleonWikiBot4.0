"""The app's finders: a value wherever the export holds it, the catalogue of repositories, and the commands."""

from __future__ import annotations

from http import HTTPStatus
from pathlib import Path

from idleonwikibot.core.app import catalogue, commands, find, render
from idleonwikibot.core.app.render import html as _html
from idleonwikibot.core.app.render import json_bytes as _json
from idleonwikibot.core.app.views.common import picker_versions
from idleonwikibot.core.app.views.versions import version_choices
from idleonwikibot.core.app.work_routes import WorkRoutes
from idleonwikibot.core.store import generated_files
from idleonwikibot.core.store.archive import Archive


class FindRoutes(WorkRoutes):
    """``/find``, ``/catalogue``, ``/commands`` and the find reads."""

    def _indexed(self, archive: Archive, version: str | None) -> tuple[str, list[str]]:
        """The build a search means, and the builds that can be searched: each exported one."""
        exported = self.server.exported_root
        offered = [
            entry.label
            for entry in picker_versions(archive)
            if generated_files.place(exported / entry.label / "repo").is_dir()
        ]
        if version:
            archive.by_label(version)
            return version, offered
        if not offered:
            raise FileNotFoundError(
                "No build is exported yet. `python -m idleonwikibot export` writes one."
            )
        return offered[0], offered

    def _search_index(self, label: str) -> Path:
        """The folder holding ``label``'s index, built now for an older build (:func:`find.index_for`)."""
        return find.index_for(label, self.server.exported_root, self.server.sections_root)

    def _find_page(self, archive: Archive, version: str | None, query: str) -> None:
        """Find a value anywhere the game keeps one."""
        try:
            label, offered = self._indexed(archive, version)
            result: find.Result | None = (
                find.search(self._search_index(label), label, query) if query.strip() else None
            )
            problem = ""
        except FileNotFoundError as error:
            label, offered, result, problem = version or "", [], None, str(error)
        body = _html(
            "find.html",
            label=label,
            versions=offered,
            query=query,
            result=result,
            problem=problem,
            forms=find.FORMS,
            per_group=find.PER_GROUP,
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _api_find(self, archive: Archive, version: str | None, query: str) -> None:
        label, _ = self._indexed(archive, version)
        result = find.search(self._search_index(label), label, query)
        self._send(HTTPStatus.OK, "application/json", _json(find.as_json(result)))

    def _api_find_row(self, label: str, repo: str, key: str) -> None:
        """A row a search hit names, flattened, for the hit to open in place."""
        directory = self.server.exported_root / label
        if not (directory / "repo" / f"{repo}.json").resolve().is_relative_to(directory.resolve()):
            raise KeyError(repo)
        self._send(HTTPStatus.OK, "application/json", _json(find.row_of(directory, repo, key)))

    def _catalogue_page(self, query: str) -> None:
        body = _html(
            "catalogue.html",
            query=query,
            found=catalogue.search(query),
            total=len(catalogue.entries()),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _catalogue_entry(self, archive: Archive, name: str, version: str | None) -> None:
        entry = catalogue.entries()[name]  # KeyError is the 404
        exported = self.server.exported_root
        labels = catalogue.builds(exported)
        label = version if version in labels else (labels[-1] if labels else "")
        body = _html(
            "catalogue_entry.html",
            entry=entry,
            label=label,
            health=catalogue.health(exported, name),
            reads=catalogue.reading_rules(exported, label, entry) if label else {"rules": [], "handlers": []},
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _commands_page(self) -> None:
        body = _html(
            "commands.html",
            groups=commands.by_group(),
            withheld=commands.WITHHELD,
            current=self.server.jobs.current(),
            waiting=self.server.jobs.waiting(),
            runs=self.server.jobs.recent_runs(),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)

    def _command_page(self, archive: Archive, parts: list[str]) -> None:
        """One command's generated form.

        An unknown name is the `KeyError` `do_GET` already turns into a 404, and
        a withheld command reports the reason it is withheld rather than reading
        as a typo.
        """
        spec = commands.find(" ".join(parts))
        # `--version` names an archived build, so the form offers the labels
        # rather than a free text box. What
        # each capture can actually serve goes with them: a label whose capture
        # holds no rules is a real answer to "why did that not work", and
        # showing it here is cheaper than finding out from a failed run.
        body = _html(
            "command.html",
            spec=spec,
            versions=version_choices(archive),
            nav_section=render.section_for(f"/commands/{spec.slug}"),
        )
        self._send(HTTPStatus.OK, "text/html; charset=utf-8", body)
