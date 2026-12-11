# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · **Türkçe** · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

Alibaba'nın CosyVoice 3'ü ile sesleri klonlayan ve diyalogları ya da anlatımları çevrimdışı okuyan resmî olmayan bir Claude Code ve Codex skill'i.

## İlgili yazılar

- Model testi: [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning)
- TTS yerleşik ses karşılaştırması: [Ücretsiz metin seslendirme: 12 açık kaynak TTS’de yerleşik ses](https://terryl.in/tr/blog/open-source-tts-builtin-voices)
- Ses klonlama karşılaştırması: [11 açık kaynaklı modelle ses klonlama: Türkçe ve İngilizce testi](https://terryl.in/tr/blog/open-source-tts-voice-cloning)

## İlgili depolar

| Depo | Model | Test yazısı |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Ses klonlama testinde VoxCPM2 plaza dilini okuyabiliyor mu?](https://terryl.in/tr/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Ücretsiz yapay zeka seslendirme: Kokoro TTS ile oyun sesi](https://terryl.in/tr/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS ile ses klonlama ve tek cümleyle ses tasarımı](https://terryl.in/tr/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3 ile harici GPU olmadan ses klonlama](https://terryl.in/tr/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: ücretsiz yapay zekâ ile ses klonlama, CPU'da bile](https://terryl.in/tr/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS ses klonlama: Intel GPU ile cümle başına ~8 sn](https://terryl.in/tr/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS ile ücretsiz ses klonlama: dizüstü CPU yeterli](https://terryl.in/tr/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS ile ses klonlama: İngilizce test sonuçları](https://terryl.in/tr/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 ile ses klonlama: ticari kullanım da ücretsiz](https://terryl.in/tr/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice ile 600 dilde ses klonlama: ticari olmayan TTS](https://terryl.in/tr/blog/omnivoice-voice-cloning) |

## Neler yapar

- Bir kayıttan ses klonlar ve Çince lehçe talimatlarına uyabilir.
- Modeli tek seferde yükleyerek toplu işler ve her kaydın seed'ini saklar. `--n` varsayılan olarak 1'dir, en fazla 10 alır.
- Çince metni normalleştirir ve Çince cümlelerdeki İngilizce kelimeler için CMU fonemlerini destekler.
- `--verify` verdiğinizde kayıtları Whisper ile metne karşı denetler.

## Kurulum

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Ya da agent'ınıza söylemeniz yeterli:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Yalnızca bir proje için projenin içindeki `.claude/skills/cosyvoice3-tts` (Claude Code) ya da `.agents/skills/cosyvoice3-tts` (Codex) klasörüne clone edin. Skill görünmezse agent'ı yeniden başlatın.

Kurulum için Linux x86-64 veya macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` ve `ffmpeg` gerekir.

## Kullanım

Önce `doctor` çalıştırın, `setup` planını inceleyin, sonra kurulumu onaylayın. Kullanabileceğiniz bir kayıt ve dökümünü hazır tutun.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (`/` yerine `$` yazın ya da skill'i `/skills` ile seçin):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Ya da sadece söyleyin

```
me.wav'dan sesimi klonla ve CosyVoice ile "Ay üssüne hoş geldin" oku
Bu repliği benim sesimle Kantonca oku, biraz daha yavaş
lines.json'daki her repliği benim sesimle seslendir, her biri 3 versiyon, Godot için ogg olarak
```

| Alt komut | Ne yapar |
|---|---|
| `doctor` | Donanımı, diski, araçları ve kurulu bileşenleri kontrol eder. |
| `setup` | Planı gösterir ya da `--yes` ile kurar. |
| `clone` | Referanstan konuşma sentezler. |
| `transcribe` | Whisper ile referans dökümünün taslağını çıkarır. |
| `codex-rule` | Intel GPU erişimi için betiğe özel bir kural yazdırır. |

### Çıktı

`./cosyvoice3-tts-output/<time>-<name>/` varsayılan olarak `<id>-seed<seed>.wav` ve `.mp3` (OGG isteğe bağlı), `raw/` içinde orijinal WAV'ları, `manifest.json` içinde kayıt ayrıntılarını ve oynatılabilir bir `index.html` içerir. Son işlem sessizlikleri kırpar, 30 ms fade-out uygular ve modelin örnekleme hızında -16 LUFS'ye normalleştirir.

## Donanım

CPU, Intel GPU (PyTorch XPU) ya da NVIDIA GPU (CUDA). macOS'te (Apple Silicon ya da Intel) CPU kullanılır. Cihaz seçimi, süreler ve disk alanı için [donanım](../references/hardware.md) sayfasına bakın.

Codex'ten Intel GPU erişimi için [sandbox sorun giderme](../references/troubleshooting.md#gpu_not_visible-inside-an-agent) sayfasına bakın. Kullanıcı düzeyinde kurulum için kuralı bu komutla yazdırın.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Yapamadıkları

- Referans olmadan konuşma üretme. CosyVoice 3'ün yerleşik sesi yoktur.
- Çok sayıda İngilizce terim içeren replikleri güvenilir biçimde okuma ya da Japonca konuşma üretme. Bkz. [ölçülen doğruluk](../references/accuracy.md).
- Hokkien konuşma ya da yalnızca talimatla güçlü duygu aktarma. Bkz. [lehçeler](../references/dialects.md).

## Lisans

Bu skill [MIT](../LICENSE) lisanslıdır. Model ve kod Apache-2.0 lisanslıdır ve ticari kullanıma izin verir. Klonlama izniniz olan bir referans kullanın. Bkz. [lisanslar ve kaynak bağlantıları](../references/license.md).

## Yazarın diğer içerikleri

[Oyun geliştirme için yapay zekâ araçları üzerine yazılar](https://terryl.in/tr/blog).
