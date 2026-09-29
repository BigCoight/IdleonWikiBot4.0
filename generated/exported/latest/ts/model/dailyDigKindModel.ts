import { DailyDigDropModel } from './dailyDigDropModel';

export interface DailyDigKindModel {
    kind: number,
    kindField: number,
    drops?: DailyDigDropModel[],
    raises?: Record<string, string>
}
