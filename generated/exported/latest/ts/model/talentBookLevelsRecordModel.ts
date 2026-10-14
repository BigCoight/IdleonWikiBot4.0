import { BookLeastModel } from './bookLeastModel';
import { BookMostModel } from './bookMostModel';
import { WinnerMultipliersModel } from './winnerMultipliersModel';

export interface TalentBookLevelsRecordModel {
    least: BookLeastModel,
    most: BookMostModel,
    winner: WinnerMultipliersModel
}
