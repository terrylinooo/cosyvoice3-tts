# cosyvoice3-tts

[English](../README.md) · **繁體中文** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

非官方的 Claude Code 與 Codex skill，用阿里巴巴的 CosyVoice 3 離線複製聲音，並朗讀對白或旁白。

## 相關文章

- 模型實測：[CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning)
- TTS 內建聲音比較：[免費文字轉語音推薦：12 款開源 TTS 內建聲音比較](https://terryl.in/zh-tw/blog/open-source-tts-builtin-voices)
- 聲音克隆比較：[AI 聲音克隆比較：11 款免費開源 TTS 模型實測](https://terryl.in/zh-tw/blog/open-source-tts-voice-cloning)

## 相關 repo

| Repo | 模型 | 實測文章 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 實測：3 GB 的免費 AI 聲音克隆，晶晶體也念得好](https://terryl.in/zh-tw/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [免費 AI 配音可商用：Kokoro TTS 幫遊戲角色配音](https://terryl.in/zh-tw/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS 實測：免費可商用的 AI 聲音克隆，一句話設計聲音](https://terryl.in/zh-tw/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 實測：中文晶晶體最佳表現，沒有獨立顯卡也能跑](https://terryl.in/zh-tw/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3 教學：免費開源 AI 聲音克隆，CPU 也能跑](https://terryl.in/zh-tw/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 教學：免費 AI 聲音克隆，Intel 內顯 8 秒一句](https://terryl.in/zh-tw/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 實測：免費 AI 聲音克隆，筆電 CPU 也能跑](https://terryl.in/zh-tw/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS 實測：智譜開源的中英文 AI 聲音克隆，可商用](https://terryl.in/zh-tw/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 實測：B 站開源 AI 聲音克隆，免費可商用](https://terryl.in/zh-tw/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 實測：600 種語言的 AI 聲音克隆，非商用 TTS](https://terryl.in/zh-tw/blog/omnivoice-voice-cloning) |

## 功能

- 從錄音複製聲音，也能依指示說中文方言。
- 批次處理只載入一次模型，並保存每個版本的 seed。`--n` 預設為 1，最多 10。
- 自動正規化中文文字，中文句子裡的英文單字可用 CMU 音素標注。
- 加上 `--verify` 時，用 Whisper 比對每個版本和稿子。

## 安裝

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

或直接告訴你的 agent：
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

只給單一專案用的話，clone 到專案裡的 `.claude/skills/cosyvoice3-tts`（Claude Code）或 `.agents/skills/cosyvoice3-tts`（Codex）。skill 沒出現就重新啟動 agent。

安裝需要 Linux x86-64 或 macOS、Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)、`unzip` 和 `ffmpeg`。

## 使用方式

先跑 `doctor`，看過 `setup` 的計畫後再同意安裝。準備好一段可以使用的錄音和它的逐字稿。

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex（把 `/` 換成 `$`，或用 `/skills` 選擇 skill）：
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### 或直接用說的

```
用 me.wav 複製我的聲音，用 CosyVoice 唸「歡迎來到月球基地」
用我的聲音、以粵語唸這句，慢一點
lines.json 每一句都用我的聲音配音，各 3 個版本，輸出 Godot 用的 ogg
```

| 子指令 | 用途 |
|---|---|
| `doctor` | 檢查硬體、磁碟、工具和已安裝的元件。 |
| `setup` | 顯示安裝計畫，加上 `--yes` 才安裝。 |
| `clone` | 依參考錄音合成語音。 |
| `transcribe` | 用 Whisper 產生參考逐字稿的草稿。 |
| `codex-rule` | 印出這支腳本專用、讓 Codex 存取 Intel GPU 的規則。 |

### 輸出

`./cosyvoice3-tts-output/<time>-<name>/` 預設會有 `<id>-seed<seed>.wav` 和 `.mp3`（OGG 可選）、`raw/` 裡的原始 WAV、`manifest.json` 裡的各版本資訊，以及可直接播放的 `index.html`。後製會修掉靜音、加 30 ms 淡出，並在模型原本的取樣率下把響度調到 -16 LUFS。

## 硬體

支援 CPU、Intel GPU（PyTorch XPU）或 NVIDIA GPU（CUDA）。macOS（Apple Silicon 或 Intel）使用 CPU。裝置選擇、耗時和磁碟空間請見[硬體說明](../references/hardware.md)。

要從 Codex 存取 Intel GPU，請見[沙箱疑難排解](../references/troubleshooting.md#gpu_not_visible-inside-an-agent)。使用者層級安裝的規則用這個指令印出。

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## 做不到的事

- 沒有參考錄音就產生語音。CosyVoice 3 沒有內建聲音。
- 穩定唸出夾雜大量英文術語的句子，或產生日語語音。見[實測準確度](../references/accuracy.md)。
- 說閩南語，或只靠指示表達強烈情緒。見[方言](../references/dialects.md)。

## 授權

這個 skill 採用 [MIT](../LICENSE)。模型和程式碼採用 Apache-2.0，可商用。請使用你有權複製的參考錄音。見[授權與上游連結](../references/license.md)。

## 作者的其他內容

[遊戲開發用 AI 工具文章](https://terryl.in/zh-tw/blog)。
