import { TaskDailyModel } from '../model/taskDailyModel';

export class TaskDailyBase { constructor(public index: number, public data: TaskDailyModel) { } }



export const initTaskDailyRepo = () => {
    return [    
        new TaskDailyBase(0, <TaskDailyModel>{
            "world": 0,
            "name": "It's a me, Regularigi!",
            "text": "Defeat { Poops. Try to resist your urge to jump on them though...",
            "threshold": 69,
            "points": 4
        }),
        new TaskDailyBase(1, <TaskDailyModel>{
            "world": 0,
            "name": "Sayin' yo to your bro",
            "text": "Say hi to Funguy. Like... literally say hi.",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(2, <TaskDailyModel>{
            "world": 0,
            "name": "Cant stop my Chop A",
            "text": "Chop { oak logs. Minigames will probably make this easier!",
            "threshold": 250,
            "points": 2
        }),
        new TaskDailyBase(3, <TaskDailyModel>{
            "world": 0,
            "name": "Cant stop my Chop B",
            "text": "Chop { bleach logs. Minigames will probably make this easier!",
            "threshold": 200,
            "points": 2
        }),
        new TaskDailyBase(4, <TaskDailyModel>{
            "world": 0,
            "name": "Cant stop my Chop C",
            "text": "Chop { jungle logs. Minigames will probably make this easier!",
            "threshold": 150,
            "points": 3
        }),
        new TaskDailyBase(5, <TaskDailyModel>{
            "world": 0,
            "name": "Cant stop my Chop D",
            "text": "Chop { forest fibre logs. Minigames will probably make this easier!",
            "threshold": 100,
            "points": 3
        }),
        new TaskDailyBase(6, <TaskDailyModel>{
            "world": 0,
            "name": "Cant stop my Chop E",
            "text": "Chop { toilet logs. You can find this tree somewhere smelly!",
            "threshold": 75,
            "points": 4
        }),
        new TaskDailyBase(7, <TaskDailyModel>{
            "world": 0,
            "name": "Cant stop my Chop F",
            "text": "Chop { veiny logs. You can find this tree somewhere tree-y!",
            "threshold": 50,
            "points": 5
        }),
        new TaskDailyBase(8, <TaskDailyModel>{
            "world": 0,
            "name": "... so I started swingin A",
            "text": "Mine { copper ores.",
            "threshold": 200,
            "points": 2
        }),
        new TaskDailyBase(9, <TaskDailyModel>{
            "world": 0,
            "name": "... so I started swingin B",
            "text": "Mine { iron ores.",
            "threshold": 125,
            "points": 2
        }),
        new TaskDailyBase(10, <TaskDailyModel>{
            "world": 0,
            "name": "... so I started swingin C",
            "text": "Mine { gold ores.",
            "threshold": 80,
            "points": 3
        }),
        new TaskDailyBase(11, <TaskDailyModel>{
            "world": 0,
            "name": "... so I started swingin D",
            "text": "Mine { platinum ores.",
            "threshold": 50,
            "points": 4
        }),
        new TaskDailyBase(12, <TaskDailyModel>{
            "world": 0,
            "name": "Escapin' the 'laws",
            "text": "Save the Picnic Stowaway from having lunch with his Inlaws",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(13, <TaskDailyModel>{
            "world": 0,
            "name": "Spiketrap Strikeout",
            "text": "Get a score of at least 3 in the Spiketrap Surprise minigame.",
            "threshold": 3,
            "points": 2
        }),
        new TaskDailyBase(14, <TaskDailyModel>{
            "world": 0,
            "name": "Lol get rekt rocco doggo",
            "text": "Say 'sit noob' over the destroyed rubble of a very big bad doggy",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(15, <TaskDailyModel>{
            "world": 0,
            "name": "Oh no, not mikey!",
            "text": "Sell one of your boss keys to the tiki vendor in the Forest Villa town.",
            "threshold": 1,
            "points": 3
        }),
        new TaskDailyBase(16, <TaskDailyModel>{
            "world": 0,
            "name": "Baboon Yoda",
            "text": "Gaze upon Bolby Yoga... or is it Baba Yo Gabba Gabba? Just go see the House Boss",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(17, <TaskDailyModel>{
            "world": 0,
            "name": "Pranking the prankster",
            "text": "Drop a green leaf on Stiltzcho.",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(18, <TaskDailyModel>{
            "world": 0,
            "name": "No Purchase Necessary",
            "text": "Wear a Gem Shop hat. Or say in chat 'Gimme a free pass Lava or Ill rate 1 star'.",
            "threshold": 1,
            "points": 5
        }),
        new TaskDailyBase(19, <TaskDailyModel>{
            "world": 0,
            "name": "Here Friend!",
            "text": "Send a bonus to a friend! Easily done through the Friends Tab in the Codex!",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(20, <TaskDailyModel>{
            "world": 0,
            "name": "Best Friend Forever!",
            "text": "Add someone to your friends list! Make sure to enable '2x tap' in the Options!",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(21, <TaskDailyModel>{
            "world": 0,
            "name": "Look son, a legend!",
            "text": "Double tap on a player who is over Lv. 50! Make sure to enable '2x tap' in the Options!",
            "threshold": 1,
            "points": 3
        }),
        new TaskDailyBase(22, <TaskDailyModel>{
            "world": 0,
            "name": "Statue Simp",
            "text": "Deposit a statue because I told you to, you simp! lol... whats a simp btw?",
            "threshold": 1,
            "points": 2
        }),
        new TaskDailyBase(23, <TaskDailyModel>{
            "world": 0,
            "name": "Forge Foreman Grillin",
            "text": "Grill some raw iron into a sizzlin stack of 25 Iron Bars! Juicy!",
            "threshold": 1,
            "points": 3
        }),
        new TaskDailyBase(24, <TaskDailyModel>{
            "world": 0,
            "name": "The sun burns my eyes!",
            "text": "Craft 5 Farmer Brims.",
            "threshold": 5,
            "points": 3
        }),
        new TaskDailyBase(25, <TaskDailyModel>{
            "world": 0,
            "name": "The grass ticles my feet!",
            "text": "Craft 1 Flip Flops.",
            "threshold": 1,
            "points": 3
        }),
        new TaskDailyBase(26, <TaskDailyModel>{
            "world": 0,
            "name": "The thorns cut my ankle!",
            "text": "Craft 3 Torn Jeans. Hopefully it isnt their right ankle being scraped...",
            "threshold": 3,
            "points": 3
        }),
        new TaskDailyBase(27, <TaskDailyModel>{
            "world": 0,
            "name": "The wind chills my body!",
            "text": "Craft 4 Orange Tee's, better make them Extra Large too.",
            "threshold": 4,
            "points": 3
        }),
        new TaskDailyBase(28, <TaskDailyModel>{
            "world": 1,
            "name": "Fishin for Fishies A",
            "text": "Reel in { Goldfish. No, theyre not smiling back, why do u ask?",
            "threshold": 150,
            "points": 4
        }),
        new TaskDailyBase(29, <TaskDailyModel>{
            "world": 1,
            "name": "Fishin for Fishies B",
            "text": "Reel in { Hermit Cans. Mhmmmm, oily!",
            "threshold": 80,
            "points": 4
        }),
        new TaskDailyBase(30, <TaskDailyModel>{
            "world": 1,
            "name": "Fishin for Fishies C",
            "text": "Reel in { Jellyfish. Don't use their tentacles as shoelaces!",
            "threshold": 50,
            "points": 5
        }),
        new TaskDailyBase(31, <TaskDailyModel>{
            "world": 1,
            "name": "Fishin for Fishies D",
            "text": "Reel in { Bloaches. Go on then, no use reading any longer!",
            "threshold": 20,
            "points": 5
        }),
        new TaskDailyBase(32, <TaskDailyModel>{
            "world": 1,
            "name": "Doing the Dev's Job A",
            "text": "Catch { bugs, specifically Flies.",
            "threshold": 200,
            "points": 4
        }),
        new TaskDailyBase(33, <TaskDailyModel>{
            "world": 1,
            "name": "Doing the Dev's Job B",
            "text": "Catch { bugs, specifically Butterflies.",
            "threshold": 150,
            "points": 4
        }),
        new TaskDailyBase(34, <TaskDailyModel>{
            "world": 1,
            "name": "Doing the Dev's Job C",
            "text": "Catch { bugs, specifically Cereal.",
            "threshold": 100,
            "points": 5
        }),
        new TaskDailyBase(35, <TaskDailyModel>{
            "world": 1,
            "name": "Doing the Dev's Job D",
            "text": "Catch { bugs, specifically Fruitflies.",
            "threshold": 50,
            "points": 5
        }),
        new TaskDailyBase(36, <TaskDailyModel>{
            "world": 1,
            "name": "Obol, More like Garbo!",
            "text": "Turn { Obols into fragments.",
            "threshold": 2,
            "points": 5
        }),
        new TaskDailyBase(37, <TaskDailyModel>{
            "world": 1,
            "name": "Well Yes, but Actually No",
            "text": "Say 'Those would be cool crusade bosses' at the Sands of Time",
            "threshold": 1,
            "points": 5
        }),
        new TaskDailyBase(38, <TaskDailyModel>{
            "world": 1,
            "name": "Lol Gottem!",
            "text": "Get hit by the desert boss's most deadly attack",
            "threshold": 1,
            "points": 5
        }),
        new TaskDailyBase(39, <TaskDailyModel>{
            "world": 1,
            "name": "Into the Mix You Go!",
            "text": "Drop Bobjoepickle into the Cauldron. Good luck!",
            "threshold": 1,
            "points": 4
        }),
        new TaskDailyBase(40, <TaskDailyModel>{
            "world": 1,
            "name": "Lift with your Back!",
            "text": "Pick up { Items. Also, don't lift with your back IRL, only in game!",
            "threshold": 300,
            "points": 5
        }),
        new TaskDailyBase(41, <TaskDailyModel>{
            "world": 1,
            "name": "Take a Breather",
            "text": "No Daily Task today, have a rest day!",
            "threshold": 1,
            "points": 5
        }),
        new TaskDailyBase(42, <TaskDailyModel>{
            "world": 1,
            "name": "Pie is Better!",
            "text": "Defeat { Crabcakes actively.",
            "threshold": 69,
            "points": 5
        }),
        new TaskDailyBase(43, <TaskDailyModel>{
            "world": 1,
            "name": "I am the High Tide",
            "text": "Defeat { Sandcastles actively.",
            "threshold": 69,
            "points": 6
        }),
        new TaskDailyBase(44, <TaskDailyModel>{
            "world": 1,
            "name": "Boppin' Spuds",
            "text": "Defeat { Mashed Potatos actively.",
            "threshold": 69,
            "points": 6
        }),
        new TaskDailyBase(45, <TaskDailyModel>{
            "world": 2,
            "name": "Critter Collector A",
            "text": "Collect { Froge from a trap. Just don't let it hop away!",
            "threshold": 1,
            "points": 4
        }),
        new TaskDailyBase(46, <TaskDailyModel>{
            "world": 2,
            "name": "Critter Collector B",
            "text": "Collect { scorpie trap. Just don't let it sting you in 'that' area!",
            "threshold": 1,
            "points": 5
        }),
        new TaskDailyBase(47, <TaskDailyModel>{
            "world": 2,
            "name": "Critter Collector C",
            "text": "Collect { Mousey from a trap. Just don't let it gross you out!",
            "threshold": 1,
            "points": 6
        }),
        new TaskDailyBase(48, <TaskDailyModel>{
            "world": 2,
            "name": "Critter Collector D",
            "text": "Collect { Pingy from a trap. Just don't let it ping you in discord!",
            "threshold": 1,
            "points": 7
        }),
        new TaskDailyBase(49, <TaskDailyModel>{
            "world": 2,
            "name": "Worship my Skill A",
            "text": "Defeat { Glublins in Tower Defence. Good, they're ugly anyway!",
            "threshold": 150,
            "points": 5
        }),
        new TaskDailyBase(50, <TaskDailyModel>{
            "world": 2,
            "name": "Worship my Skill B",
            "text": "Defeat { Moonmoons in Tower Defence.",
            "threshold": 100,
            "points": 6
        }),
        new TaskDailyBase(51, <TaskDailyModel>{
            "world": 2,
            "name": "Worship my Skill C",
            "text": "Defeat { Nuttos in Tower Defence.",
            "threshold": 80,
            "points": 7
        }),
        new TaskDailyBase(52, <TaskDailyModel>{
            "world": 2,
            "name": "Worship my Skill D",
            "text": "Defeat { Snowmen in Tower Defence.",
            "threshold": 60,
            "points": 8
        }),
        new TaskDailyBase(53, <TaskDailyModel>{
            "world": 2,
            "name": "Cogs, Crocs, Clocks!",
            "text": "Make { Cogs. You can make them in Quick-ref by the way!!",
            "threshold": 4,
            "points": 5
        }),
        new TaskDailyBase(54, <TaskDailyModel>{
            "world": 2,
            "name": "Star Spangled Bookworm",
            "text": "Checkout 'Star Player' Talent for any class, { times.",
            "threshold": 1,
            "points": 5
        }),
        new TaskDailyBase(55, <TaskDailyModel>{
            "world": 2,
            "name": "Begone, Skeleton!",
            "text": "Defeat { Xylobones in the Colosseum, summoned from the Skull Rock.",
            "threshold": 10,
            "points": 5
        }),
        new TaskDailyBase(56, <TaskDailyModel>{
            "world": 2,
            "name": "Wizard Boom Boom Pow",
            "text": "Defeat { of any monster in Tower Defence.",
            "threshold": 300,
            "points": 5
        }),
        new TaskDailyBase(57, <TaskDailyModel>{
            "world": 2,
            "name": "LMNOP Up in Here",
            "text": "Say 'LMNOP Gang' next to anyone whose name starts with L,M,N,O or P",
            "threshold": 1,
            "points": 5
        }),
        new TaskDailyBase(58, <TaskDailyModel>{
            "world": 2,
            "name": "Dying To Refine",
            "text": "Refine any salt. Yep, super painless, right?",
            "threshold": 1,
            "points": 7
        }),
        new TaskDailyBase(59, <TaskDailyModel>{
            "world": 2,
            "name": "But they're so Cute!",
            "text": "Defeat { Sheepies actively",
            "threshold": 69,
            "points": 5
        }),
        new TaskDailyBase(60, <TaskDailyModel>{
            "world": 2,
            "name": "You're So Hot!",
            "text": "Melt { Bloques actively. You know, like defeat them.",
            "threshold": 69,
            "points": 6
        }),
        new TaskDailyBase(61, <TaskDailyModel>{
            "world": 2,
            "name": "You broke my Glasses!",
            "text": "Defeat { Quenchies actively.",
            "threshold": 69,
            "points": 6
        }),
        new TaskDailyBase(62, <TaskDailyModel>{
            "world": 3,
            "name": "Cracked Crystals",
            "text": "Defeat { Crystal monster from any world.",
            "threshold": 1,
            "points": 4
        }),
        new TaskDailyBase(63, <TaskDailyModel>{
            "world": 3,
            "name": "Miniboss Masher",
            "text": "Defeat { Miniboss from any world.",
            "threshold": 1,
            "points": 6
        }),
        new TaskDailyBase(64, <TaskDailyModel>{
            "world": 4,
            "name": "Nope",
            "text": "You have enough daily stuff already. Go do the other world's daily task!",
            "threshold": 69420,
            "points": 6
        }),
        new TaskDailyBase(65, <TaskDailyModel>{
            "world": 4,
            "name": "Nuh uh",
            "text": "Seriously, you don't need more daily stuff to do. I wont let you.",
            "threshold": 69420,
            "points": 4
        }),
        new TaskDailyBase(66, <TaskDailyModel>{
            "world": 5,
            "name": "Nope",
            "text": "You have enough daily stuff already. Go do the other world's daily task!",
            "threshold": 69420,
            "points": 6
        }),
        new TaskDailyBase(67, <TaskDailyModel>{
            "world": 5,
            "name": "Nuh uh",
            "text": "Seriously, you don't need more daily stuff to do. I wont let you.",
            "threshold": 69420,
            "points": 4
        }),
        new TaskDailyBase(68, <TaskDailyModel>{
            "world": 6,
            "name": "Nope",
            "text": "You have enough daily stuff already. Go do the other world's daily task!",
            "threshold": 69420,
            "points": 6
        }),
        new TaskDailyBase(69, <TaskDailyModel>{
            "world": 6,
            "name": "Nuh uh",
            "text": "Seriously, you don't need more daily stuff to do. I wont let you.",
            "threshold": 69420,
            "points": 4
        })    
]
}
