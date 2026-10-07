"""Take converted subjects out of data_pages: their import and their BUILDERS line.

    python .claude/scratch/W34/unlist.py bonus_ballot multi_meritocracy

A declared subject is discovered, so its builder is no longer listed.
"""
import re
import sys
from pathlib import Path

PATH = Path("idleonwikibot/core/wiki/data_pages.py")
text = PATH.read_text(encoding="utf-8")
for module in sys.argv[1:]:
    if "." in module:
        # A subpackage's page module: `from idleonwikibot.subjects.<package> import <page> as <package>_<page>`.
        package, page = module.split(".", 1)
        imported = f"from idleonwikibot.subjects.{package} import {page} as {package}_{page}\n"
        module = f"{package}_{page}"
    else:
        imported = f"    {module},\n"
    assert text.count(imported) == 1, f"{module} is not imported once"
    text = text.replace(imported, "", 1)
    builder = re.search(rf"^    {module}\.\w+,\n", text, re.M)
    assert builder, f"{module} has no BUILDERS line"
    text = text[:builder.start()] + text[builder.end():]
    assert f"{module}." not in text, f"{module} is still named in data_pages"
PATH.write_text(text, encoding="utf-8")
print("unlisted", ", ".join(sys.argv[1:]))
