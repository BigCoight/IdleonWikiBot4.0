"""Add the new item templates to the manifest that names each file's page."""

from __future__ import annotations

import json
import pathlib

NEW = {
    "Template_ItemDropHead.wiki": "Template:ItemDropHead",
    "Template_ItemDropRow.wiki": "Template:ItemDropRow",
    "Template_ItemRecipeRow.wiki": "Template:ItemRecipeRow",
    "Template_ItemRecipeTotalRow.wiki": "Template:ItemRecipeTotalRow",
    "Template_ItemRecipeTabs.wiki": "Template:ItemRecipeTabs",
    "Template_ItemStampBonus.wiki": "Template:ItemStampBonus",
    "Template_ItemStatueBonus.wiki": "Template:ItemStatueBonus",
    "Template_ItemGoldenFoodBonus.wiki": "Template:ItemGoldenFoodBonus",
    "Template_ItemTrapRow.wiki": "Template:ItemTrapRow",
}

path = pathlib.Path("wiki/_pages.json")
pages = json.loads(path.read_text(encoding="utf-8"))
have = {one["file"] for one in pages}

for file, title in NEW.items():
    if not (pathlib.Path("wiki") / file).exists():
        raise SystemExit(f"no such file: {file}")
    if file in have:
        print(f"already listed: {file}")
        continue
    pages.append({"file": file, "title": title})
    print(f"added {file} -> {title}")

pages.sort(key=lambda one: one["file"])
path.write_text(json.dumps(pages, indent=1) + "\n", encoding="utf-8")
print(f"\n{len(pages)} pages in the manifest")
