# Pronunciation

## ttsfrd

Setup installs `FunAudioLLM/CosyVoice-ttsfrd` by default. The model reports `text frontend: ttsfrd`. For Chinese lines, the skill converts Traditional to Simplified with OpenCC, including when ttsfrd is absent (`no frontend is avaliable`).

- ttsfrd spells out CLI and API, and reads 120ms as 一百二十毫秒. Ordinary English words pass through.
- Hyphens can become "minus" (GPT-4o → G P T 负四 o). Rewrite the term, e.g. "GPT four o".
- 120 元, 8 折 and 23:30 were read correctly. Spell out phone and version numbers in Chinese characters.

## CMU phonemes

Use bracketed CMU phonemes in Chinese lines (Claude → `[K][L][AO1][D]`). Cursor worked 3 of 3 times and React 2 of 3. ttsfrd is required for CMU phonemes, which garble the line without it. Supported phonemes are in `repo/cosyvoice/tokenizer/tokenizer.py`. Look them up in CMUdict. The model supports CMU phonemes only for this use.

With `--lexicon lexicon.example.tsv`, the CLI replaces matching words automatically. Separate the word, phonemes and optional Whisper spellings with tabs. Whisper can hear a correctly read Claude as "cloud".

```
Claude	[K][L][AO1][D]	cloud
Cursor	[K][ER1][S][ER0]
React	[R][IY0][AE1][K][T]
```

Use `"raw": true` in a `--jobs` item to skip substitutions for that line.

## Polyphonic characters

Use bracketed pinyin if needed, e.g. `[h][áng]業` for 行業. The test read 行業 correctly as written.

## Prompt format

The model requires the system prefix and `<|endofprompt|>` delimiter.

```python
SYS = "You are a helpful assistant."
m.inference_zero_shot(text, f"{SYS}<|endofprompt|>{transcript}", "ref.wav", stream=False)
m.inference_cross_lingual(f"{SYS}<|endofprompt|>{text}", "ref.wav", stream=False)
m.inference_instruct2(text, f"{SYS} 请用广东话表达。<|endofprompt|>", "ref.wav", stream=False)
```
