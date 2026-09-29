# Task W12 — Draw the Star Signs constellation map from game data

**Model:** Opus · **Size:** M · **Touches:** `core/wiki/`, `core/cli/`, `wiki/`, [Star Signs](https://idleon.wiki/wiki/Star_Signs) and its images

**Read [`standards/wiki_editing.md`](../standards/wiki_editing.md) first.**

## What and why

The maintainer's request, as given:

> On Star Signs (https://idleon.wiki/wiki/Star_Signs), automatically generate
> images using game assets and data to label each constellation location,
> similar to how Claude generated the Sailing islands image previously.
> Potentially explore using SVGs and canvas to dynamically provide data to form
> the image so that it's easier to update with new content in the future,
> instead of having to regenerate the images in their entirety.

**The pattern is W7's Sailing map**: `wiki-sailing-map` draws the map as the
game's screen does, from the screen's assets and the repositories' positions,
and gives the same bytes on every run. The images are uploaded with
`wiki-files`, with the maintainer's go.

## What there is, measured 2026-09-29

- `Star Signs`: 9,344 bytes, 11 file links, 3 `#invoke` calls, no typed table.
- Repositories: `StarSignRepo`, `StarChartConstellationRepo`. Task 8 corrected
  the constellation's columns: `x1 -> x`, `x -> y`, `y -> requirementMin`.

## What to build

1. **Find how the game draws its star chart**: the background, where each
   constellation sits, and the labels. Read it from the drawing code, as W7
   did.
2. **Two forms to compare**, and then the maintainer chooses:
   - **a generated image**, W7's way;
   - **a drawn-in-page map**: the background image once, with an SVG overlay
     whose points and labels come from a data page, drawn by a module, as
     `Module:AreaMapDisplay` does for areas. A new constellation then needs
     only a data refresh. Measure what MediaWiki allows: inline SVG in
     wikitext is limited, and the module may have to emit an `<svg>` through
     an extension tag, or position HTML labels over an image. Say which works
     on this wiki, shown on the sandbox.
3. Every position and label comes through a repository. Data no repository
   holds goes to the Master Architect first.

## Open questions

1. **The image or the overlay**, once both are shown on the sandbox?
2. **What is labelled**: the constellation names, their numbers, or the
   requirement?

## Acceptance

- Every constellation is at the position the game draws it, compared side by
  side with the game's screen.
- The chosen form regenerates, or re-renders, from data alone for a new build.
- Uploads and page edits only with the maintainer's go.
