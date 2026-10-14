"""Read-only: each draft rendered in the articles that use it (TemplateSandbox), errors and changed lines counted.

    python .claude/scratch/W54/render_drafts.py [--per N]
"""
import argparse, difflib, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2])); sys.path.insert(0, str(HERE.parent / "W52"))
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki
from render_diff import lines

ERROR = re.compile(r'class="(?:error|scribunto-error)')


def render(wiki, article, title=None, text=None, model="wikitext"):
    extra = {} if title is None else {"templatesandboxtitle": title, "templatesandboxtext": text,
                                      "templatesandboxcontentmodel": model}
    got = wiki._call({"action": "parse", "format": "json", "page": article, "prop": "text", "disablelimitreport": "1",
                      **extra}, post=bool(extra))
    return str(got["parse"]["text"]["*"])


parser = argparse.ArgumentParser()
parser.add_argument("--per", type=int, default=3)
parser.add_argument("--only", nargs="*")
args = parser.parse_args()
wiki = Wiki(DEFAULT_API)
for draft in sorted((HERE / "drafts").glob("*.draft")):
    title = draft.stem.replace("_", ":", 1).replace("NPCInfobox:Box", "NPCInfobox/Box")
    if title.startswith("Template:"):
        title = title.replace("Template:NPCInfobox:Box", "Template:NPCInfobox/Box")
    if args.only and title not in args.only:
        continue
    model = "Scribunto" if title.startswith("Module:") else "wikitext"
    articles = [one for one in wiki.embedded_in(title) if ":" not in one][: args.per]
    for article in articles:
        before = render(wiki, article)
        after = render(wiki, article, title, draft.read_text(encoding="utf-8"), model)
        diff = [one for one in difflib.ndiff(lines(before), lines(after)) if one[:1] in "+-"]
        print(f"{title} | {article}: errors {len(ERROR.findall(before))} -> {len(ERROR.findall(after))}, "
              f"{len(diff)} lines differ")
        for one in diff[:4]:
            print("      " + one[:150])
