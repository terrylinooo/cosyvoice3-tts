# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · **한국어** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Alibaba의 CosyVoice 3로 목소리를 복제하고 대사나 내레이션을 오프라인으로 읽어 주는 비공식 Claude Code·Codex 스킬입니다.

## 관련 글

- 모델 실측: [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning)
- TTS 내장 음성 비교: [무료 TTS 12종 비교: 오픈소스 모델의 내장 음성](https://terryl.in/ko/blog/open-source-tts-builtin-voices)
- 음성 클론 비교: [오픈소스 TTS 11종으로 보이스 클로닝 테스트: AI 목소리 복제 비교](https://terryl.in/ko/blog/open-source-tts-voice-cloning)

## 관련 저장소

| 저장소 | 모델 | 실측 글 |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [VoxCPM2 보이스 클로닝 테스트, 판교 사투리도 읽을까?](https://terryl.in/ko/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [무료 TTS로 게임 AI 더빙: CPU로 돌리는 Kokoro TTS](https://terryl.in/ko/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS로 AI 목소리 복제: 한국어 음성 10개 중 9개 정확](https://terryl.in/ko/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 후기: 외장 그래픽 없이 AI 목소리 복제](https://terryl.in/ko/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3 사용법: 무료 AI 보이스 클로닝, CPU로도 실행](https://terryl.in/ko/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS 사용법: AI 보이스 클로닝, Intel GPU 한 문장 약 8초](https://terryl.in/ko/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS 실측: 무료 AI 목소리 복제, 노트북 CPU로 충분](https://terryl.in/ko/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS로 AI 목소리 복제: 영어 5문장 중 4문장을 정확히 읽었다](https://terryl.in/ko/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5로 AI 목소리 복제, 상업적 이용도 무료](https://terryl.in/ko/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice 보이스 클로닝 실험: 646개 언어 지원 비상업용 TTS](https://terryl.in/ko/blog/omnivoice-voice-cloning) |

## 기능

- 녹음에서 목소리를 복제하고, 중국어 방언 지시도 따를 수 있습니다.
- 모델을 한 번만 불러와 일괄 처리하고, 테이크마다 seed를 저장합니다. `--n`은 기본값 1, 최대 10입니다.
- 중국어 텍스트를 정규화하고, 중국어 문장 속 영어 단어에 CMU 음소를 쓸 수 있습니다.
- `--verify`를 주면 Whisper로 각 테이크를 대본과 대조합니다.

## 설치

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

또는 에이전트에게 그냥 말하세요:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

한 프로젝트에서만 쓰려면 프로젝트 안의 `.claude/skills/cosyvoice3-tts`(Claude Code) 또는 `.agents/skills/cosyvoice3-tts`(Codex)에 clone하세요. 스킬이 보이지 않으면 에이전트를 다시 시작하세요.

설치에는 Linux x86-64 또는 macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip`, `ffmpeg`가 필요합니다.

## 사용법

먼저 `doctor`를 실행하고, `setup` 계획을 확인한 뒤 설치를 승인하세요. 사용할 수 있는 녹음과 그 대본을 준비해 두세요.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex(`/` 대신 `$`를 입력하거나 `/skills`로 스킬 선택):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### 그냥 말로 해도 됩니다

```
me.wav로 내 목소리를 복제해서 CosyVoice로 "달 기지에 오신 걸 환영합니다"를 읽어 줘
이 대사를 내 목소리로, 광둥어로, 조금 천천히 읽어 줘
lines.json의 모든 대사를 내 목소리로 각각 3가지 버전, Godot용 ogg로 만들어 줘
```

| 하위 명령 | 기능 |
|---|---|
| `doctor` | 하드웨어, 디스크, 도구, 설치된 구성 요소를 점검합니다. |
| `setup` | 계획을 보여 주고, `--yes`를 주면 설치합니다. |
| `clone` | 참조 녹음으로 음성을 합성합니다. |
| `transcribe` | Whisper로 참조 대본 초안을 만듭니다. |
| `codex-rule` | Intel GPU 접근용 이 스크립트 전용 규칙을 출력합니다. |

### 출력

`./cosyvoice3-tts-output/<time>-<name>/`에는 기본으로 `<id>-seed<seed>.wav`와 `.mp3`(OGG는 선택), `raw/`의 원본 WAV, `manifest.json`의 테이크 정보, 바로 재생할 수 있는 `index.html`이 들어갑니다. 후처리로 무음을 잘라내고 30 ms 페이드아웃을 넣은 뒤 모델의 샘플레이트 그대로 -16 LUFS로 정규화합니다.

## 하드웨어

CPU, Intel GPU(PyTorch XPU), NVIDIA GPU(CUDA)를 지원합니다. macOS(Apple Silicon 또는 Intel)에서는 CPU를 씁니다. 장치 선택, 소요 시간, 디스크 공간은 [하드웨어](../references/hardware.md)를 참고하세요.

Codex에서 Intel GPU에 접근하려면 [샌드박스 문제 해결](../references/troubleshooting.md#gpu_not_visible-inside-an-agent)을 참고하세요. 사용자 단위 설치용 규칙은 이 명령으로 출력합니다.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## 할 수 없는 것

- 참조 녹음 없이 음성 생성하기. CosyVoice 3에는 내장 음성이 없습니다.
- 영어 용어가 많은 대사를 안정적으로 읽거나 일본어 음성 만들기. [실측 정확도](../references/accuracy.md)를 참고하세요.
- 민난어로 말하거나 지시만으로 강한 감정 표현하기. [방언](../references/dialects.md)을 참고하세요.

## 라이선스

이 스킬은 [MIT](../LICENSE)입니다. 모델과 코드는 Apache-2.0이며 상업적 사용이 가능합니다. 복제 허락을 받은 참조 녹음을 사용하세요. [라이선스와 원본 링크](../references/license.md)를 참고하세요.

## 작성자의 다른 글

[게임 개발용 AI 도구 글](https://terryl.in/ko/blog).
