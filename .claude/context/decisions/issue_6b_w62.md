# Issue #6, second part: max levels, update times, Lab Rotation (W62)

*The maintainer, 2026-10-19, answering the question round.*

**778. A page fed by the recording workflow states its readings and its
publish.** Pet Mart, Pet Mart/History, the Tournament pages and Leaderboards
say the interval the workflow reads at (`tournament-record.yml`, cron
`17 */6 * * *`), the last reading (the newest history line's `at`), the next
reading as a live countdown, and when the page was published. The page itself
is published by hand (decision 772), so it names no "next update" of its own.
Times are Pacific, as the Pet Mart and Tournament pages show them.

**779. Lab Rotation reads the game.** A `LabRotation` subject publishes the
chips, the jewels, their pictures and the rule's numbers (the slot seed step,
the reroll step, the Laboratory Bling swap and its index ranges), read as a
code fact. `Module:Lab Rotation` gains one function drawing any number of weeks
from one `#invoke`; `Template:Lab Rotation` becomes that one call. The
hand-written `Module:Lab Rotation/Data` stops being read.

**780. Lab Rotation's dates are Pacific**, with the start time, since a week
turns at Thursday 00:00 UTC (Wednesday evening in Pacific time).

**781. The whole brief is surveyed before any code**, including caps not
named `*MaxLV` in the game's code (a `min(N, level)` on a level).

*The maintainer, 2026-10-19, after the survey.*

**782. Talent max levels are published with the talents.** The talents whose
max the game raises one by one (`TotalTalentPoints`: the stat talents, the
bubble-capped class talents, Sleepin' On The Job, Toilet Paper Postage, the
vault's star talent) carry their raised max and its sources in the bot's talent
data; the class pages' talent cards name them and the calculators take the
raised max. The Talent Library book max (`maxBookLv`) goes in Construction's
Library text.

**783. A subject whose max levels change moves to 1.23** (Divinity, Farming,
Upgrade Vault), with every row 1.23 changes listed in the change list before
the go.

**784. Order**: Lab Rotation; the update line; Divinity; the unread max-level
systems (towers, library and talents, land rank, markets, snail, sneaking,
coral pillar, shiny); pictures; issue #2's traces; overrides; issue #6's later
items; the text-against-effect command.

*The maintainer, 2026-10-20.*

**785. A calculator whose max a source raises without a top has no cap.**
Divinity's blessing max is 100 + Threadhead 80 + Big Blessings up to 30 +
Pointed Prism 25 + Sharpened Axe 25 + Coral Kid upgrade 2's 2 per level, which
has no most; the Blessing and Minor Link level box takes any level and the cost
column drops its "to max" line. Where every source has a top, the cap is the
base plus every source at its most.

**786. One shared reader and one shared module for max levels.** A bot helper
reads a formula's sources from `StatBonusRepo` (named, with the game's text)
and each source's value from its own row (a flat amount, or a per-level value
up to a most); each subject publishes a `maxLevels` values block; the new
`Module:Max Level` draws the list in an article's text. A source the game
names nowhere is named by its system and number.

**787. The max-level sources are a table** (source, system, adds, up to; the
base and the max; "no cap" where a source has no most), collapsible and open.

