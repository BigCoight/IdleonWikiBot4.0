"""Every file on the wiki with its SHA-1, read once, paged; saves nothing."""
import json, pathlib, time
from idleonwikibot.core.wiki.client import Wiki, DEFAULT_API
w = Wiki(DEFAULT_API)
out = {}
params = {"action": "query", "list": "allimages", "aiprop": "sha1", "ailimit": "500"}
calls = 0
while True:
    got = w._call(params)
    calls += 1
    for one in got["query"]["allimages"]:
        out.setdefault(one["sha1"], []).append(one["name"].replace("_", " "))
    if "continue" not in got:
        break
    params = {**params, **got["continue"]}
pathlib.Path(__file__).with_name("wiki_sha1.json").write_text(json.dumps(out), encoding="utf-8")
print("calls", calls, "files", sum(len(v) for v in out.values()), "distinct", len(out))
