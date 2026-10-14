---
task: update-day-and-publishing
bump: minor
format: false
renderer: false
---
- The app's **Update day** page (`/report`, and the front page while a game build is installed and not captured, or while the newest build has a publish step not ticked) holds the build's checklist: captured, new tables labelled or set aside, facts captured, changelog published, subjects published, images uploaded, committed. Four steps are measured each time the page is drawn; the three publishes are ticked by their run or by hand and kept in `generated/updates/<label>/checklist.json`, so a half-done update opens on the first step left.
- The page lists what broke, what is new and what changed, each linked to where it is fixed: new tables to Label, new code-held data to Capture and `new-fact`, refused facts to `/facts/code`, changed repositories to their changelog page, facts whose value changed in their history, and the wiki subjects whose data page differs from the live wiki. The update report now names the repositories that changed (`changed_repositories`): 60 on 1.22 against 1.21.
- New command **`wiki-publish`**: plans, sandboxes and publishes a build's changelog, changed subjects and images. `--sandbox` writes each changed page under `User:<account>/sandbox/<build>/` and a red-and-green `Changes` page per batch. `--upload` runs `wiki-upload --tree changes`, `wiki-update` and `wiki-files` in that order, each only if its sandbox pass is what would be sent now, and stops at the first that fails. From the app, publishing asks for the batch typed back.
- New command **`new-fact`**: drafts a fact no shape fits from a string the code holds once: its declaration, record model, one-row repository and a test. A string held more than once is refused, each place listed.
- A question button on the update page files a column or fact on the developer question list, refused when it uses this project's own names.
