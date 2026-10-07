"""Read-only: each declared table rendered beside the live module's, as HTML.

    python .claude/scratch/W34/compare.py <Subject> [<Module>]

For every distinct live call of the subject's module (live.json's invokes:
function and arguments, on the article making it), `{{#invoke:<Module>|<fn>|..}}`
is rendered beside `{{#invoke:GameTable|table|<Subject>|<fn>|..}}`, with
Module:GameTable replaced through TemplateSandbox by the local
wiki/Module_GameTable.lua reading the subject's data page as the bot builds it
now (injected, since TemplateSandbox replaces one page at a time). A table
declared under another name than its function is mapped in the subject's
`calls`. Saves nothing. Writes compare/<Subject>/<fn>.{live,declared,diff}.
"""
import difflib
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, ".")
from idleonwikibot import subjects as package  # noqa: E402
from idleonwikibot.core.wiki.client import DEFAULT_API, Wiki  # noqa: E402
from idleonwikibot.core.wiki.source import Source  # noqa: E402
from idleonwikibot.core.wiki.subject import discover  # noqa: E402
from idleonwikibot.repos.version import Version  # noqa: E402

HERE = Path(__file__).parent
SECTIONS = Path("generated/sections")


def main() -> None:
    name = sys.argv[1]
    subject = next(one for one in discover(package) if one.__name__ == name)
    module_name = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else subject.wiki_name()
    # --payload=<method>:<file>: the subject's <method> returns that JSON (a page
    # built from builds this checkout does not hold, compared on its live data).
    for one in sys.argv[2:]:
        if one.startswith("--payload="):
            method, _, file = one[len("--payload="):].partition(":")
            live = json.loads(Path(file).read_text(encoding="utf-8"))
            setattr(subject, method, lambda self, live=live: live)
    built = subject(Source.for_version(Version("1.22", SECTIONS)), "1.22")
    payload = built.payload()
    w = Wiki(DEFAULT_API)
    module = Path("wiki/Module_GameTable.lua").read_text(encoding="utf-8")
    load = "local data = mw.loadJsonData('Module:' .. subject .. '/data.json')"
    assert module.count(load) >= 1
    demo = json.dumps(payload, ensure_ascii=False)
    assert "]====]" not in demo
    wiki_name = subject.wiki_name()
    module = module.replace(load, f"local data = (subject == '{wiki_name}') and DEMO or "
                                  "mw.loadJsonData('Module:' .. subject .. '/data.json')")
    module = module.replace("local KINDS = {}\n", "local DEMO = mw.text.jsonDecode([====[" + demo +
                            "]====])\nlocal KINDS = {}\n", 1)
    out = HERE / "compare" / name
    out.mkdir(parents=True, exist_ok=True)
    calls = json.load(open(HERE / "live.json", encoding="utf-8"))["invokes"]
    # --call=<function>[|args]@<page>: a call no article makes yet, compared too.
    for one in sys.argv[3:]:
        if one.startswith("--call="):
            function, _, page = one[len("--call="):].partition("@")
            name_args = function.split("|", 1)
            key = f"{module_name}|{name_args[0]}"
            calls.setdefault(key, []).append([page, "|" + name_args[1] if len(name_args) > 1 else ""])
    renamed = getattr(subject, "calls", {})

    def parse(text: str, page: str, sandbox: bool) -> str:
        asked = {"action": "parse", "text": text, "title": page, "prop": "text", "contentmodel": "wikitext",
                 "disablelimitreport": "1"}
        if sandbox:
            asked |= {"templatesandboxtitle": "Module:GameTable", "templatesandboxtext": module,
                      "templatesandboxcontentmodel": "Scribunto"}
        return re.sub(r"<!--.*?-->", "", w._call(asked, post=True)["parse"]["text"]["*"], flags=re.S).strip()

    same = total = 0
    for key, found in sorted(calls.items()):
        live_module, function = key.split("|", 1)
        if live_module.replace(" ", "") != module_name:
            continue
        # One page a distinct call, or every page where the page decides the table's arguments.
        chosen: dict[tuple[str, str, str], str] = {}
        for page, args in sorted(found, key=lambda one: (one[1], one[0])):
            mapped = built.call_for(renamed.get(function, function), args, page)
            chosen.setdefault((args, *mapped), page)
        for (args, table, declared_args), page in sorted(chosen.items()):
            total += 1
            old = parse("{{#invoke:" + live_module + "|" + function + args + "}}", page, False)
            new = parse("{{#invoke:GameTable|table|" + wiki_name + "|" + table + declared_args + "}}", page, True)
            tag = re.sub(r"[^\w]+", "_", function + args)[:60]
            (out / f"{tag}.live.html").write_text(old, encoding="utf-8")
            (out / f"{tag}.declared.html").write_text(new, encoding="utf-8")
            errors = len(re.findall(r'<[a-z]+[^>]*class="error"|scribunto-error', new))
            if old == new:
                same += 1
                print(f"{function}{args} on {page}: same ({len(old)} bytes), errors {errors}")
                continue
            diff = list(difflib.unified_diff(re.split(r"(?<=>)", old), re.split(r"(?<=>)", new), "live", "declared",
                                             lineterm="", n=0))
            (out / f"{tag}.diff").write_text("\n".join(diff), encoding="utf-8")
            changed = [line for line in diff if line[:1] in "+-" and not line.startswith(("+++", "---"))]
            print(f"{function}{args} on {page}: DIFFERS ({len(old)} -> {len(new)} bytes, {len(changed)} pieces), "
                  f"errors {errors}")
            for line in changed[:8]:
                print("   ", line[:220])
    print(f"{same} of {total} calls the same")


if __name__ == "__main__":
    main()
