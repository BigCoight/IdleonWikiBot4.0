"""Rendering on the wiki without saving: a page or text parsed, a module run in the console, and a page's include size.

Part of :class:`~idleonwikibot.core.wiki.client.Wiki`, kept in its own module.
"""

from __future__ import annotations

from typing import Any

from idleonwikibot.core.wiki.errors import WikiError as WikiError


class RenderCalls:
    """The render calls of the wiki client."""

    #: Supplied by :class:`~idleonwikibot.core.wiki.client.Wiki`.
    _token: str | None

    def _call(
        self,
        data: dict[str, str],
        post: bool = False,
        upload: tuple[str, bytes] | None = None,
    ) -> dict[str, Any]:
        raise NotImplementedError


    def rendered(self, title: str) -> str:
        """A page's rendered HTML, as a reader gets it."""
        body = self._call({"action": "parse", "page": title, "prop": "text"})
        return str(body["parse"]["text"]["*"])

    def rendered_with(self, title: str, text: str, swapped: str, swapped_text: str, model: str) -> str:
        """``text`` rendered as page ``title`` would render it were ``swapped``'s
        text ``swapped_text`` (TemplateSandbox): a page's render before a change
        to a page it reads is saved. Saves nothing."""
        body = self._call({
            "action": "parse", "text": text, "title": title, "prop": "text", "contentmodel": "wikitext",
            "templatesandboxtitle": swapped, "templatesandboxtext": swapped_text,
            "templatesandboxcontentmodel": model,
        }, post=True)
        return str(body["parse"]["text"]["*"])

    def console(self, title: str, content: str, question: str) -> str:
        """What ``question`` prints and returns when run against ``content`` as module
        ``title`` (Scribunto's console, ``p`` being the module): a draft module tried
        before it is saved, through functions no ``#invoke`` reaches. Needs a login;
        saves nothing.

        Raises:
            WikiError: If nobody has logged in, or the draft or the question fails.
        """
        if self._token is None:
            raise WikiError("not logged in")
        body = self._call({
            "action": "scribunto-console", "title": title, "content": content,
            "question": question, "clear": "1", "token": self._token,
        }, post=True)
        if body.get("type") == "error":
            raise WikiError(f"{title}: {body.get('message', body)}")
        return str(body.get("print", "")) + str(body.get("return", ""))

    def include_size(
        self, title: str, text: str, swapped: str = "", swapped_text: str = "", model: str = ""
    ) -> int:
        """The post-expand include size ``text`` renders to as page ``title``, in
        bytes, from the parser's limit report. The wiki stops expanding a page
        at :data:`INCLUDE_CAP`. With ``swapped``, rendered as though that page's
        text were ``swapped_text`` (TemplateSandbox, as :meth:`rendered_with`).
        Saves nothing."""
        query = {
            "action": "parse", "text": text, "title": title, "prop": "limitreportdata", "contentmodel": "wikitext",
        }
        if swapped:
            query |= {"templatesandboxtitle": swapped, "templatesandboxtext": swapped_text,
                      "templatesandboxcontentmodel": model}
        body = self._call(query, post=True)
        for one in body["parse"].get("limitreportdata", []):
            if one.get("name") == "limitreport-postexpandincludesize":
                return int(one["0"])
        raise WikiError(f"{title}: the parser reported no include size")
