import { LeaderboardPetModel } from './leaderboardPetModel';

export interface LeaderboardPlaceModel {
    board: string,
    boardName: string,
    slot: string,
    day: number,
    place: number,
    name: string,
    score: number,
    petPower?: number,
    pets: LeaderboardPetModel[]
}
