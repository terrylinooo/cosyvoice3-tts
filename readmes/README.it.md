# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · **Italiano** · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill non ufficiale per Claude Code e Codex che clona voci e legge dialoghi o narrazioni offline con CosyVoice 3 di Alibaba.

## Articoli correlati

- Test del modello: [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning)
- Confronto delle voci integrate TTS: [Text to speech gratis: voci integrate di 12 modelli a confronto](https://terryl.in/it/blog/open-source-tts-builtin-voices)
- Confronto della clonazione vocale: [Voice cloning open source: 11 modelli TTS gratuiti a confronto](https://terryl.in/it/blog/open-source-tts-voice-cloning)

## Repo correlati

| Repo | Modello | Articolo di test |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonare la voce con VoxCPM2 in un italiano pieno di anglicismi](https://terryl.in/it/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Text to speech italiano gratis: Kokoro TTS per i giochi](https://terryl.in/it/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 alla prova: clonare la voce su GPU integrata](https://terryl.in/it/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: clonare gratis la voce con l'AI, anche su CPU](https://terryl.in/it/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonare la voce, GPU Intel ~8 s a frase](https://terryl.in/it/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonare la voce gratis con l'AI anche su CPU](https://terryl.in/it/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS per clonare la voce: la prova in inglese](https://terryl.in/it/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonare la voce con IndexTTS 2.5: gratis per uso commerciale](https://terryl.in/it/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonare voce con OmniVoice: 646 lingue, TTS non commerciale](https://terryl.in/it/blog/omnivoice-voice-cloning) |

## Cosa fa

- Clona voci da una registrazione e segue istruzioni sui dialetti cinesi.
- Elabora batch caricando il modello una sola volta e salva il seed di ogni take. `--n` vale 1 di default e arriva fino a 10.
- Normalizza il testo cinese e supporta i fonemi CMU per le parole inglesi nelle frasi in cinese.
- Confronta le take con il copione tramite Whisper quando passi `--verify`.

## Installazione

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Oppure dillo al tuo agente:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Per un solo progetto, clona in `.claude/skills/cosyvoice3-tts` (Claude Code) o `.agents/skills/cosyvoice3-tts` (Codex) all'interno del progetto. Riavvia l'agente se lo skill non compare.

L'installazione richiede Linux x86-64 o macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` e `ffmpeg`.

## Uso

Esegui prima `doctor`, controlla il piano di `setup`, poi approva l'installazione. Tieni pronta una registrazione utilizzabile e la sua trascrizione.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (scrivi `$` invece di `/`, oppure scegli lo skill con `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Oppure dillo e basta

```
Clona la mia voce da me.wav e leggi "Benvenuto nella base lunare" con CosyVoice
Leggi questa battuta in cantonese con la mia voce, un po' più lentamente
Dai voce a ogni battuta di lines.json con la mia voce, 3 versioni ciascuna, in ogg per Godot
```

| Sottocomando | Cosa fa |
|---|---|
| `doctor` | Controlla hardware, disco, strumenti e componenti installati. |
| `setup` | Mostra il piano o installa con `--yes`. |
| `clone` | Sintetizza il parlato da un riferimento. |
| `transcribe` | Crea una bozza della trascrizione di riferimento con Whisper. |
| `codex-rule` | Stampa una regola specifica dello script per l'accesso alla GPU Intel. |

### Output

`./cosyvoice3-tts-output/<time>-<name>/` contiene di default `<id>-seed<seed>.wav` e `.mp3` (OGG opzionale), i WAV originali in `raw/`, i dettagli delle take in `manifest.json` e un `index.html` riproducibile. Il post-processing taglia i silenzi, applica un fade-out di 30 ms e normalizza a -16 LUFS alla frequenza di campionamento del modello.

## Hardware

CPU, GPU Intel (PyTorch XPU) o GPU NVIDIA (CUDA). Su macOS (Apple Silicon o Intel) si usa la CPU. Vedi [hardware](../references/hardware.md) per la scelta del dispositivo, i tempi e lo spazio su disco.

Per l'accesso alla GPU Intel da Codex, vedi [risoluzione dei problemi della sandbox](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). Stampa la regola per un'installazione a livello utente con questo comando.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Cosa non fa

- Generare parlato senza riferimento. CosyVoice 3 non ha voci integrate.
- Leggere in modo affidabile frasi piene di termini inglesi o produrre parlato in giapponese. Vedi [precisione misurata](../references/accuracy.md).
- Parlare hokkien o trasmettere emozioni forti solo tramite istruzioni. Vedi [dialetti](../references/dialects.md).

## Licenza

Questo skill è [MIT](../LICENSE). Il modello e il codice sono Apache-2.0 e consentono l'uso commerciale. Usa un riferimento che hai il permesso di clonare. Vedi [licenze e link originali](../references/license.md).

## Altro dall'autore

[Articoli sugli strumenti di IA per lo sviluppo di videogiochi](https://terryl.in/it/blog).
