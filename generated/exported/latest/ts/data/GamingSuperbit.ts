import { GameText } from '../model/gameText';
import { GamingSuperbitRowModel } from '../model/gamingSuperbitRowModel';

export class GamingSuperbitRowBase { constructor(public index: number, public data: GamingSuperbitRowModel) { } }



export const initGamingSuperbit = () => {
    return [    
        new GamingSuperbitRowBase(0, <GamingSuperbitRowModel>{
            "description": new GameText("x1.03₣ per Achievement you've unlocked (}).   Total bonus: x{₣"),
            "costMantissa": 1,
            "costExponent": 9,
            "name": new GameText("Bits Per Achievement"),
            "page": 0,
            "row": 0,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(1, <GamingSuperbitRowModel>{
            "description": new GameText("+1 Max Evolution for all plants. This is 20x rarer than normal evolutions"),
            "costMantissa": 3,
            "costExponent": 10,
            "name": new GameText("Plant evo"),
            "page": 0,
            "row": 0,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(2, <GamingSuperbitRowModel>{
            "description": new GameText("All obols give +40% more STR/AGI/WIS/LUK than what they say they do!"),
            "costMantissa": 2,
            "costExponent": 12,
            "name": new GameText("obol stat booster"),
            "page": 0,
            "row": 0,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(3, <GamingSuperbitRowModel>{
            "description": new GameText("MSA now gives +1% bonus Sailing Speed per 10 total Waves"),
            "costMantissa": 5,
            "costExponent": 16,
            "name": new GameText("MSA Sailing"),
            "page": 0,
            "row": 0,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(4, <GamingSuperbitRowModel>{
            "description": new GameText("+20% chance for +1 more bubble boosted by No Bubble Left Behind"),
            "costMantissa": 1,
            "costExponent": 22,
            "name": new GameText("Moar Bubbles"),
            "page": 0,
            "row": 0,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(5, <GamingSuperbitRowModel>{
            "description": new GameText("+1 Max Evolution for all plants. This one is 5000x rarer than normal"),
            "costMantissa": 3,
            "costExponent": 44,
            "name": new GameText("Plant evo"),
            "page": 0,
            "row": 0,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(6, <GamingSuperbitRowModel>{
            "description": new GameText("+5 Max HP for Worship Totem during Tower Defence summon battle"),
            "costMantissa": 2,
            "costExponent": 11,
            "name": new GameText("Worship Totem HP"),
            "page": 0,
            "row": 1,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(7, <GamingSuperbitRowModel>{
            "description": new GameText("Unlock the Totalizer for the Miniature Soul Apparatus (MSA) in World 3"),
            "costMantissa": 5,
            "costExponent": 13,
            "name": new GameText("MSA Totalizer"),
            "page": 0,
            "row": 1,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(8, <GamingSuperbitRowModel>{
            "description": new GameText("All shrines level up +50% faster than normal"),
            "costMantissa": 5,
            "costExponent": 14,
            "name": new GameText("Shrine Speed"),
            "page": 0,
            "row": 1,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(9, <GamingSuperbitRowModel>{
            "description": new GameText("If no Prayers equipped, get 1/5th bonus of all prayers, and no curses"),
            "costMantissa": 3,
            "costExponent": 17,
            "name": new GameText("No more Praying"),
            "page": 0,
            "row": 1,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(10, <GamingSuperbitRowModel>{
            "description": new GameText("+15% chance for Double Exp whenever claiming AFK gains"),
            "costMantissa": 2,
            "costExponent": 23,
            "name": new GameText("Double Exp"),
            "page": 0,
            "row": 1,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(11, <GamingSuperbitRowModel>{
            "description": new GameText("MSA now gives +1% bonus Class EXP per 10 total Waves"),
            "costMantissa": 4,
            "costExponent": 38,
            "name": new GameText("MSA Class EXP"),
            "page": 0,
            "row": 1,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(12, <GamingSuperbitRowModel>{
            "description": new GameText("+1% Library Checkout Speed per Gaming Lv.   Total Bonus: +{% Spd"),
            "costMantissa": 4,
            "costExponent": 19,
            "name": new GameText("Library Checkouts"),
            "page": 0,
            "row": 2,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(13, <GamingSuperbitRowModel>{
            "description": new GameText("MSA now gives +10% bonus Meal Cooking speed per 10 total Waves"),
            "costMantissa": 2,
            "costExponent": 20,
            "name": new GameText("MSA Mealing"),
            "page": 0,
            "row": 2,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(14, <GamingSuperbitRowModel>{
            "description": new GameText("All spice claimed, either manually or automatically, is worth 1.5x more."),
            "costMantissa": 4,
            "costExponent": 25,
            "name": new GameText("Spice Is Nice"),
            "page": 0,
            "row": 2,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(15, <GamingSuperbitRowModel>{
            "description": new GameText("+10 Max HP for Worship Totem during Tower Defence summon battle"),
            "costMantissa": 4,
            "costExponent": 31,
            "name": new GameText("Worship Totem HPr"),
            "page": 0,
            "row": 2,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(16, <GamingSuperbitRowModel>{
            "description": new GameText("MSA now gives +1% bonus Skill Exp per 10 total Waves"),
            "costMantissa": 4,
            "costExponent": 41,
            "name": new GameText("MSA Skill EXP"),
            "page": 0,
            "row": 2,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(17, <GamingSuperbitRowModel>{
            "description": new GameText("All spice claimed, either manually or automatically, is worth 2x more."),
            "costMantissa": 5,
            "costExponent": 47,
            "name": new GameText("Spice Is Nicer"),
            "page": 0,
            "row": 2,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(18, <GamingSuperbitRowModel>{
            "description": new GameText("+1 Max Evolution for all plants. This one is 250x rarer than normal"),
            "costMantissa": 2,
            "costExponent": 27,
            "name": new GameText("Plant evo"),
            "page": 0,
            "row": 3,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(19, <GamingSuperbitRowModel>{
            "description": new GameText("Your lowest Leveled character gets 1.5x Class EXP"),
            "costMantissa": 4,
            "costExponent": 29,
            "name": new GameText("Noobie Gains"),
            "page": 0,
            "row": 3,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(20, <GamingSuperbitRowModel>{
            "description": new GameText("MSA now gives +50% Bits for Gaming per 10 total Waves"),
            "costMantissa": 5,
            "costExponent": 33,
            "name": new GameText("MSA Big Bits"),
            "page": 0,
            "row": 3,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(21, <GamingSuperbitRowModel>{
            "description": new GameText("All atom upgrading is now 10% cheaper"),
            "costMantissa": 2,
            "costExponent": 36,
            "name": new GameText("Atom Redux"),
            "page": 0,
            "row": 3,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(22, <GamingSuperbitRowModel>{
            "description": new GameText("+30% chance for +1 more bubble boosted by No Bubble Left Behind"),
            "costMantissa": 4,
            "costExponent": 45,
            "name": new GameText("Even Moar Bubbles"),
            "page": 0,
            "row": 3,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(23, <GamingSuperbitRowModel>{
            "description": new GameText("All atoms now have +10 Max LV"),
            "costMantissa": 2,
            "costExponent": 50,
            "name": new GameText("Isotope Discovery"),
            "page": 0,
            "row": 3,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(24, <GamingSuperbitRowModel>{
            "description": new GameText("1.01x Class EXP per Spelunk Discovery.           Total Bonus: {x EXP"),
            "costMantissa": 5,
            "costExponent": 51,
            "name": new GameText("Classy Discoveries"),
            "page": 1,
            "row": 0,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(25, <GamingSuperbitRowModel>{
            "description": new GameText("Adds a new bonus to The Slab: +% Total Spelunking POW"),
            "costMantissa": 2,
            "costExponent": 53,
            "name": new GameText("Slabby Spelunking"),
            "page": 1,
            "row": 0,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(26, <GamingSuperbitRowModel>{
            "description": new GameText("1.02x Artifact chance per Spelunk Discovery.          Total Bonus: {x"),
            "costMantissa": 6,
            "costExponent": 55,
            "name": new GameText("Artifacto Discoveries"),
            "page": 1,
            "row": 0,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(27, <GamingSuperbitRowModel>{
            "description": new GameText("MSA now gives +2.5% Spelunking POW per 10 Waves over 300"),
            "costMantissa": 6,
            "costExponent": 58,
            "name": new GameText("MSA Spelunking"),
            "page": 1,
            "row": 0,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(28, <GamingSuperbitRowModel>{
            "description": new GameText("+20% Palette Luck per Snail LV over 25.        Total Bonus: +{% Luck"),
            "costMantissa": 6,
            "costExponent": 65,
            "name": new GameText("Lucky Snail"),
            "page": 1,
            "row": 0,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(29, <GamingSuperbitRowModel>{
            "description": new GameText("The Immortal Snail now has +10 Max LV"),
            "costMantissa": 5,
            "costExponent": 71,
            "name": new GameText("Snail Genesis"),
            "page": 1,
            "row": 0,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(30, <GamingSuperbitRowModel>{
            "description": new GameText("The Immortal Snail now has +5 Max LV"),
            "costMantissa": 3,
            "costExponent": 52,
            "name": new GameText("Snail Omega"),
            "page": 1,
            "row": 1,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(31, <GamingSuperbitRowModel>{
            "description": new GameText("Monument reward multi increases normally for +10 more days"),
            "costMantissa": 9,
            "costExponent": 54,
            "name": new GameText("Monument Infimulti"),
            "page": 1,
            "row": 1,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(32, <GamingSuperbitRowModel>{
            "description": new GameText("1.05x Collectible chance per Spelunk Discovery.       Total Bonus: {x"),
            "costMantissa": 8,
            "costExponent": 57,
            "name": new GameText("Jar Jar Collectible"),
            "page": 1,
            "row": 1,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(33, <GamingSuperbitRowModel>{
            "description": new GameText("Collect Ultimate Cogs while there are 5+ left to get a Jewel Cog (1/day)"),
            "costMantissa": 2,
            "costExponent": 59,
            "name": new GameText("Jewel Cogs"),
            "page": 1,
            "row": 1,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(34, <GamingSuperbitRowModel>{
            "description": new GameText("Adds a new bonus to The Slab: +% Research EXP gain"),
            "costMantissa": 3,
            "costExponent": 67,
            "name": new GameText("Slabby Research"),
            "page": 1,
            "row": 1,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(35, <GamingSuperbitRowModel>{
            "description": new GameText("+10 Max LV for Equinox upgrades"),
            "costMantissa": 4,
            "costExponent": 73,
            "name": new GameText("Equinox Unending"),
            "page": 1,
            "row": 1,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(36, <GamingSuperbitRowModel>{
            "description": new GameText("Can use Spelunking tools you don't have enough stamina for"),
            "costMantissa": 6,
            "costExponent": 58,
            "name": new GameText("Any tool Any time"),
            "page": 1,
            "row": 2,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(37, <GamingSuperbitRowModel>{
            "description": new GameText("The Squirrel now has a new 3rd upgrade to spend acorns on"),
            "costMantissa": 7,
            "costExponent": 61,
            "name": new GameText("Squirrel Triad"),
            "page": 1,
            "row": 2,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(38, <GamingSuperbitRowModel>{
            "description": new GameText("+1% Palette Luck per Total Colour LVs.        Total Bonus: +{% Luck"),
            "costMantissa": 6,
            "costExponent": 64,
            "name": new GameText("Colourful Luck"),
            "page": 1,
            "row": 2,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(39, <GamingSuperbitRowModel>{
            "description": new GameText("If no Prayers equipped, get 2/5th bonus of all prayers, and no curses"),
            "costMantissa": 2,
            "costExponent": 69,
            "name": new GameText("Prayers Begone"),
            "page": 1,
            "row": 2,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(40, <GamingSuperbitRowModel>{
            "description": new GameText("The Immortal Snail now has +10 Max LV"),
            "costMantissa": 5,
            "costExponent": 70,
            "name": new GameText("Snail Zenith"),
            "page": 1,
            "row": 2,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(41, <GamingSuperbitRowModel>{
            "description": new GameText("Adds a new bonus to slab when W7 Skill 3 comes out"),
            "costMantissa": 7,
            "costExponent": 76,
            "name": new GameText("Slabby Something"),
            "page": 1,
            "row": 2,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(42, <GamingSuperbitRowModel>{
            "description": new GameText("+1 Palette Colour Slot, and 2x total Palette Luck!"),
            "costMantissa": 3,
            "costExponent": 60,
            "name": new GameText("Bigger Palette"),
            "page": 1,
            "row": 3,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(43, <GamingSuperbitRowModel>{
            "description": new GameText("Bolaia studies ALSO adjacent caverns, not just the selected one!"),
            "costMantissa": 6,
            "costExponent": 63,
            "name": new GameText("Peripheral Vision"),
            "page": 1,
            "row": 3,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(44, <GamingSuperbitRowModel>{
            "description": new GameText("MSA now gives +0.3% Research EXP per 10 Waves over 300"),
            "costMantissa": 1,
            "costExponent": 68,
            "name": new GameText("MSA Research"),
            "page": 1,
            "row": 3,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(45, <GamingSuperbitRowModel>{
            "description": new GameText("+3% Palette Luck per Gaming LV over 200.       Total Bonus: +{% Luck"),
            "costMantissa": 3,
            "costExponent": 72,
            "name": new GameText("Gamer Luck"),
            "page": 1,
            "row": 3,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(46, <GamingSuperbitRowModel>{
            "description": new GameText("MSA will give a bonus for W7 skill 3 when released..."),
            "costMantissa": 6,
            "costExponent": 74,
            "name": new GameText("MSA Something"),
            "page": 1,
            "row": 3,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(47, <GamingSuperbitRowModel>{
            "description": new GameText("+1 LV for all Talents per 100 Class LV over 500.      Total Bonus: +{ LV"),
            "costMantissa": 8,
            "costExponent": 78,
            "name": new GameText("Timmy Talented"),
            "page": 1,
            "row": 3,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(48, <GamingSuperbitRowModel>{
            "description": new GameText("+1 Max Evolution for all plants. This is 250Kx rarer than normal evolutions"),
            "costMantissa": 1,
            "costExponent": 70,
            "name": new GameText("Plant evo"),
            "page": 2,
            "row": 0,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(49, <GamingSuperbitRowModel>{
            "description": new GameText("The Palette bonus from 'Peachy Pink' is 2x bigger now"),
            "costMantissa": 3,
            "costExponent": 73,
            "name": new GameText("Peachier Peach"),
            "page": 2,
            "row": 0,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(50, <GamingSuperbitRowModel>{
            "description": new GameText("Earn 1.50x more King Tokens to spend on King Rat's upgrades"),
            "costMantissa": 5,
            "costExponent": 76,
            "name": new GameText("A Kings Ransom"),
            "page": 2,
            "row": 0,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(51, <GamingSuperbitRowModel>{
            "description": new GameText("The Palette bonus from 'Ocean Blue' is 2x bigger now"),
            "costMantissa": 6,
            "costExponent": 79,
            "name": new GameText("Bluer Ocean"),
            "page": 2,
            "row": 0,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(52, <GamingSuperbitRowModel>{
            "description": new GameText("The Palette bonus from 'Red Orange' is 2x bigger now"),
            "costMantissa": 8,
            "costExponent": 83,
            "name": new GameText("Redder Orange"),
            "page": 2,
            "row": 0,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(53, <GamingSuperbitRowModel>{
            "description": new GameText("If no Prayers equipped, get 3/5th bonus of all prayers, and no curses"),
            "costMantissa": 4,
            "costExponent": 87,
            "name": new GameText("Prayers Aint Meta"),
            "page": 2,
            "row": 0,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(54, <GamingSuperbitRowModel>{
            "description": new GameText("The Palette bonus from 'Offwhite' is 2x bigger now"),
            "costMantissa": 2,
            "costExponent": 72,
            "name": new GameText("Further Offcolour"),
            "page": 2,
            "row": 1,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(55, <GamingSuperbitRowModel>{
            "description": new GameText("+2% Megacrop chance per Farming LV over 300  Total Bonus: {x Chance"),
            "costMantissa": 6,
            "costExponent": 77,
            "name": new GameText("Mo Stickers Mo Bonusers"),
            "page": 2,
            "row": 1,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(56, <GamingSuperbitRowModel>{
            "description": new GameText("Adds a new Bits Gain multi based on best Log Minigame highscore"),
            "costMantissa": 1,
            "costExponent": 84,
            "name": new GameText("Pro Log Flipper"),
            "page": 2,
            "row": 1,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(57, <GamingSuperbitRowModel>{
            "description": new GameText("+1 Max Evolution for all plants. This is 10Mx rarer than normal evolutions"),
            "costMantissa": 8,
            "costExponent": 86,
            "name": new GameText("Plant evo"),
            "page": 2,
            "row": 1,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(58, <GamingSuperbitRowModel>{
            "description": new GameText("The Palette bonus from 'Neon Tree' is 2x bigger now"),
            "costMantissa": 5,
            "costExponent": 90,
            "name": new GameText("Everybody Talks"),
            "page": 2,
            "row": 1,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(59, <GamingSuperbitRowModel>{
            "description": new GameText("All the '2x Palette bonus from specific colours' upgrades now give 2.5x"),
            "costMantissa": 4,
            "costExponent": 93,
            "name": new GameText("Colourier Colours"),
            "page": 2,
            "row": 1,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(60, <GamingSuperbitRowModel>{
            "description": new GameText("Boosts odds of finding one of King Rat's Crowns by 1.50x"),
            "costMantissa": 9,
            "costExponent": 75,
            "name": new GameText("Royal Flora"),
            "page": 2,
            "row": 2,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(61, <GamingSuperbitRowModel>{
            "description": new GameText("The Palette bonus from 'Babby Blue' is 2x bigger now"),
            "costMantissa": 1,
            "costExponent": 86,
            "name": new GameText("Babbiest Blue"),
            "page": 2,
            "row": 2,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(62, <GamingSuperbitRowModel>{
            "description": new GameText("All Farming Stickers give 1.20x higher bonuses now and forever"),
            "costMantissa": 1,
            "costExponent": 92,
            "name": new GameText("Bettah Stickahs"),
            "page": 2,
            "row": 2,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(63, <GamingSuperbitRowModel>{
            "description": new GameText("1.10x Class EXP for all players"),
            "costMantissa": 3,
            "costExponent": 96,
            "name": new GameText("Experienced Gamer"),
            "page": 2,
            "row": 2,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(64, <GamingSuperbitRowModel>{
            "description": new GameText("1.10x Damage Multi for all players, unaffected by DMG scaling"),
            "costMantissa": 7,
            "costExponent": 98,
            "name": new GameText("Destructive Gamer"),
            "page": 2,
            "row": 2,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(65, <GamingSuperbitRowModel>{
            "description": new GameText("1.30x Palette Luck, straight up multiplier for your colouring needs"),
            "costMantissa": 1,
            "costExponent": 100,
            "name": new GameText("Artistic Gamer"),
            "page": 2,
            "row": 2,
            "column": 5,
            "shifted": false
        }),
        new GamingSuperbitRowBase(66, <GamingSuperbitRowModel>{
            "description": new GameText("Opponents in Mr. Minehead's Depth Charge always have 1 less mine."),
            "costMantissa": 1,
            "costExponent": 80,
            "name": new GameText("Less Charge"),
            "page": 2,
            "row": 3,
            "column": 0,
            "shifted": false
        }),
        new GamingSuperbitRowBase(67, <GamingSuperbitRowModel>{
            "description": new GameText("Your sushi generate +100% more Bucks at the Sushi Station!"),
            "costMantissa": 2,
            "costExponent": 89,
            "name": new GameText("Small Gratuity"),
            "page": 2,
            "row": 3,
            "column": 1,
            "shifted": false
        }),
        new GamingSuperbitRowBase(68, <GamingSuperbitRowModel>{
            "description": new GameText("Boosts your Cooking Mastery EXP gain rate by 1.40x"),
            "costMantissa": 4,
            "costExponent": 100,
            "name": new GameText("Cooking Master"),
            "page": 2,
            "row": 3,
            "column": 2,
            "shifted": false
        }),
        new GamingSuperbitRowBase(69, <GamingSuperbitRowModel>{
            "description": new GameText("1.25x hourly Lumi Gains for the Menagerie"),
            "costMantissa": 5,
            "costExponent": 108,
            "name": new GameText("Lumi Gainz"),
            "page": 2,
            "row": 3,
            "column": 3,
            "shifted": false
        }),
        new GamingSuperbitRowBase(70, <GamingSuperbitRowModel>{
            "description": new GameText("Aint no way I'm lettin' ya buy this here upgrade, no way no how."),
            "costMantissa": 2,
            "costExponent": 150,
            "name": new GameText("No Way"),
            "page": 2,
            "row": 3,
            "column": 4,
            "shifted": false
        }),
        new GamingSuperbitRowBase(71, <GamingSuperbitRowModel>{
            "description": new GameText("Yea, what he said."),
            "costMantissa": 2,
            "costExponent": 150,
            "name": new GameText("No How"),
            "page": 2,
            "row": 3,
            "column": 5,
            "shifted": false
        })    
]
}
