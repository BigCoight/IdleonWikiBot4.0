import { MarkVerdictEnum } from '../enum/markVerdictEnum';

export interface MarkReadingModel {
    mark: string,
    verdict: MarkVerdictEnum,
    value: string,
    source?: string,
    occurrence?: number,
    covers?: number
}
