export interface MenagerieJellyModel {
    number: number,
    colour: string,
    words: string,
    unlock: number,
    rank: number,
    boxLabel?: string,
    boxOutputs?: string[][],
    rereadDivisor?: number,
    rereadSpread?: number,
    rereadMost?: number,
    rereadPower?: number,
    rereadTries?: number[]
}
