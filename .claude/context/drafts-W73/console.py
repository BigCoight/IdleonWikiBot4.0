"""Read-only: load a draft module in Scribunto's console (saves nothing) and print answers."""
import sys
from pathlib import Path
from idleonwikibot.core.wiki import upload
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
title, draft = sys.argv[1], Path(sys.argv[2]).read_text(encoding="utf-8")
w = Wiki(DEFAULT_API)
w.log_in(*upload.credentials(None, None))
token = w._call({"action": "query", "meta": "tokens", "format": "json"})["query"]["tokens"]["csrftoken"]
for question in sys.argv[3:]:
    got = w._call({"action": "scribunto-console", "format": "json", "title": title, "content": draft,
                   "question": question, "token": token, "clear": "1"}, post=True)
    print(question, "->", got.get("print", ""), got.get("return", ""), got.get("message", ""), got.get("type"))
