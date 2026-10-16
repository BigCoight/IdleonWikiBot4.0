export interface TournamentSeasonModel {
    season: number,
    end: string,
    start?: string,
    firstDay: number,
    lastDay: number,
    divisionPoints: number[]
}
