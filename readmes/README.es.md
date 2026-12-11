# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Skill no oficial para Claude Code y Codex que clona voces y lee diálogos o narraciones sin conexión con CosyVoice 3 de Alibaba.

## Artículos relacionados

- Prueba del modelo: [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning)
- Comparativa de voces integradas TTS: [Voces integradas a prueba: 12 modelos de texto a voz gratis](https://terryl.in/es/blog/open-source-tts-builtin-voices)
- Comparativa de clonación de voz: [Clonar voz con IA: puse a prueba 11 modelos de código abierto](https://terryl.in/es/blog/open-source-tts-voice-cloning)

## Repos relacionados

| Repo | Modelo | Artículo de prueba |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Clonar voz gratis con VoxCPM2: lo probé en Spanglish](https://terryl.in/es/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Generador de voz con IA gratis: Kokoro TTS para juegos](https://terryl.in/es/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: clonar voz con IA en español](https://terryl.in/es/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Probé Fish Audio Drama 3: clonar la voz sin GPU dedicada](https://terryl.in/es/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: clonar la voz con IA gratis, incluso en CPU](https://terryl.in/es/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: clonar voz, ~8 s por frase en GPU Intel](https://terryl.in/es/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS a prueba: clonar voz gratis en un portátil](https://terryl.in/es/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS permite clonar voz con IA en dos idiomas](https://terryl.in/es/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Clonar voces con IA: IndexTTS 2.5, gratis para uso comercial](https://terryl.in/es/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Clonar voz con OmniVoice: 646 idiomas, TTS no comercial](https://terryl.in/es/blog/omnivoice-voice-cloning) |

## Qué hace

- Clona voces a partir de una grabación y puede seguir instrucciones de dialectos chinos.
- Procesa lotes cargando el modelo una sola vez y guarda la seed de cada toma. `--n` vale 1 por defecto y admite hasta 10.
- Normaliza el texto en chino y admite fonemas CMU para palabras en inglés dentro de frases en chino.
- Compara las tomas con el guion usando Whisper cuando pasas `--verify`.

## Instalación

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

O simplemente díselo a tu agente:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Para un solo proyecto, clona en `.claude/skills/cosyvoice3-tts` (Claude Code) o `.agents/skills/cosyvoice3-tts` (Codex) dentro del proyecto. Reinicia el agente si el skill no aparece.

La instalación requiere Linux x86-64 o macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` y `ffmpeg`.

## Uso

Ejecuta primero `doctor`, revisa el plan de `setup` y luego aprueba la instalación. Ten a mano una grabación que puedas usar y su transcripción.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (escribe `$` en lugar de `/`, o elige el skill con `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### O simplemente dilo

```
Clona mi voz a partir de me.wav y lee "Bienvenido a la base lunar" con CosyVoice
Lee esta línea en cantonés con mi voz, un poco más despacio
Pon voz a cada línea de lines.json con mi voz, 3 versiones de cada una, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Revisa hardware, disco, herramientas y componentes instalados. |
| `setup` | Muestra el plan o instala con `--yes`. |
| `clone` | Sintetiza voz a partir de una referencia. |
| `transcribe` | Genera un borrador de la transcripción de referencia con Whisper. |
| `codex-rule` | Muestra una regla específica del script para acceder a la GPU Intel. |

### Salida

`./cosyvoice3-tts-output/<time>-<name>/` contiene por defecto `<id>-seed<seed>.wav` y `.mp3` (OGG opcional), los WAV originales en `raw/`, los detalles de cada toma en `manifest.json` y un `index.html` reproducible. El posprocesado recorta los silencios, aplica un fundido de salida de 30 ms y normaliza a -16 LUFS con la frecuencia de muestreo del modelo.

## Hardware

CPU, GPU Intel (PyTorch XPU) o GPU NVIDIA (CUDA). En macOS (Apple Silicon o Intel) se usa la CPU. Consulta [hardware](../references/hardware.md) para elegir dispositivo, tiempos y espacio en disco.

Para acceder a la GPU Intel desde Codex, consulta [solución de problemas del sandbox](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). Muestra la regla para una instalación a nivel de usuario con este comando.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Qué no puede hacer

- Generar voz sin referencia. CosyVoice 3 no tiene voces integradas.
- Leer con fiabilidad frases con muchos términos en inglés ni generar voz en japonés. Consulta [precisión medida](../references/accuracy.md).
- Hablar hokkien ni transmitir emociones fuertes solo con instrucciones. Consulta [dialectos](../references/dialects.md).

## Licencia

Este skill es [MIT](../LICENSE). El modelo y el código son Apache-2.0 y permiten uso comercial. Usa una referencia que tengas permiso para clonar. Consulta [licencias y enlaces originales](../references/license.md).

## Más del autor

[Artículos sobre herramientas de IA para el desarrollo de videojuegos](https://terryl.in/es/blog).
