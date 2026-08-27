import { TaskDescriptionModel } from '../model/taskDescriptionModel';

export class TaskDescriptionBase { constructor(public index: number, public data: TaskDescriptionModel) { } }



export const initTaskDescriptionRepo = () => {
    return [    
        new TaskDescriptionBase(0, <TaskDescriptionModel>{
            "name": "Faceless Deathmachine",
            "description": "Defeat a total of { monsters. Thats { }, all thanks to you!",
            "x1": "broken homes more widows sad children grieving families life insurance claims extra gravestones bitter memories steps to extinction lives cut short loot rolls",
            "x2": 5,
            "secondLine": "1 0 Was it worth it? All that bloodshed, all for nothi-- oh wow thats some cool loot!",
            "thresholds": [
                2000,
                10000,
                20000,
                100000,
                500000,
                2000000,
                6000000,
                12000000,
                25000000,
                50000000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(1, <TaskDescriptionModel>{
            "name": "Just One More Before Bed",
            "description": "Level up { times. This is shared between all characters, as is every other task!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "1 0 Be honest, you just kept playing in bed from your phone didn't you",
            "thresholds": [
                30,
                70,
                150,
                300,
                600,
                1200,
                2500,
                8000,
                15000,
                25000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(2, <TaskDescriptionModel>{
            "name": "Super Explosive Gameplay",
            "description": "Claim { hours of AFK gains.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "1 0 The waiiiiiiiting is the hardest parrrt. Well, and the everything else too.",
            "thresholds": [
                10,
                70,
                300,
                1000,
                2500,
                8000,
                20000,
                60000,
                140000,
                250000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(3, <TaskDescriptionModel>{
            "name": "Nakedknuckle Boxing",
            "description": "Defeat { }s with no weapon equipped. Must be done actively, ya knob!",
            "x1": "Bored Bean Slime Carrotman Gigafrog Poop Rat Nutto Amarok Baba Yaga Dr Defecaus",
            "x2": 5,
            "secondLine": "2 1 This quest really sounds like it'd be about something else, doesn't it.",
            "thresholds": [
                50,
                50,
                100,
                150,
                200,
                250,
                300,
                5,
                5,
                5
            ],
            "group": 0
        }),
        new TaskDescriptionBase(4, <TaskDescriptionModel>{
            "name": "Pack Mule Crafter",
            "description": "Craft { different Items. No using Storage Chest, leaving town, or dropping items!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "2 1 Imagine even thinking about possibly using the Storage Chest. Bah, preposterous!",
            "thresholds": [
                3,
                8,
                14,
                24,
                34,
                45,
                55,
                70,
                90,
                110
            ],
            "group": 0
        }),
        new TaskDescriptionBase(5, <TaskDescriptionModel>{
            "name": "Stamp Coolection",
            "description": "Upgrade your stamps a total of { times. Dont let them piggies steal 'em back!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "2 0 Wow that's a dope collection, you could impress people IRL with it I'm sure!",
            "thresholds": [
                15,
                40,
                150,
                300,
                500,
                800,
                1250,
                1800,
                3000,
                5000
            ],
            "group": 0
        }),
        new TaskDescriptionBase(6, <TaskDescriptionModel>{
            "name": "Such Rock Very Dog Wow",
            "description": "}",
            "x1": "Defeat Amarock without pooping your pants IRL out of fear! Defeat Amarock 5 times. That first one didn't count I wasn't looking! Defeat Amarock with Boxing Gloves equipped from the start of the fight. Defeat Amarok without taking ANY damage. Not a single hit, not even one! Defeat Amarok on your 1st, 2nd, 3rd, and 4th player, in that order! Defeat Amarok on Chaotic mode. Defeat Amarok on Chaotic mode, without equipping a weapon or helmet! Kill Amarok on Chaotic mode on 6 players. This must be done in order! Defeat Amarok on Nightmare. Heh, imagine having a nightmare about pixel art Defeat Amarok on Nightmare with no Talent Points Spent. Star Talents are fine.",
            "x2": 5,
            "secondLine": "2 1 The Wolf Golem says they were under strict command to steal the gem, but from who..?",
            "thresholds": [
                1,
                5,
                1,
                1,
                4,
                1,
                1,
                6,
                1,
                1
            ],
            "group": 0
        }),
        new TaskDescriptionBase(7, <TaskDescriptionModel>{
            "name": "Achievement Hunter",
            "description": "Complete { Blunder Hills achievements, accessed with that button in the top left!",
            "x1": "",
            "x2": 5,
            "secondLine": "2 0 Filler lol",
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 0
        }),
        new TaskDescriptionBase(8, <TaskDescriptionModel>{
            "name": "It's a me, Regularigi!",
            "description": "Defeat { Poops. Try to resist your urge to jump on them though...",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(9, <TaskDescriptionModel>{
            "name": "Sayin' yo to your bro",
            "description": "Say hi to Funguy. Like... literally say hi.",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(10, <TaskDescriptionModel>{
            "name": "Cant stop my Chop A",
            "description": "Chop { oak logs. Minigames will probably make this easier!",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                250,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(11, <TaskDescriptionModel>{
            "name": "Cant stop my Chop B",
            "description": "Chop { bleach logs. Minigames will probably make this easier!",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                200,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(12, <TaskDescriptionModel>{
            "name": "Cant stop my Chop C",
            "description": "Chop { jungle logs. Minigames will probably make this easier!",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(13, <TaskDescriptionModel>{
            "name": "Cant stop my Chop D",
            "description": "Chop { forest fibre logs. Minigames will probably make this easier!",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                100,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(14, <TaskDescriptionModel>{
            "name": "Cant stop my Chop E",
            "description": "Chop { toilet logs. You can find this tree somewhere smelly!",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                75,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(15, <TaskDescriptionModel>{
            "name": "Cant stop my Chop F",
            "description": "Chop { veiny logs. You can find this tree somewhere tree-y!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(16, <TaskDescriptionModel>{
            "name": "... so I started swingin A",
            "description": "Mine { copper ores.",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                200,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(17, <TaskDescriptionModel>{
            "name": "... so I started swingin B",
            "description": "Mine { iron ores.",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                125,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(18, <TaskDescriptionModel>{
            "name": "... so I started swingin C",
            "description": "Mine { gold ores.",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                80,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(19, <TaskDescriptionModel>{
            "name": "... so I started swingin D",
            "description": "Mine { platinum ores.",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(20, <TaskDescriptionModel>{
            "name": "Escapin' the 'laws",
            "description": "Save the Picnic Stowaway from having lunch with his Inlaws",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(21, <TaskDescriptionModel>{
            "name": "Spiketrap Strikeout",
            "description": "Get a score of at least 3 in the Spiketrap Surprise minigame.",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                3,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(22, <TaskDescriptionModel>{
            "name": "Lol get rekt rocco doggo",
            "description": "Say 'sit noob' over the destroyed rubble of a very big bad doggy",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(23, <TaskDescriptionModel>{
            "name": "Oh no, not mikey!",
            "description": "Sell one of your boss keys to the tiki vendor in the Forest Villa town.",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(24, <TaskDescriptionModel>{
            "name": "Baboon Yoda",
            "description": "Gaze upon Bolby Yoga... or is it Baba Yo Gabba Gabba? Just go see the House Boss",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(25, <TaskDescriptionModel>{
            "name": "Pranking the prankster",
            "description": "Drop a green leaf on Stiltzcho.",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(26, <TaskDescriptionModel>{
            "name": "No Purchase Necessary",
            "description": "Wear a Gem Shop hat. Or say in chat 'Gimme a free pass Lava or Ill rate 1 star'.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(27, <TaskDescriptionModel>{
            "name": "Here Friend!",
            "description": "Send a bonus to a friend! Easily done through the Friends Tab in the Codex!",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(28, <TaskDescriptionModel>{
            "name": "Best Friend Forever!",
            "description": "Add someone to your friends list! Make sure to enable '2x tap' in the Options!",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(29, <TaskDescriptionModel>{
            "name": "Look son, a legend!",
            "description": "Double tap on a player who is over Lv. 50! Make sure to enable '2x tap' in the Options!",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(30, <TaskDescriptionModel>{
            "name": "Statue Simp",
            "description": "Deposit a statue because I told you to, you simp! lol... whats a simp btw?",
            "x1": "Blank420q",
            "x2": 2,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(31, <TaskDescriptionModel>{
            "name": "Forge Foreman Grillin",
            "description": "Grill some raw iron into a sizzlin stack of 25 Iron Bars! Juicy!",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(32, <TaskDescriptionModel>{
            "name": "The sun burns my eyes!",
            "description": "Craft 5 Farmer Brims.",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                5,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(33, <TaskDescriptionModel>{
            "name": "The grass ticles my feet!",
            "description": "Craft 1 Flip Flops.",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(34, <TaskDescriptionModel>{
            "name": "The thorns cut my ankle!",
            "description": "Craft 3 Torn Jeans. Hopefully it isnt their right ankle being scraped...",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                3,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(35, <TaskDescriptionModel>{
            "name": "The wind chills my body!",
            "description": "Craft 4 Orange Tee's, better make them Extra Large too.",
            "x1": "Blank420q",
            "x2": 3,
            "secondLine": "0",
            "thresholds": [
                4,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 0
        }),
        new TaskDescriptionBase(36, <TaskDescriptionModel>{
            "name": "Road to Max Damage",
            "description": "Deal { damage in a single attack. Crit damage counts!",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 The most damage you've ever done in one hit is {!",
            "thresholds": [
                600,
                2000,
                6000,
                25000,
                50000,
                100000,
                200000,
                400000,
                750000,
                999999
            ],
            "group": 1
        }),
        new TaskDescriptionBase(37, <TaskDescriptionModel>{
            "name": "Investing in... bubbles?",
            "description": "Reach a total level of { across all your Alchemy Bubbles. No, vials don't count.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 Ahahahaha, it's a giraffe!!!",
            "thresholds": [
                15,
                60,
                130,
                300,
                650,
                1200,
                2700,
                5000,
                10000,
                16000
            ],
            "group": 1
        }),
        new TaskDescriptionBase(38, <TaskDescriptionModel>{
            "name": "Avast, Bankruptcy Ho!",
            "description": "Buy a total of { Golden Dubloons. Ye can do this across multiple days, arrgh!",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 Ye thinks ye plundered the store, but ye got plundered by thar store arrgagagaga!",
            "thresholds": [
                5,
                20,
                75,
                200,
                700,
                2200,
                6000,
                10000,
                25000,
                100000
            ],
            "group": 1
        }),
        new TaskDescriptionBase(39, <TaskDescriptionModel>{
            "name": "Maximum Efficiency",
            "description": "Have at least } Skill efficiency in { different skills across your account.",
            "x1": "500 1500 3000 5000 10000 25000 50000 250000 1000000 5000000 10000000",
            "x2": 11,
            "secondLine": "2 1 YouresoefficientIbetspacebars wouldbeunnecessaryforyou!",
            "thresholds": [
                2,
                2,
                3,
                3,
                4,
                4,
                5,
                5,
                6,
                6
            ],
            "group": 1
        }),
        new TaskDescriptionBase(40, <TaskDescriptionModel>{
            "name": "No Time to Brews!",
            "description": "Have the speed of your 4 Bubble Cauldrons add up to at least {/hr.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 So much speed... and yet so few bubbles left to unlock haha!",
            "thresholds": [
                30,
                100,
                225,
                400,
                800,
                1500,
                6000,
                12000,
                50000,
                150000
            ],
            "group": 1
        }),
        new TaskDescriptionBase(41, <TaskDescriptionModel>{
            "name": "The Unstoppable USPS",
            "description": "Complete a total of { Post Office Orders across all companies.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Congrats! Postboy Pablob has decided to promote you! But who cares, that doesn't affect gameplay.",
            "thresholds": [
                10,
                25,
                50,
                75,
                110,
                180,
                275,
                500,
                750,
                1111
            ],
            "group": 1
        }),
        new TaskDescriptionBase(42, <TaskDescriptionModel>{
            "name": "Twilight Tombstone",
            "description": "}",
            "x1": "Defeat Efaunt without playing his ribs like a xylophone, tempting as it may be Defeat Efaunt 5 times... no, 7 times. Defeat Efaunt without a Helmet and Shirt. Defeat Efaunt in under 2 minutes Defeat Efaunt on 6 players, in order starting with the 1st. Defeat all arms of Chaotic Efaunt Defeat Chaotic Efaunt without taking any damage Defeat Nightmare Efaunt Defeat Nightmare Efaunt in less than 120 seconds Defeat Nightmare Efaunt with no helmet or weapon.",
            "x2": 10,
            "secondLine": "2 1 The elephant shakes his head, saying he was just doing as 'the big one' instructed.",
            "thresholds": [
                1,
                7,
                1,
                1,
                6,
                1,
                1,
                1,
                1,
                1
            ],
            "group": 1
        }),
        new TaskDescriptionBase(43, <TaskDescriptionModel>{
            "name": "Achievement Cowboy",
            "description": "Complete { Yum-Yum Desert achieves, accessed with that button in the top left!",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Filler haha",
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 1
        }),
        new TaskDescriptionBase(44, <TaskDescriptionModel>{
            "name": "Fishin for Fishies A",
            "description": "Reel in { Goldfish. No, theyre not smiling back, why do u ask?",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(45, <TaskDescriptionModel>{
            "name": "Fishin for Fishies B",
            "description": "Reel in { Hermit Cans. Mhmmmm, oily!",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                80,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(46, <TaskDescriptionModel>{
            "name": "Fishin for Fishies C",
            "description": "Reel in { Jellyfish. Don't use their tentacles as shoelaces!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(47, <TaskDescriptionModel>{
            "name": "Fishin for Fishies D",
            "description": "Reel in { Bloaches. Go on then, no use reading any longer!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                20,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(48, <TaskDescriptionModel>{
            "name": "Doing the Dev's Job A",
            "description": "Catch { bugs, specifically Flies.",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                200,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(49, <TaskDescriptionModel>{
            "name": "Doing the Dev's Job B",
            "description": "Catch { bugs, specifically Butterflies.",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(50, <TaskDescriptionModel>{
            "name": "Doing the Dev's Job C",
            "description": "Catch { bugs, specifically Cereal.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                100,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(51, <TaskDescriptionModel>{
            "name": "Doing the Dev's Job D",
            "description": "Catch { bugs, specifically Fruitflies.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                50,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(52, <TaskDescriptionModel>{
            "name": "Obol, More like Garbo!",
            "description": "Turn { Obols into fragments.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                2,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(53, <TaskDescriptionModel>{
            "name": "Well Yes, but Actually No",
            "description": "Say 'Those would be cool crusade bosses' at the Sands of Time",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(54, <TaskDescriptionModel>{
            "name": "Lol Gottem!",
            "description": "Get hit by the desert boss's most deadly attack",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(55, <TaskDescriptionModel>{
            "name": "Into the Mix You Go!",
            "description": "Drop Bobjoepickle into the Cauldron. Good luck!",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(56, <TaskDescriptionModel>{
            "name": "Lift with your Back!",
            "description": "Pick up { Items. Also, don't lift with your back IRL, only in game!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                300,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(57, <TaskDescriptionModel>{
            "name": "Take a Breather",
            "description": "No Daily Task today, have a rest day!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(58, <TaskDescriptionModel>{
            "name": "Pie is Better!",
            "description": "Defeat { Crabcakes actively.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(59, <TaskDescriptionModel>{
            "name": "I am the High Tide",
            "description": "Defeat { Sandcastles actively.",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(60, <TaskDescriptionModel>{
            "name": "Boppin' Spuds",
            "description": "Defeat { Mashed Potatos actively.",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 1
        }),
        new TaskDescriptionBase(61, <TaskDescriptionModel>{
            "name": "Why so Salty?",
            "description": "Refine a total of { Salts of any type.",
            "x1": "Blank420q",
            "x2": 15,
            "secondLine": "1 0 As long as you remember to throw it over your left shoulder you'll be fine.",
            "thresholds": [
                25,
                150,
                600,
                2500,
                7000,
                25000,
                100000,
                200000,
                750000,
                2000000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(62, <TaskDescriptionModel>{
            "name": "Poof, Cogone!",
            "description": "Trash a total of { Cogs. Er, I mean crocs... no, I did mean cogs.",
            "x1": "Blank420q",
            "x2": 15,
            "secondLine": "1 0 The cogs are gone! At least all the ones you trashed. The rest are still there.",
            "thresholds": [
                10,
                40,
                120,
                250,
                500,
                1000,
                1650,
                2500,
                4500,
                8000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(63, <TaskDescriptionModel>{
            "name": "My Shrines, m'lord.",
            "description": "In a single map, have the total lv of all shrines be at least {",
            "x1": "Blank420q",
            "x2": 15,
            "secondLine": "1 1 My shrines aren't even half the LV of yours! Please, go teach mine how to be better.",
            "thresholds": [
                4,
                12,
                24,
                35,
                48,
                70,
                86,
                100,
                120,
                150
            ],
            "group": 2
        }),
        new TaskDescriptionBase(64, <TaskDescriptionModel>{
            "name": "Printer go Brrrr",
            "description": "Print a total of { resources. If only you could sample gems...",
            "x1": "Blank420q",
            "x2": 15,
            "secondLine": "2 0 And brrr it went, all through the night.",
            "thresholds": [
                5000,
                25000,
                100000,
                300000,
                1000000,
                2000000,
                5000000,
                15000000,
                40000000,
                100000000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(65, <TaskDescriptionModel>{
            "name": "The True TD Wizard",
            "description": "Have your 'Best Waves' in Worship add up to at least {",
            "x1": "Blank420q",
            "x2": 15,
            "secondLine": "2 0 Congratulations!!! What, what are you looking at? I was talking to the wizards...",
            "thresholds": [
                25,
                40,
                70,
                100,
                130,
                170,
                220,
                280,
                370,
                500
            ],
            "group": 2
        }),
        new TaskDescriptionBase(66, <TaskDescriptionModel>{
            "name": "Come 'ere Critters!",
            "description": "Collect a total of { Traps. +2% shiny chance each time you complete this!",
            "x1": "Blank420q",
            "x2": 15,
            "secondLine": "2 0 Remember when you naively placed all those 10 minute traps? Haha good times.",
            "thresholds": [
                10,
                50,
                200,
                500,
                1200,
                2000,
                4000,
                8000,
                15000,
                30000
            ],
            "group": 2
        }),
        new TaskDescriptionBase(67, <TaskDescriptionModel>{
            "name": "Chill Out Big Boy!",
            "description": "}",
            "x1": "Defeat Chizoar without making a pun about how 'cool' they are. Defeat Chizoar 5 times. Like, for real this time, just 5. Defeat Chizoar without a helmet, shirt, or pants. Defeat Chizoar before he spawns ice orbs a 2nd time. Defeat Chizoar on 8 players, in order starting with the 1st. Defeat Chaotic Chizoar Defeat Chaotic Chizoar without taking any damage Defeat Nightmare Chizoar Defeat Nightmare Chizoar before he spawns ice orbs a 3rd time. Defeat Nightmare Chizoar on 4 players, in order starting from the 1st.",
            "x2": 17,
            "secondLine": "2 1 The cloaked figure crumbles, revealing it was posessed by a greater power",
            "thresholds": [
                1,
                5,
                1,
                1,
                8,
                1,
                1,
                1,
                1,
                4
            ],
            "group": 2
        }),
        new TaskDescriptionBase(68, <TaskDescriptionModel>{
            "name": "Achievement Inuit",
            "description": "Complete { Frostbite Tundra achieves, accessed with that button in the top left!",
            "x1": "Blank420q",
            "x2": 15,
            "secondLine": "2 0 There snow better feeling than an ice fully completed achievement list!",
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 2
        }),
        new TaskDescriptionBase(69, <TaskDescriptionModel>{
            "name": "Critter Collector A",
            "description": "Collect { Froge from a trap. Just don't let it hop away!",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(70, <TaskDescriptionModel>{
            "name": "Critter Collector B",
            "description": "Collect { scorpie trap. Just don't let it sting you in 'that' area!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(71, <TaskDescriptionModel>{
            "name": "Critter Collector C",
            "description": "Collect { Mousey from a trap. Just don't let it gross you out!",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(72, <TaskDescriptionModel>{
            "name": "Critter Collector D",
            "description": "Collect { Pingy from a trap. Just don't let it ping you in discord!",
            "x1": "Blank420q",
            "x2": 7,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(73, <TaskDescriptionModel>{
            "name": "Worship my Skill A",
            "description": "Defeat { Glublins in Tower Defence. Good, they're ugly anyway!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                150,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(74, <TaskDescriptionModel>{
            "name": "Worship my Skill B",
            "description": "Defeat { Moonmoons in Tower Defence.",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                100,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(75, <TaskDescriptionModel>{
            "name": "Worship my Skill C",
            "description": "Defeat { Nuttos in Tower Defence.",
            "x1": "Blank420q",
            "x2": 7,
            "secondLine": "0",
            "thresholds": [
                80,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(76, <TaskDescriptionModel>{
            "name": "Worship my Skill D",
            "description": "Defeat { Snowmen in Tower Defence.",
            "x1": "Blank420q",
            "x2": 8,
            "secondLine": "0",
            "thresholds": [
                60,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(77, <TaskDescriptionModel>{
            "name": "Cogs, Crocs, Clocks!",
            "description": "Make { Cogs. You can make them in Quick-ref by the way!!",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                4,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(78, <TaskDescriptionModel>{
            "name": "Star Spangled Bookworm",
            "description": "Checkout 'Star Player' Talent for any class, { times.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(79, <TaskDescriptionModel>{
            "name": "Begone, Skeleton!",
            "description": "Defeat { Xylobones in the Colosseum, summoned from the Skull Rock.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                10,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(80, <TaskDescriptionModel>{
            "name": "Wizard Boom Boom Pow",
            "description": "Defeat { of any monster in Tower Defence.",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                300,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(81, <TaskDescriptionModel>{
            "name": "LMNOP Up in Here",
            "description": "Say 'LMNOP Gang' next to anyone whose name starts with L,M,N,O or P",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(82, <TaskDescriptionModel>{
            "name": "Dying To Refine",
            "description": "Refine any salt. Yep, super painless, right?",
            "x1": "Blank420q",
            "x2": 7,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(83, <TaskDescriptionModel>{
            "name": "But they're so Cute!",
            "description": "Defeat { Sheepies actively",
            "x1": "Blank420q",
            "x2": 5,
            "secondLine": "0",
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(84, <TaskDescriptionModel>{
            "name": "You're So Hot!",
            "description": "Melt { Bloques actively. You know, like defeat them.",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(85, <TaskDescriptionModel>{
            "name": "You broke my Glasses!",
            "description": "Defeat { Quenchies actively.",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                69,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 2
        }),
        new TaskDescriptionBase(86, <TaskDescriptionModel>{
            "name": "Firing Up Le Grill",
            "description": "Have { Fire when finishing a recipe in a kitchen.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 1 I may be called LavaFlame2, but you're more Fiery than me!",
            "thresholds": [
                200,
                1000,
                6000,
                40000,
                200000,
                1000000,
                6000000,
                50000000,
                200000000,
                1750000000
            ],
            "group": 3
        }),
        new TaskDescriptionBase(87, <TaskDescriptionModel>{
            "name": "Dishin' Out Some Meals",
            "description": "Upgrade Meal } to Lv. { within the Dinner Menu!",
            "x1": "Turkey a la Thank Salad Garlic Bread Cabbage Sawdust Bunt Cake Mutton Massive Fig Giant Tomato BillJackPepper",
            "x2": 10,
            "secondLine": "1 1 All that meal prep and it's still RAW! PATHETIC!",
            "thresholds": [
                2,
                5,
                7,
                10,
                14,
                17,
                20,
                23,
                27,
                30
            ],
            "group": 3
        }),
        new TaskDescriptionBase(88, <TaskDescriptionModel>{
            "name": "Cracking Eggs",
            "description": "Breed a } Mob { times.",
            "x1": "Squirrel Piggo Mallay Wild Boar Mecho Mouse Choccie Cool Bird Chippy Panda Hedgehog",
            "x2": 10,
            "secondLine": "1 1 I tell u hwat that right thers quite the animal farm ya got pardner!",
            "thresholds": [
                5,
                10,
                30,
                50,
                100,
                150,
                200,
                400,
                600,
                1500
            ],
            "group": 3
        }),
        new TaskDescriptionBase(89, <TaskDescriptionModel>{
            "name": "Mob Bullet Bursting",
            "description": "Deal { dmg in a Mob Battle within a 5sec timeframe.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 1 Wow that was a KILLER team you used just now!",
            "thresholds": [
                200,
                1250,
                4000,
                15000,
                80000,
                400000,
                2500000,
                10000000,
                75000000,
                300000000
            ],
            "group": 3
        }),
        new TaskDescriptionBase(90, <TaskDescriptionModel>{
            "name": "Light 'em Up Up Up",
            "description": "Light up { lab features at the same time. Bonuses and jewels both count!",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 IM ON FIIIIIIIREEE!!!!",
            "thresholds": [
                4,
                8,
                12,
                16,
                21,
                26,
                32,
                35,
                37,
                42
            ],
            "group": 3
        }),
        new TaskDescriptionBase(91, <TaskDescriptionModel>{
            "name": "Consolidating Chips",
            "description": "Equip { chips across all players in the Lab. Gonna need some lab levels for this",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 So many chips, so little space...",
            "thresholds": [
                4,
                9,
                15,
                20,
                26,
                32,
                40,
                50,
                60,
                70
            ],
            "group": 3
        }),
        new TaskDescriptionBase(92, <TaskDescriptionModel>{
            "name": "Begone Troll!",
            "description": "}",
            "x1": "Defeat the Massive Troll. He's the one who trolled you a while back... Succeed at 20 of the Troll's mindgames, aka when he lets you hit him Defeat the Massive Troll without failing a single Mindgame. He heals when you fail one. Defeat the Troll on 5 players, in order, starting with the 1st Kill the Chaotic Massive Troll, or CMT for short, or Chaotical Massiveie Trolle for long Kill Chaotic Massive Troll on 6 players, starting with the 1st. Kill Chaotic Massive Troll within the first 10 mindgames Defeat the Nightmare Massive Troll, or Nightmare Massive T for short Defeat Nightmare Troll on 10 players, in order from the 1st Defeat Nightmare Troll within 5 mindgames, equipping the red boxing gloves",
            "x2": 10,
            "secondLine": "2 1 The troll obviously isn't dying despite insisting he is... very suspicious...",
            "thresholds": [
                1,
                20,
                1,
                5,
                1,
                6,
                1,
                1,
                10,
                1
            ],
            "group": 3
        }),
        new TaskDescriptionBase(93, <TaskDescriptionModel>{
            "name": "Achievement Astronaut",
            "description": "Complete { Hyperion Nebula achieves, accessed with that button in the top left!",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Filler haha",
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 3
        }),
        new TaskDescriptionBase(94, <TaskDescriptionModel>{
            "name": "Cracked Crystals",
            "description": "Defeat { Crystal monster from any world.",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 3
        }),
        new TaskDescriptionBase(95, <TaskDescriptionModel>{
            "name": "Miniboss Masher",
            "description": "Defeat { Miniboss from any world.",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                1,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 3
        }),
        new TaskDescriptionBase(96, <TaskDescriptionModel>{
            "name": "Sailin' Round Town",
            "description": "Travel a total of {m in sailing.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 Now do you understand, that the singular piece isn't fake???",
            "thresholds": [
                100,
                1000,
                5000,
                50000,
                500000,
                2500000,
                20000000,
                100000000,
                400000000,
                2000000000
            ],
            "group": 4
        }),
        new TaskDescriptionBase(97, <TaskDescriptionModel>{
            "name": "Decked out Decks",
            "description": "Upgrade your boats { times. In other words, the Lv of all your boats combined.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 Thems some fiiiine lookin' boats! I guess you really are the captian now!",
            "thresholds": [
                20,
                160,
                360,
                640,
                1000,
                1440,
                2000,
                2750,
                3600,
                5000
            ],
            "group": 4
        }),
        new TaskDescriptionBase(98, <TaskDescriptionModel>{
            "name": "Divinilicious Licks",
            "description": "Have the total Divinity LV of all your characters add up to {",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 If Idleoneers could draw, they'd draw their gods in their image.",
            "thresholds": [
                25,
                60,
                100,
                150,
                225,
                300,
                450,
                600,
                750,
                900
            ],
            "group": 4
        }),
        new TaskDescriptionBase(99, <TaskDescriptionModel>{
            "name": "Truly Riveting Gaming",
            "description": "Pick a total of { plants in gaming.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Wow! You should go wishlist IdleOn Gardening Deluxe, my next spinoff game! Haha jk, unless...?",
            "thresholds": [
                25,
                100,
                200,
                500,
                2000,
                7500,
                15000,
                25000,
                75000,
                200000
            ],
            "group": 4
        }),
        new TaskDescriptionBase(100, <TaskDescriptionModel>{
            "name": "Now I Aint Sayin You A...",
            "description": "Get A Gold Nugget Multi of at least {x.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 You're quite the Digger mate! But u don't hang 'round no broken spade...",
            "thresholds": [
                10,
                100,
                500,
                2500,
                10000,
                25000,
                50000,
                100000,
                200000,
                999999
            ],
            "group": 4
        }),
        new TaskDescriptionBase(101, <TaskDescriptionModel>{
            "name": "Slab of Legend",
            "description": "Find a total of { items in the Slab.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 You found EVERYTHING! Well, everything until I add more hehe!",
            "thresholds": [
                500,
                600,
                700,
                800,
                900,
                1000,
                1100,
                1200,
                1300,
                1405
            ],
            "group": 4
        }),
        new TaskDescriptionBase(102, <TaskDescriptionModel>{
            "name": "Cracking The Kruk!",
            "description": "}",
            "x1": "Defeat the evil KattleKruk Divinity from within his Volcano Defeat Kattlekruk without letting moles heal him more than 5 times Defeat Kattlekruk on 6 players, in order, starting with the 1st Kill Chaotic Kattlekruk. Kill Chaotic Kattlekruk without letting moles heal more than 3 times. Defeat Chaotic Kattlekruk within 30 seconds of entering. Defeat Chaotic Kattlekruk on 7 players, in order from the 1st Defeat Nightmare Kattlekruk, the scariest boss of all time. Defeat Nightmare Kattlekruk before he heals even once from moles Defeat Nightmare Kattlekruk on 10 players, in order from the 1st",
            "x2": 10,
            "secondLine": "2 1 Kattlekruk's demeanor gives you the feeling there are powers greater than the Gods",
            "thresholds": [
                1,
                1,
                6,
                1,
                1,
                1,
                7,
                1,
                1,
                10
            ],
            "group": 4
        }),
        new TaskDescriptionBase(103, <TaskDescriptionModel>{
            "name": "Achievement Promethean",
            "description": "Complete { Smolderin Plateau achieves, accessed with that button in the top left!",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Filler haha",
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 4
        }),
        new TaskDescriptionBase(104, <TaskDescriptionModel>{
            "name": "Nope",
            "description": "You have enough daily stuff already. Go do the other world's daily task!",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 4
        }),
        new TaskDescriptionBase(105, <TaskDescriptionModel>{
            "name": "Nuh uh",
            "description": "Seriously, you don't need more daily stuff to do. I wont let you.",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 4
        }),
        new TaskDescriptionBase(106, <TaskDescriptionModel>{
            "name": "Crop Numbah",
            "description": "Have a total of { digits across all crops owned, so 813 apples is +3 digits",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Thats a LOT of crops... yea best I can give is 4 magic beans.",
            "thresholds": [
                30,
                60,
                120,
                180,
                250,
                350,
                500,
                750,
                1000,
                1400
            ],
            "group": 5
        }),
        new TaskDescriptionBase(107, <TaskDescriptionModel>{
            "name": "OG, Oh Geez",
            "description": "Overgrow your crops a total of { times.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 Oh Geez... you lost so much gains by waiting for 1024x all those times!",
            "thresholds": [
                100,
                300,
                1000,
                2500,
                5000,
                10000,
                25000,
                50000,
                100000,
                250000
            ],
            "group": 5
        }),
        new TaskDescriptionBase(108, <TaskDescriptionModel>{
            "name": "Peak Sneak",
            "description": "Have at least one Ninja Twin with a Sneaking LV of {",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Woah impressive, when did you finish this? I didn't even notice...",
            "thresholds": [
                20,
                30,
                50,
                75,
                100,
                120,
                140,
                160,
                180,
                210
            ],
            "group": 5
        }),
        new TaskDescriptionBase(109, <TaskDescriptionModel>{
            "name": "Gold's Charm",
            "description": "Have the total +LV of all your best Gold Charms in Sneaking add up to {",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 All those LVs and you still want more, when will it be enough?",
            "thresholds": [
                20,
                50,
                100,
                150,
                200,
                250,
                300,
                350,
                400,
                500
            ],
            "group": 5
        }),
        new TaskDescriptionBase(110, <TaskDescriptionModel>{
            "name": "Essential Digits",
            "description": "Have a total of { digits across all essence owned within Summoning.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 Essentially speaking, you have a lot of unspent essence.",
            "thresholds": [
                4,
                10,
                15,
                20,
                30,
                45,
                60,
                80,
                100,
                125
            ],
            "group": 5
        }),
        new TaskDescriptionBase(111, <TaskDescriptionModel>{
            "name": "I'll Take It",
            "description": "Find { items while sneaking around.",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "1 0 You stole all those items. Hope you're proud... oh you are? Well good!",
            "thresholds": [
                10,
                25,
                100,
                250,
                500,
                1000,
                2000,
                3500,
                7500,
                15000
            ],
            "group": 5
        }),
        new TaskDescriptionBase(112, <TaskDescriptionModel>{
            "name": "Pillaging The Emperor!",
            "description": "}",
            "x1": "Defeat the Emperor on his own sacred Castle Grounds Reach Showdown 3 by defeating the Emperor twice Defeat the Emperor on 3 players, in order, starting with the 1st Reach Showdown 5 by defeating the Emperor twice. Reach Showdown 10 by defeating the Emperor nine times. Reach Showdown 15 by defeating the Emperor fourteen times. Reach Showdown 21 by defeating the Emperor twenty times Reach Showdown 50 by defeating the Emperor fourty nine times Reach Showdown 75 by defeating the Emperor seventy four times Reach Showdown 100 by defeating the Emperor ninety nine times",
            "x2": 10,
            "secondLine": "2 1 Kattlekruk's demeanor gives you the feeling there are powers greater than the Gods",
            "thresholds": [
                1,
                1,
                3,
                1,
                1,
                1,
                1,
                1,
                1,
                1
            ],
            "group": 5
        }),
        new TaskDescriptionBase(113, <TaskDescriptionModel>{
            "name": "Achievement Theist",
            "description": "Complete { Spirited Valley achieves, accessed with that button in the top left!",
            "x1": "Blank420q",
            "x2": 10,
            "secondLine": "2 0 Filler haha",
            "thresholds": [
                5,
                10,
                15,
                20,
                25,
                30,
                40,
                50,
                60,
                70
            ],
            "group": 5
        }),
        new TaskDescriptionBase(114, <TaskDescriptionModel>{
            "name": "Nope",
            "description": "You have enough daily stuff already. Go do the other world's daily task!",
            "x1": "Blank420q",
            "x2": 6,
            "secondLine": "0",
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 5
        }),
        new TaskDescriptionBase(115, <TaskDescriptionModel>{
            "name": "Nuh uh",
            "description": "Seriously, you don't need more daily stuff to do. I wont let you.",
            "x1": "Blank420q",
            "x2": 4,
            "secondLine": "0",
            "thresholds": [
                69420,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined,
                undefined
            ],
            "group": 5
        })    
]
}
