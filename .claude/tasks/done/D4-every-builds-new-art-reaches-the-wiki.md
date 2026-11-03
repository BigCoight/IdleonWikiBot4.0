# Task D4 — Every build's new art reaches the wiki

**Model:** Opus · **Effort:** `medium` · **Size:** M — a naming rule per kind of picture, an update step that lists what the wiki lacks, and the backlog sent with a go.

**Read [`.claude/WORKER.md`](../WORKER.md) first.** **Lean**: fewest calls, batched scripts, short reports.

## What and why

No step of the update uploads a build's new art, so it never reaches the wiki unless someone notices (the maintainer, 2026-11-03, the second build running). Measured against the wiki by SHA-1 on 2026-11-03: of each build's new pictures (`generated/exported/<v>/new/images`), **1.23 lacks 79 of 178, 1.24 lacks 20 of 35, 1.25 lacks 15 of 15**. The six new items' pictures (Lovely Balloon, Celebration Gown, Tome Immortal Nametag, the three Tournament Coneheads) were uploaded by hand on 2026-11-03; the rest are still missing.

## The work

1. **A name for every kind of picture**, by the wiki's own convention, read from the files it already holds (`list=allimages&aisha1=` on a picture of the same kind): items by display name, cards, event shop icons, hats, nametags, NPC sprites, scene and interface art (`CapeVine*`, `MenaJelly*`, `ban_*`, `TournyMatchBG*`). A kind the wiki has no convention for is put to the maintainer with a proposed name and a real example, before anything is uploaded.
2. **An update step**: the update's dry run lists the build's new pictures the wiki lacks, under their names, and `wiki-files` sends them with the rest of the send's go. The wiki-files library is used, not copied.
3. **The bug in `wiki-files --pictures`**: on 1.25 it plans `File:Royal Armory Upgrade .png` for `RAupg54.png`, the number missing from the name. Find why the row's rule gives no number; fix it with a test.
4. **Animations**: the update never ran `sprites` on 1.25, so new monsters and companions got no GIFs; and the grid check refused Catherine's (`cathie`, `sprite-2-254`) clean 5 x 5 sheet as suspect ("art runs off 0.48 cell edges"), cut right with `--include-suspect`. Make `sprites` part of the update, list the build's new animations the wiki lacks in its dry run (companions carry only `<Name> Idle.gif` on the wiki), and loosen the check so a sheet like Catherine's passes while a monster sliced down the middle is still refused, with a test on both. `Catherine Idle.gif` was uploaded by hand on 2026-11-03.
5. **The backlog**: 1.23–1.25's missing pictures, dry run and change list, sent with a go.

## Acceptance

Every new picture of 1.23–1.25 is on the wiki under a name its kind's rule gives, or listed with the reason it is not (an embargo, a sheet the wiki cuts by hand); the update's dry run shows a build's missing pictures; the Royal Armory name carries its number. **CHECK, DON'T RECALL.**
