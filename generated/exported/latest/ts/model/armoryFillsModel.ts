import { ArmoryOutpostingModel } from './armoryOutpostingModel';
import { ArmoryRankExpRowsModel } from './armoryRankExpRowsModel';
import { ArmoryRankLineModel } from './armoryRankLineModel';
import { ArmoryUnitsModel } from './armoryUnitsModel';

export interface ArmoryFillsModel {
    rows: number[],
    ranges: number[][],
    units: ArmoryUnitsModel,
    outposting: ArmoryOutpostingModel,
    rankLine: ArmoryRankLineModel,
    rankExpRows: ArmoryRankExpRowsModel,
    rateUnits: number[],
    unitRows: Record<string, number>,
    peacetimeRate: number,
    peacetimeDivisor: number,
    workerBase: number,
    guardBase: number,
    militiaBase: number,
    militiaRow: number,
    supportBase: number,
    supportRow: number,
    savageBase: number,
    savageRow: number,
    purifyBase: number,
    gradeBonus: number,
    parchmentRow: number,
    parchmentChance: number,
    surplusRow: number,
    recycleCap: number,
    marbleBase: number,
    marbleGrowth: number
}
