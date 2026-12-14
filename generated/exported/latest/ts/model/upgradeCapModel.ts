import { CapRuleModel } from './capRuleModel';
import { CappedCallModel } from './cappedCallModel';

export interface UpgradeCapModel {
    bound: "min" | "max",
    cap: number,
    rule: CapRuleModel,
    calls: CappedCallModel[],
    others: CappedCallModel[]
}
