import { GuildBonusScreenModel } from '../model/guildBonusScreenModel';

export class GuildBonusScreenBase { constructor(public index: number, public data: GuildBonusScreenModel) { } }



export const initGuildBonusScreenRepo = () => {
    return [    
        new GuildBonusScreenBase(0, <GuildBonusScreenModel>{
            "index": 0,
            "continued": "...Storage Chest every week.",
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(1, <GuildBonusScreenModel>{
            "index": 1,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(2, <GuildBonusScreenModel>{
            "index": 2,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(3, <GuildBonusScreenModel>{
            "index": 3,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(4, <GuildBonusScreenModel>{
            "index": 4,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(5, <GuildBonusScreenModel>{
            "index": 5,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(6, <GuildBonusScreenModel>{
            "index": 6,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(7, <GuildBonusScreenModel>{
            "index": 7,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(8, <GuildBonusScreenModel>{
            "index": 8,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(9, <GuildBonusScreenModel>{
            "index": 9,
            "continued": "...Upgrading this DECREASES the bonus % GP, but raises the Cap",
            "inverseOf": 100,
            "membersFrom": 10
        }),
        new GuildBonusScreenBase(10, <GuildBonusScreenModel>{
            "index": 10,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(11, <GuildBonusScreenModel>{
            "index": 11,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(12, <GuildBonusScreenModel>{
            "index": 12,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(13, <GuildBonusScreenModel>{
            "index": 13,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(14, <GuildBonusScreenModel>{
            "index": 14,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(15, <GuildBonusScreenModel>{
            "index": 15,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(16, <GuildBonusScreenModel>{
            "index": 16,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        }),
        new GuildBonusScreenBase(17, <GuildBonusScreenModel>{
            "index": 17,
            "continued": undefined,
            "inverseOf": undefined,
            "membersFrom": undefined
        })    
]
}
