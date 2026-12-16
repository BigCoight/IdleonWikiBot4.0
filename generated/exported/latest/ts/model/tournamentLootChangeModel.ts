import { TournamentLootShareModel } from './tournamentLootShareModel';

export interface TournamentLootChangeModel {
    difficulty: string,
    date?: string,
    loot: TournamentLootShareModel[]
}
