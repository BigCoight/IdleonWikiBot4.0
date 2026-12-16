import { JusticeAppearanceModel } from './justiceAppearanceModel';
import { JusticeChangeModel } from './justiceChangeModel';
import { JusticeTestModel } from './justiceTestModel';

export interface JusticeVerdictModel {
    index: number,
    appears?: JusticeAppearanceModel[],
    redrawn?: JusticeTestModel[][],
    changes?: JusticeChangeModel[]
}
