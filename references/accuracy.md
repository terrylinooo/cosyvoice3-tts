# Measured accuracy

## Chinese-English code-switching

A public Taiwanese-accent reference yielded 8 of 20 fully correct mixed lines. Traditional and Simplified inputs produced identical audio. Misreads included ChatGPT → "ChurchKey", Claude → "Quad", commit → "Call Me" and 很有 sense → 很有限. Blender, Three.js, Redis, Cloudflare, TypeScript, Godot, Midjourney and Slack were also misread.

Upstream attributes this to training data (QwenAudio/CosyVoice #388). Use another model for heavily mixed lines or [fix individual words](pronunciation.md).

## Languages (5 lines each, cloned)

| Language | Correct of 5 | Notes |
|---|---|---|
| English | 5 | |
| Chinese (Taiwanese-accent reference) | 5 | |
| Italian | 4 | |
| Simplified Chinese, Korean, French | 3 | Claude Code misread. French "déjà fixé" → "des cas fixes". |
| Russian | 2 | Added То есть. |
| German, Spanish | 1 | German "hab", "schick" → "habe", "schicke". Spanish "el agente" → "la gente". |
| Japanese | 0 | Almost silent even with the official example's katakana format. Use another model. |

## RL weights

The official evaluation compared `llm.rl.pt` with the same-size base weights.

| Metric | RL | Base |
|---|---|---|
| Chinese error rate | 0.81% | 1.21% |
| English error rate | 1.68% | 2.24% |
| Hard sentences error rate | 5.44% | 6.71% |
| Chinese speaker similarity | 77.4 | 78.0 |
| English speaker similarity | 69.5 | 71.8 |

RL also improved Claude in an English line and improved pure Chinese lines. The CLI selects `Fun-CosyVoice3-0.5B-RL` when installed, otherwise the base model. Use `--model Fun-CosyVoice3-0.5B` to select the base weights.

## cross_lingual

A Chinese male reference sounded closer to the speaker in this mode, but Claude gained an "r" sound after the "d". CMU phonemes and commas made it worse.

## Whisper

Pass `--lexicon` with `--verify` to recognize [alternate Whisper spellings](pronunciation.md#cmu-phonemes). Listen for polyphonic tones and emotion yourself. Try another seed for real misreads.
