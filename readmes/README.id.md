# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · **Bahasa Indonesia**

Skill tidak resmi untuk Claude Code dan Codex yang mengkloning suara dan membacakan dialog atau narasi secara offline dengan CosyVoice 3 dari Alibaba.

## Artikel terkait

- Uji model: [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning)
- Perbandingan suara bawaan TTS: [Menguji suara bawaan pada 12 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-builtin-voices)
- Perbandingan kloning suara: [Kloning suara AI: hasil uji 11 model TTS sumber terbuka](https://terryl.in/id/blog/open-source-tts-voice-cloning)

## Repo terkait

| Repo | Model | Artikel uji |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Kloning Suara AI Gratis dengan VoxCPM2 untuk Bahasa Jaksel](https://terryl.in/id/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [Dubbing AI gratis bahasa Inggris: Kokoro TTS untuk karakter game](https://terryl.in/id/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS untuk kloning suara dan desain suara](https://terryl.in/id/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Uji Fish Audio Drama 3: Kloning Suara Campur Inggris di Laptop](https://terryl.in/id/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: kloning suara AI gratis, berjalan di CPU](https://terryl.in/id/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: kloning suara, GPU Intel ~8 detik per kalimat](https://terryl.in/id/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: Kloning Suara AI Gratis, Cukup CPU Laptop](https://terryl.in/id/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS untuk kloning suara dalam dua bahasa](https://terryl.in/id/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Kloning suara IndexTTS-2.5, gratis untuk keperluan komersial](https://terryl.in/id/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [Kloning suara OmniVoice 646 bahasa: TTS non-komersial](https://terryl.in/id/blog/omnivoice-voice-cloning) |

## Fungsinya

- Mengkloning suara dari rekaman dan bisa mengikuti instruksi dialek Tionghoa.
- Memproses batch dengan sekali memuat model dan menyimpan seed setiap take. `--n` default-nya 1 dan bisa sampai 10.
- Menormalkan teks Mandarin dan mendukung fonem CMU untuk kata bahasa Inggris di kalimat Mandarin.
- Mencocokkan take dengan naskah memakai Whisper jika Anda memberi `--verify`.

## Instalasi

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Atau cukup bilang ke agent Anda:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Untuk satu proyek saja, clone ke `.claude/skills/cosyvoice3-tts` (Claude Code) atau `.agents/skills/cosyvoice3-tts` (Codex) di dalam proyek. Mulai ulang agent jika skill tidak muncul.

Setup membutuhkan Linux x86-64 atau macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip`, dan `ffmpeg`.

## Penggunaan

Jalankan `doctor` dulu, tinjau rencana `setup`, lalu setujui instalasi. Siapkan rekaman yang boleh Anda pakai beserta transkripnya.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (ketik `$` alih-alih `/`, atau pilih skill dengan `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Atau cukup bilang

```
Kloning suaraku dari me.wav dan bacakan "Selamat datang di pangkalan bulan" dengan CosyVoice
Bacakan dialog ini dalam bahasa Kanton dengan suaraku, sedikit lebih lambat
Isi suara setiap dialog di lines.json dengan suaraku, masing-masing 3 versi, dalam ogg untuk Godot
```

| Subperintah | Fungsinya |
|---|---|
| `doctor` | Memeriksa hardware, disk, tool, dan komponen yang terpasang. |
| `setup` | Menampilkan rencana atau memasang dengan `--yes`. |
| `clone` | Menyintesis suara dari referensi. |
| `transcribe` | Membuat draf transkrip referensi dengan Whisper. |
| `codex-rule` | Menampilkan aturan khusus skrip untuk akses GPU Intel. |

### Output

`./cosyvoice3-tts-output/<time>-<name>/` secara default berisi `<id>-seed<seed>.wav` dan `.mp3` (OGG opsional), WAV asli di `raw/`, detail take di `manifest.json`, dan `index.html` yang bisa diputar. Pascaproses memangkas hening, memberi fade-out 30 ms, dan menormalkan ke -16 LUFS pada sample rate model.

## Hardware

CPU, GPU Intel (PyTorch XPU), atau GPU NVIDIA (CUDA). macOS (Apple Silicon atau Intel) memakai CPU. Lihat [hardware](../references/hardware.md) untuk pemilihan perangkat, waktu proses, dan ruang disk.

Untuk akses GPU Intel dari Codex, lihat [pemecahan masalah sandbox](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). Tampilkan aturan untuk instalasi tingkat pengguna dengan perintah ini.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Yang tidak bisa dilakukan

- Membuat suara tanpa referensi. CosyVoice 3 tidak punya suara bawaan.
- Membaca kalimat yang penuh istilah bahasa Inggris dengan andal atau menghasilkan suara bahasa Jepang. Lihat [akurasi terukur](../references/accuracy.md).
- Berbicara bahasa Hokkien atau menyampaikan emosi kuat hanya lewat instruksi. Lihat [dialek](../references/dialects.md).

## Lisensi

Skill ini berlisensi [MIT](../LICENSE). Model dan kodenya berlisensi Apache-2.0 dan boleh dipakai komersial. Gunakan referensi yang Anda punya izin untuk dikloning. Lihat [lisensi dan tautan upstream](../references/license.md).

## Lainnya dari penulis

[Artikel tentang tool AI untuk pengembangan game](https://terryl.in/id/blog).
