export interface LeaderboardHistoryModel {
    board: string,
    kind: string,
    index: number,
    day: number,
    place: number,
    name: string,
    score: number,
    petPower?: number,
    pets?: string[],
    taken: string
}
