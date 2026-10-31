"""Uploading files, with the refusals every upload is held to.

Part of :class:`~idleonwikibot.core.wiki.client.Wiki`, kept in its own module.
An upload is refused, in the client, when the wiki already holds the same bytes
under any name (asked by SHA-1), when the file exists and no new version was
asked for, and when a new version is asked for a file that does not exist.
Which files may be published at all -- embargoes -- is decided before the
client is reached, by :mod:`idleonwikibot.core.wiki.files`.
"""

from __future__ import annotations

import hashlib
from collections import defaultdict
from collections.abc import Sequence
from typing import Any

from idleonwikibot.core.wiki.errors import Refused, WikiError
from idleonwikibot.core.wiki.wiki_calls import WikiCalls
from idleonwikibot.models._core.types import spaced


class FileCalls(WikiCalls):
    """The file calls of the wiki client."""

    #: Supplied by :class:`~idleonwikibot.core.wiki.client.Wiki`.
    _token: str | None

    def file(self, name: str) -> dict[str, Any] | None:
        """The latest version of ``File:<name>``, or None where there is none.

        Returns:
            ``imageinfo``'s record: ``user``, ``timestamp``, ``sha1``, ``size``
            and ``url``.
        """
        body = self._call(
            {
                "action": "query",
                "titles": f"File:{bare_file(name)}",
                "prop": "imageinfo",
                "iiprop": "user|timestamp|sha1|size|url",
            }
        )
        page = next(iter(body["query"]["pages"].values()))
        if not page.get("imageinfo"):
            return None
        info: dict[str, Any] = page["imageinfo"][0]
        return info

    def held_files(self) -> tuple[dict[str, tuple[str, ...]], frozenset[str]]:
        """Every file the wiki holds, by SHA-1, and its file redirects (read-only)."""
        by_sha1: dict[str, list[str]] = defaultdict(list)
        for one in self._listed({"list": "allimages", "ailimit": "500", "aiprop": "sha1"}):
            by_sha1[str(one.get("sha1"))].append(spaced(str(one.get("name"))))
        redirects = frozenset(str(one.get("title")).partition(":")[2] for one in self._listed(
            {"list": "allpages", "apnamespace": "6", "apfilterredir": "redirects", "aplimit": "500"}))
        return {sha: tuple(sorted(held)) for sha, held in by_sha1.items()}, redirects

    def missing_files(self, names: Sequence[str]) -> list[str]:
        """The files of these names the wiki does not have, in the order asked.

        Asked fifty at a time, the most one query takes. A redirect to a file
        counts as having it: the page draws the file it points at.
        """
        wanted = list(dict.fromkeys(bare_file(one) for one in names))
        missing: list[str] = []
        for at in range(0, len(wanted), 50):
            batch = wanted[at : at + 50]
            body = self._call({"action": "query", "titles": "|".join(f"File:{one}" for one in batch)})
            query = body.get("query", {})
            renamed = {one["from"]: one["to"] for one in query.get("normalized", [])}
            absent = {page["title"] for page in query.get("pages", {}).values() if "missing" in page}
            missing += [one for one in batch if renamed.get(f"File:{one}", f"File:{one}") in absent]
        return missing

    def files_with_sha1(self, sha1: str) -> list[str]:
        """Every file whose current version has these bytes, by name."""
        body = self._call(
            {"action": "query", "list": "allimages", "aisha1": sha1, "ailimit": "50"}
        )
        return [str(one["name"]).replace("_", " ") for one in body["query"]["allimages"]]

    def upload(
        self,
        name: str,
        data: bytes,
        comment: str,
        text: str = "",
        new_version: bool = False,
    ) -> None:
        """Put one file on the wiki.

        Args:
            name: The file's name, with or without ``File:``.
            data: The bytes.
            comment: The upload log's summary.
            text: The description page, for a new file. A new version leaves
                the description page as it is.
            new_version: Replace the current version of an existing file, which
                stays in the file's history. **One flag per file**: a caller
                passes it only for a file the maintainer named.

        Raises:
            Refused: If the wiki already holds these bytes under any name, if
                the file exists and ``new_version`` is not given, or if
                ``new_version`` is given for a file that does not exist.
            WikiError: If nobody has logged in, or the wiki refuses or warns.
        """
        if self._token is None:
            raise WikiError("not logged in")
        bare = bare_file(name)
        held = self.files_with_sha1(hashlib.sha1(data).hexdigest())
        if held:
            raise Refused(f"{bare}: the wiki already holds these bytes as {', '.join(held)}")
        exists = self.file(bare) is not None
        if exists and not new_version:
            raise Refused(f"{bare} exists; a new version needs its own go")
        if new_version and not exists:
            raise Refused(f"{bare} does not exist, so there is no version to replace")
        payload = {"action": "upload", "filename": bare, "comment": comment}
        if text:
            payload["text"] = text
        if new_version:
            # The one warning a checked new version raises is that the file
            # exists, which is its purpose; a duplicate was refused above.
            payload["ignorewarnings"] = "1"
        payload["token"] = self._token
        answer = self._call(payload, upload=(bare, data)).get("upload", {})
        if answer.get("result") != "Success":
            raise WikiError(f"upload refused for {bare}: {answer}")


def bare_file(name: str) -> str:
    """A file's name without the ``File:`` prefix."""
    return name.removeprefix("File:")


def multipart(fields: dict[str, str], name: str, data: bytes) -> tuple[bytes, str]:
    """A ``multipart/form-data`` body carrying the fields and one file.

    The boundary is derived from the file's own hash, so one upload is always
    encoded the same way.
    """
    boundary = "IdleonWikiBot" + hashlib.sha1(data).hexdigest()
    head = [
        f'--{boundary}\r\nContent-Disposition: form-data; name="{key}"\r\n\r\n'
        f"{value}\r\n"
        for key, value in fields.items()
    ]
    head.append(
        f'--{boundary}\r\nContent-Disposition: form-data; name="file"; '
        f'filename="{name}"\r\nContent-Type: application/octet-stream\r\n\r\n'
    )
    body = "".join(head).encode() + data + f"\r\n--{boundary}--\r\n".encode()
    return body, boundary
