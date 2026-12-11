# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Português** · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill não oficial para Claude Code e Codex que clona vozes e lê diálogos ou narrações offline com o CosyVoice 3 da Alibaba.

## Artigos relacionados

- Teste do modelo: [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning)
- Comparativo de vozes integradas TTS: [Texto em voz grátis: 12 modelos, com foco nas vozes integradas](https://terryl.in/pt/blog/open-source-tts-builtin-voices)
- Comparativo de clonagem de voz: [Testei 11 modelos open source para clonar voz com IA](https://terryl.in/pt/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artigo de teste |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonagem de voz grátis com o VoxCPM2 em frases com anglicismos](https://terryl.in/pt/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Gerador de voz com IA grátis: Kokoro TTS dubla personagens](https://terryl.in/pt/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS na prática: clonar voz com IA](https://terryl.in/pt/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Clonagem de voz com IA no notebook: testei o Fish Audio Drama 3](https://terryl.in/pt/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: clonar a voz com IA grátis, até na CPU](https://terryl.in/pt/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonagem de voz, GPU Intel ~8 s por fala](https://terryl.in/pt/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clonar voz grátis com IA na CPU do notebook](https://terryl.in/pt/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS para clonar voz com IA em chinês e inglês](https://terryl.in/pt/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonagem de voz com IndexTTS-2.5: uso comercial grátis](https://terryl.in/pt/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz com o OmniVoice: 646 idiomas, TTS não comercial](https://terryl.in/pt/blog/omnivoice-voice-cloning) |

## O que faz

- Clona vozes a partir de uma gravação e segue instruções de dialetos chineses.
- Processa lotes carregando o modelo uma única vez e salva a seed de cada take. `--n` vale 1 por padrão e aceita até 10.
- Normaliza texto em chinês e suporta fonemas CMU para palavras em inglês em frases em chinês.
- Confere os takes com o roteiro usando o Whisper quando você passa `--verify`.

## Instalação

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Ou simplesmente peça ao seu agente:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Para um único projeto, clone em `.claude/skills/cosyvoice3-tts` (Claude Code) ou `.agents/skills/cosyvoice3-tts` (Codex) dentro dele. Reinicie o agente se a skill não aparecer.

A instalação exige Linux x86-64 ou macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` e `ffmpeg`.

## Uso

Rode `doctor` primeiro, revise o plano do `setup` e então aprove a instalação. Tenha em mãos uma gravação que você possa usar e a transcrição dela.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (digite `$` em vez de `/`, ou escolha a skill com `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Ou simplesmente peça

```
Clone minha voz a partir de me.wav e leia "Bem-vindo à base lunar" com o CosyVoice
Leia esta fala em cantonês com a minha voz, um pouco mais devagar
Dê voz a cada fala de lines.json com a minha voz, 3 versões de cada, em ogg para o Godot
```

| Subcomando | O que faz |
|---|---|
| `doctor` | Verifica hardware, disco, ferramentas e componentes instalados. |
| `setup` | Mostra o plano ou instala com `--yes`. |
| `clone` | Sintetiza fala a partir de uma referência. |
| `transcribe` | Gera um rascunho da transcrição de referência com o Whisper. |
| `codex-rule` | Mostra uma regra específica do script para acesso à GPU Intel. |

### Saída

`./cosyvoice3-tts-output/<time>-<name>/` contém por padrão `<id>-seed<seed>.wav` e `.mp3` (OGG opcional), os WAV originais em `raw/`, os detalhes de cada take em `manifest.json` e um `index.html` reproduzível. O pós-processamento corta silêncios, aplica um fade-out de 30 ms e normaliza para -16 LUFS na taxa de amostragem do modelo.

## Hardware

CPU, GPU Intel (PyTorch XPU) ou GPU NVIDIA (CUDA). No macOS (Apple Silicon ou Intel), roda na CPU. Veja [hardware](../references/hardware.md) para escolha de dispositivo, tempos e espaço em disco.

Para acesso à GPU Intel no Codex, veja [solução de problemas do sandbox](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). Mostre a regra para uma instalação no nível do usuário com este comando.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## O que não faz

- Gerar fala sem referência. O CosyVoice 3 não tem vozes embutidas.
- Ler com confiabilidade frases cheias de termos em inglês ou gerar fala em japonês. Veja [precisão medida](../references/accuracy.md).
- Falar hokkien ou transmitir emoção forte só por instrução. Veja [dialetos](../references/dialects.md).

## Licença

Esta skill é [MIT](../LICENSE). O modelo e o código são Apache-2.0 e permitem uso comercial. Use uma referência que você tenha permissão para clonar. Veja [licenças e links originais](../references/license.md).

## Mais do autor

[Artigos sobre ferramentas de IA para desenvolvimento de jogos](https://terryl.in/pt/blog).
