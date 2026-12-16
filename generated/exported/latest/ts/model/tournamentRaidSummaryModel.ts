import { TournamentRaidModel } from './tournamentRaidModel';

export interface TournamentRaidSummaryModel {
    raids: TournamentRaidModel[],
    date?: string
}
