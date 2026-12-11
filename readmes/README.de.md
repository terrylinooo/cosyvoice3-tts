# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · **Deutsch** · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Ein inoffizieller Skill für Claude Code und Codex, der mit CosyVoice 3 von Alibaba offline Stimmen klont und Dialoge oder Erzähltexte vorliest.

## Verwandte Artikel

- Praxistest: [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning)
- Vergleich der integrierten TTS-Stimmen: [Gratis-TTS im Test: integrierte Stimmen bei 12 Modellen](https://terryl.in/de/blog/open-source-tts-builtin-voices)
- Vergleich des Voice Cloning: [Stimme klonen mit KI: 11 Open-Source-Modelle im Test](https://terryl.in/de/blog/open-source-tts-voice-cloning)

## Verwandte Repos

| Repo | Modell | Testartikel |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Stimme klonen mit VoxCPM2 im Denglisch-Praxistest](https://terryl.in/de/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [KI-Stimme kostenlos für Spiele: Kokoro TTS auf der CPU](https://terryl.in/de/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS kann eine Stimme klonen und neue Stimmen entwerfen](https://terryl.in/de/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Stimme klonen mit Fish Audio Drama 3 ohne dedizierte GPU](https://terryl.in/de/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: Stimme klonen mit KI, kostenlos und auf der CPU](https://terryl.in/de/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: Stimme klonen, Intel-GPU ca. 8 s pro Satz](https://terryl.in/de/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS im Test: Stimme kostenlos klonen auf der CPU](https://terryl.in/de/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS kann per KI eine Stimme klonen](https://terryl.in/de/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Stimme klonen mit IndexTTS-2.5: auch kommerziell kostenlos](https://terryl.in/de/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice im Test: Stimme klonen mit nichtkommerziellem TTS](https://terryl.in/de/blog/omnivoice-voice-cloning) |

## Funktionen

- Klont Stimmen aus einer Aufnahme und folgt Anweisungen für chinesische Dialekte.
- Verarbeitet Stapel mit einmal geladenem Modell und speichert den Seed jedes Takes. `--n` ist standardmäßig 1 und erlaubt bis zu 10.
- Normalisiert chinesischen Text und unterstützt CMU-Phoneme für englische Wörter in chinesischen Sätzen.
- Gleicht Takes mit Whisper gegen das Skript ab, wenn du `--verify` angibst.

## Installation

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Oder sag es einfach deinem Agenten:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Für nur ein Projekt in `.claude/skills/cosyvoice3-tts` (Claude Code) oder `.agents/skills/cosyvoice3-tts` (Codex) innerhalb des Projekts klonen. Starte den Agenten neu, wenn der Skill nicht erscheint.

Das Setup braucht Linux x86-64 oder macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` und `ffmpeg`.

## Verwendung

Führe zuerst `doctor` aus, prüfe den `setup`-Plan und gib dann die Installation frei. Halte eine nutzbare Aufnahme und ihr Transkript bereit.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (`$` statt `/` eintippen oder den Skill mit `/skills` auswählen):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Oder einfach sagen

```
Klone meine Stimme aus me.wav und lies „Willkommen auf der Mondbasis“ mit CosyVoice
Lies diese Zeile auf Kantonesisch mit meiner Stimme, etwas langsamer
Vertone jede Zeile in lines.json mit meiner Stimme, je 3 Versionen, als ogg für Godot
```

| Unterbefehl | Funktion |
|---|---|
| `doctor` | Prüft Hardware, Festplatte, Tools und installierte Komponenten. |
| `setup` | Zeigt den Plan oder installiert mit `--yes`. |
| `clone` | Synthetisiert Sprache aus einer Referenz. |
| `transcribe` | Erstellt mit Whisper einen Entwurf des Referenztranskripts. |
| `codex-rule` | Gibt eine skriptspezifische Regel für den Intel-GPU-Zugriff aus. |

### Ausgabe

`./cosyvoice3-tts-output/<time>-<name>/` enthält standardmäßig `<id>-seed<seed>.wav` und `.mp3` (OGG optional), die Original-WAVs in `raw/`, Take-Details in `manifest.json` und eine abspielbare `index.html`. Die Nachbearbeitung schneidet Stille ab, setzt ein 30-ms-Fade-out und normalisiert auf -16 LUFS bei der Abtastrate des Modells.

## Hardware

CPU, Intel-GPU (PyTorch XPU) oder NVIDIA-GPU (CUDA). macOS (Apple Silicon oder Intel) läuft auf der CPU. Gerätewahl, Laufzeiten und Speicherplatz stehen unter [Hardware](../references/hardware.md).

Zum Intel-GPU-Zugriff aus Codex siehe [Sandbox-Fehlerbehebung](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). Die Regel für eine Installation auf Benutzerebene gibt dieser Befehl aus.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Was es nicht kann

- Sprache ohne Referenz erzeugen. CosyVoice 3 hat keine eingebauten Stimmen.
- Zeilen mit vielen englischen Fachbegriffen zuverlässig lesen oder japanische Sprache erzeugen. Siehe [gemessene Genauigkeit](../references/accuracy.md).
- Hokkien sprechen oder starke Emotionen allein per Anweisung ausdrücken. Siehe [Dialekte](../references/dialects.md).

## Lizenz

Dieser Skill steht unter [MIT](../LICENSE). Modell und Code stehen unter Apache-2.0 und erlauben kommerzielle Nutzung. Verwende eine Referenz, die du klonen darfst. Siehe [Lizenzen und Upstream-Links](../references/license.md).

## Mehr vom Autor

[Artikel über KI-Tools für die Spieleentwicklung](https://terryl.in/de/blog).
