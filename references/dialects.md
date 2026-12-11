# Dialects, instructions and languages

Use Simplified Chinese or English for `--instruct`. Traditional instructions are converted to Simplified. See [prompt format](pronunciation.md#prompt-format) for the `inference_instruct2` wrapper.

| Want | Instruction |
|---|---|
| Cantonese | `请用广东话表达。` |
| Sichuanese | `请用四川话表达。` |
| Any dialect | `请用X话表达。` |
| As slow as possible | `请用尽可能慢地语速说一句话。` |
| Robot style | `你可以尝试用机器人的方式解答吗？` |
| Happy | `请非常开心地说一句话。` |

Upstream advertises 18+ dialects. The 17 instructions in the runtime's `repo/cosyvoice/utils/common.py` cover Cantonese (广东), Southern Min (闽南), Sichuan, Northeastern (东北), Shanghai, Tianjin, Shandong, Shanxi (山西), Shaanxi (陕西), Henan, Hubei, Hunan, Jiangxi, Yunnan, Guizhou, Gansu and Ningxia. The two volume instructions are in English.

- Write Cantonese lines with Cantonese vocabulary (嚟, 嘅, 啲, 咩). The instruction leaves Mandarin wording intact.
- The Southern Min instruction produces different tones from Taiwanese Hokkien. Use another model for Taiwanese voiceovers.
- SenseVoice rated both 请用非常开心、兴奋的语气说。 and 请用非常难过、低落的语气说。 neutral. Record the reference in the desired emotion. Tags such as `[breath]` and `<laughter>…</laughter>` had no clear effect.

## Speaking rate

`--speed` multiplies the rate in `zero_shot` and `instruct2` (default 1.0). In `cross_lingual`, pace varies with the seed. With one male reference, 1.1 sounded more natural. Generate several takes for important lines.

## Languages

`--lang` defaults to `zh`. Use `zh` for dialects (`yue` is also accepted). Other accepted codes are `en`, `ja`, `ko`, `de`, `es`, `fr`, `it` and `ru`. Check [Japanese results](accuracy.md#languages-5-lines-each-cloned) before choosing a model.
