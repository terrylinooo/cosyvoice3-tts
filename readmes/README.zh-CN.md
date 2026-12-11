# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · **简体中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 和 Codex skill，用阿里巴巴的 CosyVoice 3 离线克隆声音，朗读对白或旁白。

## 相关文章

- 模型实测：[CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning)
- TTS 内置声音比较：[免费文字转语音：12 款开源 TTS 内置音色对比](https://terryl.in/zh-cn/blog/open-source-tts-builtin-voices)
- 声音克隆比较：[AI 声音克隆实测：11 款开源 TTS 的声音相似度和错字率](https://terryl.in/zh-cn/blog/open-source-tts-voice-cloning)

## 相关 repo

| Repo | 模型 | 实测文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 实测：3 GB 的免费 AI 声音克隆，中英夹杂也念得好](https://terryl.in/zh-cn/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免费 AI 配音，可商用：Kokoro TTS 为游戏角色配音](https://terryl.in/zh-cn/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 实测：免费可商用的 AI声音克隆](https://terryl.in/zh-cn/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 实测：中英夹杂声音克隆，没有独显也能跑](https://terryl.in/zh-cn/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3 教程：免费开源 AI 声音克隆，CPU 也能跑](https://terryl.in/zh-cn/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教程：免费 AI 声音克隆，Intel 核显一句约 8 秒](https://terryl.in/zh-cn/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 实测：免费 AI 声音克隆，笔记本 CPU 也能跑](https://terryl.in/zh-cn/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 实测：智谱开源 AI声音克隆，免费可商用](https://terryl.in/zh-cn/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 实测：B 站开源 AI 声音克隆，免费可商用](https://terryl.in/zh-cn/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 实测：支持 646 种语言的声音克隆，非商用 TTS](https://terryl.in/zh-cn/blog/omnivoice-voice-cloning) |

## 功能

- 从录音克隆声音，还能按指令说中文方言。
- 批量处理只加载一次模型，并保存每个版本的 seed。`--n` 默认为 1，最多 10。
- 自动规范化中文文本，中文句子中的英文单词可用 CMU 音素标注。
- 传入 `--verify` 时，用 Whisper 将每个版本与文稿比对。

## 安装

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

或者直接告诉你的 agent：
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

只给单个项目用，就 clone 到项目里的 `.claude/skills/cosyvoice3-tts`（Claude Code）或 `.agents/skills/cosyvoice3-tts`（Codex）。skill 没出现时重启 agent。

安装需要 Linux x86-64 或 macOS、Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)、`unzip` 和 `ffmpeg`。

## 用法

先运行 `doctor`，看过 `setup` 的计划后再批准安装。准备好一段可用的录音及其文本。

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex（把 `/` 换成 `$`，或用 `/skills` 选择 skill）：
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### 或者直接说

```
用 me.wav 克隆我的声音，用 CosyVoice 读“欢迎来到月球基地”
用我的声音、用粤语读这句，慢一点
用我的声音给 lines.json 里的每一句配音，各 3 个版本，导出 Godot 用的 ogg
```

| 子命令 | 作用 |
|---|---|
| `doctor` | 检查硬件、磁盘、工具和已安装的组件。 |
| `setup` | 显示安装计划，加 `--yes` 才安装。 |
| `clone` | 根据参考录音合成语音。 |
| `transcribe` | 用 Whisper 生成参考文本的草稿。 |
| `codex-rule` | 输出该脚本专用、让 Codex 访问 Intel GPU 的规则。 |

### 输出

`./cosyvoice3-tts-output/<time>-<name>/` 默认包含 `<id>-seed<seed>.wav` 和 `.mp3`（OGG 可选）、`raw/` 中的原始 WAV、`manifest.json` 中的各版本信息，以及可直接播放的 `index.html`。后期处理会裁掉静音、加 30 ms 淡出，并在模型原始采样率下把响度调到 -16 LUFS。

## 硬件

支持 CPU、Intel GPU（PyTorch XPU）或 NVIDIA GPU（CUDA）。macOS（Apple Silicon 或 Intel）使用 CPU。设备选择、耗时和磁盘空间见[硬件说明](../references/hardware.md)。

要在 Codex 中访问 Intel GPU，见[沙箱故障排查](../references/troubleshooting.md#gpu_not_visible-inside-an-agent)。用户级安装的规则用这条命令输出。

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## 做不到的事

- 没有参考录音就生成语音。CosyVoice 3 没有内置音色。
- 稳定读出夹杂大量英文术语的句子，或生成日语语音。见[实测准确率](../references/accuracy.md)。
- 说闽南语，或只靠指令表达强烈情绪。见[方言](../references/dialects.md)。

## 许可证

本 skill 采用 [MIT](../LICENSE)。模型和代码采用 Apache-2.0，允许商用。请使用你有权克隆的参考录音。见[许可证与上游链接](../references/license.md)。

## 作者的更多内容

[游戏开发 AI 工具文章](https://terryl.in/zh-cn/blog)。
