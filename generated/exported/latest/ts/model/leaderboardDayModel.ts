import { LeaderboardStandingModel } from './leaderboardStandingModel';

export interface LeaderboardDayModel {
    board: string,
    boardName: string,
    slot: string,
    day: number,
    first?: LeaderboardStandingModel,
    second?: LeaderboardStandingModel,
    third?: LeaderboardStandingModel
}
