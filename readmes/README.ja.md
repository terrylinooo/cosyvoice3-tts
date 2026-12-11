# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Alibaba の CosyVoice 3 で、声のクローンとセリフ・ナレーションの読み上げをオフラインで行う非公式の Claude Code / Codex スキルです。

## 関連記事

- モデル実測：[CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning)
- TTS 内蔵音声の比較：[無料でAI読み上げ：オープンソースTTS 12種の内蔵音声比較](https://terryl.in/ja/blog/open-source-tts-builtin-voices)
- 音声クローンの比較：[ボイスクローン比較：無料で使えるオープンソースTTS 11種を検証](https://terryl.in/ja/blog/open-source-tts-voice-cloning)

## 関連リポジトリ

| リポジトリ | モデル | 実測記事 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 のボイスクローンを試す：IT の横文字交じりのセリフ](https://terryl.in/ja/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI 読み上げを無料で商用利用：Kokoro TTS でゲームのボイス](https://terryl.in/ja/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTSのボイスクローンを日本語で試す](https://terryl.in/ja/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 レビュー：専用 GPU なしで音声クローン](https://terryl.in/ja/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3の使い方：無料AIボイスクローン、CPUだけでも動く](https://terryl.in/ja/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTSの使い方：ボイスクローン、Intel GPUで1文約8秒](https://terryl.in/ja/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 実測：無料ボイスクローンがノート PC の CPU で動く](https://terryl.in/ja/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTSのボイスクローンを試す：中国語と英語のみ](https://terryl.in/ja/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS 2.5でボイスクローンを実測：無料で商用利用可](https://terryl.in/ja/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ボイスクローン実測：646 言語対応の非商用 TTS](https://terryl.in/ja/blog/omnivoice-voice-cloning) |

## できること

- 録音から声をクローンし、中国語の方言の指示にも対応します。
- モデルを 1 回読み込むだけでまとめて処理し、テイクごとに seed を保存します。`--n` は既定で 1、最大 10 です。
- 中国語テキストを正規化し、中国語の文に含まれる英単語には CMU 音素を指定できます。
- `--verify` を付けると、Whisper で各テイクを台本と照合します。

## インストール

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

またはエージェントに頼むだけ：
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

特定のプロジェクトだけで使う場合は、プロジェクト内の `.claude/skills/cosyvoice3-tts`（Claude Code）か `.agents/skills/cosyvoice3-tts`（Codex）に clone します。スキルが表示されないときはエージェントを再起動してください。

セットアップには Linux x86-64 か macOS、Python 3.9+、`git`、[`uv`](https://docs.astral.sh/uv/)、`unzip`、`ffmpeg` が必要です。

## 使い方

まず `doctor` を実行し、`setup` の計画を確認してからインストールを承認します。使える録音とその書き起こしを用意してください。

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex（`/` の代わりに `$` を入力、または `/skills` でスキルを選択）：
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### 話しかけるだけでも OK

```
me.wav から私の声をクローンして、CosyVoice で「月面基地へようこそ」と読んで
このセリフを私の声で、広東語で、少しゆっくり読んで
lines.json の全セリフを私の声で各 3 パターン、Godot 用に ogg で作って
```

| サブコマンド | 内容 |
|---|---|
| `doctor` | ハードウェア、ディスク、ツール、インストール済みコンポーネントを確認します。 |
| `setup` | 計画を表示します。`--yes` でインストールします。 |
| `clone` | 参照音声から音声を合成します。 |
| `transcribe` | Whisper で参照用書き起こしの下書きを作ります。 |
| `codex-rule` | Intel GPU アクセス用の、このスクリプト専用ルールを表示します。 |

### 出力

`./cosyvoice3-tts-output/<time>-<name>/` には標準で `<id>-seed<seed>.wav` と `.mp3`（OGG は任意）、`raw/` に元の WAV、`manifest.json` にテイクの詳細、再生できる `index.html` が入ります。後処理で無音をカットし、30 ms のフェードアウトを付け、モデルのサンプルレートのまま -16 LUFS に正規化します。

## ハードウェア

CPU、Intel GPU（PyTorch XPU）、NVIDIA GPU（CUDA）で動きます。macOS（Apple Silicon・Intel）では CPU を使います。デバイスの選び方、処理時間、ディスク容量は[ハードウェア](../references/hardware.md)を参照してください。

Codex から Intel GPU を使う方法は[サンドボックスのトラブルシューティング](../references/troubleshooting.md#gpu_not_visible-inside-an-agent)を参照してください。ユーザー単位でインストールした場合のルールは次のコマンドで表示できます。

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## できないこと

- 参照音声なしでの音声生成。CosyVoice 3 には内蔵ボイスがありません。
- 英語の用語が多いセリフの安定した読み上げや、日本語音声の生成。[実測の精度](../references/accuracy.md)を参照してください。
- 閩南語の発話や、指示だけでの強い感情表現。[方言](../references/dialects.md)を参照してください。

## ライセンス

このスキルは [MIT](../LICENSE) です。モデルとコードは Apache-2.0 で、商用利用できます。クローンの許可を得た参照音声を使ってください。[ライセンスと上流リンク](../references/license.md)を参照してください。

## 作者のその他の記事

[ゲーム開発向け AI ツールの記事](https://terryl.in/ja/blog)。
