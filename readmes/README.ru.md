# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · **Русский** · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Неофициальный skill для Claude Code и Codex: клонирует голоса и офлайн читает диалоги или закадровый текст с помощью CosyVoice 3 от Alibaba.

## Статьи по теме

- Тест модели: [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning)
- Сравнение встроенных голосов TTS: [Озвучка текста нейросетью: тест встроенных голосов 12 моделей](https://terryl.in/ru/blog/open-source-tts-builtin-voices)
- Сравнение клонирования голоса: [Клонирование голоса: сравнил 11 моделей TTS с открытым кодом](https://terryl.in/ru/blog/open-source-tts-voice-cloning)

## Связанные репозитории

| Репозиторий | Модель | Статья с тестом |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Клонирование голоса в VoxCPM2. Как звучат англицизмы и китайский](https://terryl.in/ru/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Озвучка текста нейросетью: Kokoro TTS для игр на английском](https://terryl.in/ru/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: клонирование голоса и новый голос по описанию](https://terryl.in/ru/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Клонирование голоса в Fish Audio Drama 3 на встроенной графике](https://terryl.in/ru/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: клонирование голоса нейросетью на CPU](https://terryl.in/ru/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: клонирование голоса, Intel GPU ~8 с на фразу](https://terryl.in/ru/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: клонирование голоса бесплатно на CPU ноутбука](https://terryl.in/ru/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: клонирование голоса на китайском и английском](https://terryl.in/ru/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Клонирование голоса в IndexTTS-2.5: бесплатно и для коммерции](https://terryl.in/ru/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: клонирование голоса на 646 языках, некоммерческий TTS](https://terryl.in/ru/blog/omnivoice-voice-cloning) |

## Возможности

- Клонирует голос по записи и понимает указания на китайские диалекты.
- Обрабатывает пакеты за одну загрузку модели и сохраняет seed каждого дубля. `--n` по умолчанию 1, максимум 10.
- Нормализует китайский текст и поддерживает фонемы CMU для английских слов в китайских фразах.
- С флагом `--verify` сверяет дубли со сценарием через Whisper.

## Установка

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Или просто скажите агенту:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Только для одного проекта клонируйте в `.claude/skills/cosyvoice3-tts` (Claude Code) или `.agents/skills/cosyvoice3-tts` (Codex) внутри проекта. Если skill не появился, перезапустите агента.

Для установки нужны Linux x86-64 или macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` и `ffmpeg`.

## Использование

Сначала запустите `doctor`, просмотрите план `setup`, затем одобрите установку. Подготовьте подходящую запись и её расшифровку.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (вводите `$` вместо `/` или выберите skill через `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Или просто скажите

```
Клонируй мой голос из me.wav и прочитай «Добро пожаловать на лунную базу» с CosyVoice
Прочитай эту реплику на кантонском моим голосом, чуть медленнее
Озвучь каждую реплику из lines.json моим голосом, по 3 версии, в ogg для Godot
```

| Подкоманда | Что делает |
|---|---|
| `doctor` | Проверяет железо, диск, инструменты и установленные компоненты. |
| `setup` | Показывает план или устанавливает с `--yes`. |
| `clone` | Синтезирует речь по референсу. |
| `transcribe` | Делает черновую расшифровку референса через Whisper. |
| `codex-rule` | Выводит правило для доступа к Intel GPU, специфичное для скрипта. |

### Результат

В `./cosyvoice3-tts-output/<time>-<name>/` по умолчанию лежат `<id>-seed<seed>.wav` и `.mp3` (OGG по желанию), исходные WAV в `raw/`, сведения о дублях в `manifest.json` и `index.html` для прослушивания. Постобработка обрезает тишину, добавляет затухание 30 мс и нормализует до -16 LUFS с частотой дискретизации модели.

## Оборудование

CPU, Intel GPU (PyTorch XPU) или NVIDIA GPU (CUDA). На macOS (Apple Silicon или Intel) работает на CPU. Выбор устройства, время и место на диске описаны в разделе [оборудование](../references/hardware.md).

Доступ к Intel GPU из Codex описан в [решении проблем с песочницей](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). Правило для установки на уровне пользователя выводит эта команда.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Чего он не умеет

- Генерировать речь без референса. У CosyVoice 3 нет встроенных голосов.
- Надёжно читать фразы с большим количеством английских терминов или говорить по-японски. См. [измеренную точность](../references/accuracy.md).
- Говорить на хокло (миньнань) или передавать сильные эмоции одними указаниями. См. [диалекты](../references/dialects.md).

## Лицензия

Этот skill распространяется по [MIT](../LICENSE). Модель и код распространяются по Apache-2.0 и разрешают коммерческое использование. Используйте референс, который вам разрешено клонировать. См. [лицензии и ссылки на оригиналы](../references/license.md).

## Ещё от автора

[Статьи об ИИ-инструментах для разработки игр](https://terryl.in/ru/blog).
