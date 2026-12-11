# cosyvoice3-tts

**English** · [繁體中文](readmes/README.zh-TW.md) · [简体中文](readmes/README.zh-CN.md) · [日本語](readmes/README.ja.md) · [한국어](readmes/README.ko.md) · [Français](readmes/README.fr.md) · [Deutsch](readmes/README.de.md) · [Español](readmes/README.es.md) · [Português](readmes/README.pt-BR.md) · [Italiano](readmes/README.it.md) · [Русский](readmes/README.ru.md) · [Türkçe](readmes/README.tr.md) · [العربية](readmes/README.ar.md) · [Tiếng Việt](readmes/README.vi.md) · [Bahasa Indonesia](readmes/README.id.md)

An unofficial skill for Claude Code and Codex that clones voices and reads dialogue or narration offline with Alibaba's CosyVoice 3.

## Hands-on tests

- Hands-on test: [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning)
- TTS built-in voice comparison: [Free Open-Source TTS: Built-in Voices Across 12 Models](https://terryl.in/en/blog/open-source-tts-builtin-voices)
- Voice cloning comparison: [AI Voice Cloning: I Tested 11 Free, Open Source TTS Models](https://terryl.in/en/blog/open-source-tts-voice-cloning)

## What it does

- Clones voices from a recording and can follow Chinese dialect instructions.
- Processes batches with one model load and saves each take's seed. `--n` defaults to 1 and accepts up to 10.
- Normalizes Chinese text and supports CMU phonemes for English words in Chinese lines.
- Checks takes against the script with Whisper when you pass `--verify`.

## Install

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Or just tell your agent:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

For one project only, clone into `.claude/skills/cosyvoice3-tts` (Claude Code) or `.agents/skills/cosyvoice3-tts` (Codex) inside the project. Restart the agent if the skill does not show up.

Setup requires Linux x86-64 or macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` and `ffmpeg`.

## Use

Run `doctor` first, review the `setup` plan, then approve installation. Have a recording you can use and its transcript ready.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (type `$` instead of `/`, or pick the skill with `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Or just say it

```
Clone my voice from me.wav and read "Welcome to the moon base" with CosyVoice
Read this line in Cantonese in my voice, a bit slower
Voice every line in lines.json in my voice, 3 versions each, as ogg for Godot
```

| Subcommand | What it does |
|---|---|
| `doctor` | Checks hardware, disk, tools and installed components. |
| `setup` | Shows the plan or installs with `--yes`. |
| `clone` | Synthesizes speech from a reference. |
| `transcribe` | Drafts a reference transcript with Whisper. |
| `codex-rule` | Prints a script-specific rule for Intel GPU access. |

### Output

`./cosyvoice3-tts-output/<time>-<name>/` holds `<id>-seed<seed>.wav` and `.mp3` by default (OGG optional), original WAVs in `raw/`, take details in `manifest.json` and a playable `index.html`. Post-processing trims silence, applies a 30 ms fade-out and normalizes to -16 LUFS at the model's sample rate.

## Hardware

CPU, Intel GPU (PyTorch XPU) or NVIDIA GPU (CUDA). macOS (Apple Silicon or Intel) runs on the CPU. See [hardware](references/hardware.md) for device selection, timings and disk space.

For Intel GPU access from Codex, see [sandbox troubleshooting](references/troubleshooting.md#gpu_not_visible-inside-an-agent). Print the rule for a user-level install with this command.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## What it cannot do

- Generate speech without a reference. CosyVoice 3 has no built-in voices.
- Reliably read lines with many English terms or produce Japanese speech. See [measured accuracy](references/accuracy.md).
- Produce Taiwanese Hokkien or convey strong emotion by instruction alone. See [dialects](references/dialects.md).

## Related repos

| Repo | Model | Test article |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Testing VoxCPM2 Voice Cloning on Code Switching and Tech Jargon](https://terryl.in/en/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Kokoro TTS: Free Open Source TTS for Game Character Voices](https://terryl.in/en/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS Voice Cloning: All 10 English Clips Passed](https://terryl.in/en/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: Local Voice Cloning, No Dedicated GPU](https://terryl.in/en/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: Free Open-Source AI Voice Cloning That Runs on CPU](https://terryl.in/en/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS Voice Cloning: Intel GPU at ~8 s per Line](https://terryl.in/en/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS Tested: Free AI Voice Cloning on a Laptop CPU](https://terryl.in/en/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5 Voice Cloning Test: Free for Commercial Use](https://terryl.in/en/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice Voice Cloning: 646 Languages, Non-Commercial TTS](https://terryl.in/en/blog/omnivoice-voice-cloning) |

## License

This skill is [MIT](LICENSE). The model and code are Apache-2.0 and allow commercial use. Use a reference you have permission to clone. See [licenses and upstream links](references/license.md).

## More from the author

[Articles on AI tools for game development](https://terryl.in/en/blog).
