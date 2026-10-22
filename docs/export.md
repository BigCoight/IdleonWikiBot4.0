# The exports

`python -m idleonwikibot export --version 1.22` writes one build's data three
ways, under `generated/exported/1.22/`:

```
repo/<Category>/<Repository>.json   the rows keyed by their identity
list/<Category>/<Repository>.json   the same rows as an ordered list
ts/data/<Repository>.ts             the rows as TypeScript
ts/model/<model>Model.ts            one interface per kind of row
ts/enum/<enum>Enum.ts               the fixed vocabularies the rows use
```

`update` writes them for every new build, so the newest capture's export is
always there after a patch.

## What a repository is

Every file is one **repository**: one kind of game data, built from one or more
of the bundle's sections. A repository's name says the game system and the
thing -- `SpelunkingUpgradeRepo`, `AlchemyBubbleRepo`, `SneakingItemRepo` --
in the words the player sees, so a name reads the same without its folder.
The place's folder (`World 7/Bubba`, `Items`, `Plumbing/Server`) is where the file is filed, not part of
its identity.

Every field name says what the value is, from what the game does with it. A
column the game never reads, or reads to no settled effect, is named for what is
known of it -- `unreadColumn5`, `unusedResistance1` -- and is on the list of
questions for the game's developer. The two arguments of a growth curve are the
one exception: they are `x1` and `x2` inside a `scaling` object, the names the
wiki's own templates use, because what each means depends on the curve's
function.

## The JSON

**`repo/`** holds each repository as an object keyed by the row's identity --
an item's internal name, an upgrade's name, a monster's registration key:

```json
{
  "Learning the POW": {
    "name": "Learning the POW",
    "costBase": 0.07,
    "costIncrement": 1.5,
    "maxLevel": 99999,
    ...
  }
}
```

Use it to look a row up. It is also what the changelog compares, so rows are
matched by identity and a row the game inserted mid-table does not make every
later row look changed.

**`list/`** holds the same rows as an array, in the order the game keeps them.
Use it where order matters -- a shop's lineup, a talent tree.

Keys are camelCase.

## The TypeScript

`ts/` is a set of files to vendor into a TypeScript project as they are.

- **`data/<Repository>.ts`** exports one function, `init<Repository>()`, that
  returns the repository's rows, each wrapped with its identity:

  ```ts
  export class CardBase { constructor(public index: number, public data: CardModel) { } }

  export const initCardRepo = () => {
      return [
          new CardBase(0, <CardModel>{
              "monster": "mushG",
              "effect": new GameText("+{_Base_HP"),
              ...
  ```

  Most repositories carry the row's position (`index`); those whose rows are
  looked up by name carry the name (`id`) instead.
- **`model/<model>Model.ts`** declares one interface per kind of row, and the
  models they contain. A repository whose rows are of several kinds -- the
  sneaking items are hats, charms, gemstones and more -- has an interface per
  kind and a union of them.
- **`enum/<enum>Enum.ts`** declares each fixed vocabulary as a string enum.

### `GameText`

Every piece of the game's own text arrives as a `GameText`, declared in
`model/gameText.ts`, rather than as a `string`.

The game writes its text with underscores for spaces and with marks where values
go: `+{_Base_HP`. A consumer wants the readable form, `+{ Base HP`, most of the
time -- and the raw form some of the time, to split on the underscores or to
match the game's own strings. Handing over two strings would let the two drift
apart the first time either was reformatted. So the text crosses once, raw, and
the class derives the readable form by the same rule this project uses:

```ts
const effect = new GameText("+{_Base_HP");
`${effect}`        // "+{ Base HP" -- the readable form
effect.raw         // "+{_Base_HP" -- as the game ships it
effect.length      // the readable form's length
```

`GameText` extends `String`, so templates, `split`, `length` and `==` work on
the readable form. **`===` against a literal does not**, because the value is an
object: compare with `==`, with `String(text)`, or with `text.valueOf()`.

## Workers and the export cache

`export`, `extract` and `update` take `--workers N`. The default, 0, uses as many processes as the cores and the free memory allow; 1 does everything in the calling process.

* **Export.** Repositories are built in a pool, each worker holding its own copy of the sections and building a repository's dependencies once. The files written are the same as a one-process export's (a test compares them).
* **Extract.** The resource, map and behaviour pass runs in a second process beside the others. It reads only the bundle and the pak, and takes about a fifth of the run.
* **Update.** When the build before the new one has to be rebuilt for the comparison (the usual case after a release), that rebuild starts in a second process as `update` begins instead of after the new build is archived.

The export also keeps the last export of each repository in `generated/cache/export/<Repository>/<key>/`, the latest build's and the one before it. A repository is copied from there, and listed under "Repositories copied from the last export" in the update report, when the content of everything it read is unchanged: each section (`_manifest` included), each code fact it asked for, each repository it read (recursively), and every source file of the package that a build step can import (`core/store/fingerprint.py`). Any change in any of them rebuilds the repository. `--no-cache` ignores the cache.

## The format version

`format_version`, in `pyproject.toml`, counts changes to the **shape** of the
export: a field added, removed or renamed, a repository added or renamed, a
type changed. A change of values alone does not move it.

It is stamped into every capture (`archive list` shows it), and each release
that moves it says so in `RELEASES.md`, with every renamed repository and field
listed old -> new.

**When it changes, a consumer:**

1. reads that release's notes for what moved;
2. renames its imports and field references by the list -- a renamed repository
   changes its file names and its `init…` function, a renamed model changes its
   interface name, a renamed field changes its key;
3. re-vendors `ts/` whole, rather than patching files, because a rename also
   moves the files that import it.

Within this project nothing needs doing: comparisons read an older capture
through `overrides/names/renamed.toml`, so a renamed repository or field
compares as the same one.
