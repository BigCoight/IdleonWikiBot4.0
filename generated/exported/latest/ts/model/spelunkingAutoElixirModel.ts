import { AutoElixirWhenEnum } from '../enum/autoElixirWhenEnum';
import { AutoFlagSourceEnum } from '../enum/autoFlagSourceEnum';

export interface SpelunkingAutoElixirModel {
    elixir: number,
    when: AutoElixirWhenEnum,
    source?: AutoFlagSourceEnum,
    notWhile?: number,
    fraction?: number,
    chance?: number,
    cells?: number,
    decayBase?: number,
    decayPercent?: number
}
