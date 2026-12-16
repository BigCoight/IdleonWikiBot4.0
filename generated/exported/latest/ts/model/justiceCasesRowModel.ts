import { GameText } from './gameText';
import { JusticeAppearanceModel } from './justiceAppearanceModel';
import { JusticeChangeModel } from './justiceChangeModel';
import { JusticeTestModel } from './justiceTestModel';

export interface JusticeCasesRowModel {
    index: number,
    npcIndex: number,
    text: GameText,
    approveEffects: string,
    rejectEffects: string,
    scaledCurrencies: string,
    approveCheck: string,
    npc?: string,
    appears?: JusticeAppearanceModel[],
    redrawn?: JusticeTestModel[][],
    changes?: JusticeChangeModel[]
}
