import { MarkVerdictEnum } from '../enum/markVerdictEnum';

export interface TextMarkReadingModel {
    mark: string,
    verdict: MarkVerdictEnum,
    value: string,
    source?: string,
    occurrence?: number,
    covers?: number
}