**788. The rest of the max levels are built all at once, then reviewed
together.** *(The maintainer, 2026-10-20: "Make all the max level changes
once, then lets see the changes.")* Every remaining system's data, module and
article change is built locally; one sandbox and one change list show them
all before a single go. Farming's step, ready on 2026-10-20, waits for it.

*The maintainer, 2026-10-20, on the picture survey.*

**789. A bot table finds a picture the game holds through an asset map.** A
generated file maps each game asset to the wiki file holding the same bytes
(SHA-1), refreshed by a command after uploads; subjects name the asset. The
hand entries that are exact copies of a game sprite go (45 on 1.23).

**790. Every animation is rebuilt from the game's frames**: the Coral Reef's
fish, the vendors and the NPCs. Each overwrite of a wiki GIF is shown before
it is sent.

**791. A module's own icons move into data**: each file name a module writes
goes to its subject's data, read from the game where the sprite exists, or to
the subject's notes page where the data has no place for it.

*The maintainer, 2026-10-20, on the animation review.*

**792. A GIF holds no frame longer than 1 second.** The game holds some for
seconds (Bandit Bob 10 s, the Auto Arm 4 s); every other frame keeps the
game's own duration.

**793. Every NPC and scenery animation is trimmed** to the union of what its
frames draw, one box for all frames.

**794. A wiki animation is replaced only by the animation it is**: the one
whose frame count and cell fit the wiki's file (the same animation cropped
smaller counts). One the wiki assembled from several animations, or with
motion the game's code adds, keeps the wiki's GIF.

*The maintainer, 2026-10-20, on the animations the code drives.*

**795. A frame the code picks by chance plays each path once**: the idle loop
once, then each branch once, then the loop again.

**796. A frame the game's state picks plays every state in sequence** in one
GIF: the resting loop, then each triggered part (the Chest opening, The
Button pressed, each Jelly frame, Coral Kid's second loop, Picnic Stowaway past
its quest step, the Spike Trap's wait and strike).

**797. A movement the code adds is drawn**: Whattso's sine bob moves its frames,
the canvas taller by the bob.

*The maintainer, 2026-10-20, on the vendors, Killroy and the reef fish.*

**798. A vendor GIF is its shop alone**: the town's painted ground and the
keeper, animated by its replayed frame rules, without the sky or the town's
other actors, cut to the shop's box. *(Revised the same day: a box centred on
the keeper, with the whole town drawn, was refused.)*

**801. Each shop's box is one line of data**: the map, the keeper's animation,
the box in map coordinates and the wiki file, seeded from the framing of the
wiki's own files; a new vendor is one new line. The cut refuses a box its
keeper no longer stands in.

**802. All picture work runs on every update**: the NPC and scenery export
(the reef fish among it), the coins, the shops and Killroy, and one manifest naming the
wiki file each exported picture goes to, which the upload command reads.

**799. Killroy is his head on his pile**, placed as the code places them, every
rest pose and sequence in turn (795, 796).

**800. The reef fish are the scenery export's own**: the game's frames and
durations at 2×, each trimmed to itself. *(Revised the same day from 5× on
200×125, then from one shared box.)*

## Rules the survey settled (game facts, not choices)

- The rotation's swap follows the code, not the Bling's text: index 21-23 of
  any slot always becomes index -10; 18-20 becomes -10 unless Jade Emporium
  upgrade 37 (Laboratory Bling) is bought. It reaches the chip slots too,
  while the Bling's text names jewels only, so the page carries the generated
  text-against-effect note.
- The server's `ChipRepo` replaces a slot when it is not -1 (all -1 in the
  three snapshots of 2026-09-28 to 2026-10-16).
- An animation whose frames the code picks (`setCurrentFrame` keyed on the
  animation or NPC name) is not its plain cut: Bandit Bob, Goldric, Picnic
  Stowaway, Mr Pigibank, Postboy Pablob, Promotheus, the Auto Arm, the Anvil,
  the Storage Chest, the Spike Trap, ButtonG, JellyCube and CoralBoi (Coral
  Kid's town figure, Scenery3, 26 frames in two loops by
  `OptionsListAccount[622]`). Whattso moves by `setY` on a sine. A
  `growTo(2,2,0)` or `growTo(2,2,.01)` is the fixed 2× scale, not motion.
- Poigu and Town Marble are one frame in every build from 1.00 to 1.23, and no
  code moves them.
- Each coin's spin is an animation of actor type `ItemDrop` (sprite 45),
  named by the coin's number, 6 frames at 100 ms: full face, turning, edge
  (frame 3), turning back. `Coins.gif` plays coins 1 to 30, each through
  frames 3, 4, 5, 0, 1, 2, so the coin changes at its edge.
