---
name: cosyvoice3-tts
description: Clone an authorized voice locally with CosyVoice 3 for dialogue, narration, or batches of lines. Use for voice cloning, Chinese dialect voiceovers, or requests naming CosyVoice or this skill.
argument-hint: "[setup|doctor|clone|transcribe|codex-rule] <text>"
---

# CosyVoice 3 TTS

Run `python3 <skill-dir>/scripts/cosyvoice3_tts.py` from the user's project. `<skill-dir>` contains this file. For an empty request, show the [usage examples](README.md#use). Infer the subcommand from plain language when the user omits it.

## Check and set up

1. Run the read-only `doctor` first and explain missing requirements.
2. If the user requested setup or a dependency is missing, run `setup --device <cpu|xpu|cuda>` without `--yes` using the device `doctor` recommends. Show the plan and ask for approval. Keep ttsfrd and RL weights enabled by default. Add `--whisper` for `--verify` or `transcribe`.
3. After approval, rerun the same command with `--yes`. Setup needs network access and ends with `Ready.` Request sandbox permission if needed or give the user the exact command to run. See [hardware](references/hardware.md) for locations and [troubleshooting](references/troubleshooting.md) for failures.

`clone` runs offline. If dependencies are missing, use the setup flow. For `GPU_NOT_VISIBLE`, follow [troubleshooting](references/troubleshooting.md) and tell the user before changing devices.

## Get a reference

Before cloning, ask for a recording the user confirms they have the right to use. Request a single-speaker WAV of 5–10 seconds with clear audio, no music, noise or echo, and silence trimmed. Longer recordings take more time to process. Match the reference's tone and pace to the desired delivery.

Ask for a word-for-word transcript. Use `transcribe <file>` to draft one if needed, then have the user check it against the recording. Per line, an instruction selects `instruct2`, Chinese with a transcript selects `zero_shot` for the closest match, and other lines use `cross_lingual` for timbre only.

On the first generation per project, remind the user that Apache-2.0 permits commercial use of the model and code and that they need separate permission for the voice. See [license details](references/license.md).

## Map requests to flags

| Request | Flags |
|---|---|
| Read in my voice | `clone --ref me.wav --ref-text-file me.txt` (or `--ref-text` for an inline transcript) |
| Cantonese or Sichuanese | `--instruct "请用广东话表达。"` or `--instruct "请用四川话表达。"`. Use Cantonese wording for Cantonese. |
| Slower or as slow as possible | `--speed 0.9` or `--instruct "请用尽可能慢地语速说一句话。"`. See [dialects](references/dialects.md) for mode limits. |
| English, Korean, or another language | `--lang en` (or `ko`, `de`, `es`, `fr`, `it`, `ru`). See [dialects](references/dialects.md). |
| Three versions | `--n 3` |
| OGG for Godot or Unity | `--formats mp3,ogg` |
| Check the reading | `--verify`. See [accuracy](references/accuracy.md) for how to interpret the result. |
| Fix a misread word such as Claude | `--lexicon`. See [pronunciation](references/pronunciation.md) for CMU phonemes and text conversion. |
| Read a script or batch | `--text-file` for one line per row or `--jobs` for JSON, e.g. `[{"id": "npc-01", "text": "...", "lang": "zh", "instruct": "...", "speed": 1.0}]`. Only `text` is required. |

## Generate

Pass `--text` as one safely quoted argument or write user text to a file for `--text-file` or `--jobs`. Never interpolate raw user text into a shell command. Keep each line to 1–3 sentences (under 15 seconds) to avoid dropped or misread words. Use `--dry-run` to inspect the mode, language and text without writing output.

```
python3 <skill-dir>/scripts/cosyvoice3_tts.py clone --ref me.wav --ref-text-file me.txt --text "<line>" --name <short-name> [--n N] [--verify]
python3 <skill-dir>/scripts/cosyvoice3_tts.py clone --ref me.wav --instruct "请用广东话表达。" --text "<Cantonese text>" --name <short-name>
python3 <skill-dir>/scripts/cosyvoice3_tts.py clone --ref me.wav --lang en --text "<English line>" --name <short-name>
python3 <skill-dir>/scripts/cosyvoice3_tts.py clone --ref me.wav --ref-text-file me.txt --jobs lines.json --name <short-name> --n 3
```

Report the files, text, mode and preview path. See [output files](README.md#output).

## Hands-on test

[CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning)
