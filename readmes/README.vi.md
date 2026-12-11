# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · **Tiếng Việt** · [Bahasa Indonesia](README.id.md)

Skill không chính thức cho Claude Code và Codex, nhân bản giọng nói và đọc thoại hoặc lời dẫn offline bằng CosyVoice 3 của Alibaba.

## Bài viết liên quan

- Thử nghiệm mô hình: [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning)
- So sánh giọng có sẵn của TTS: [12 mô hình TTS mã nguồn mở: so sánh giọng đọc có sẵn](https://terryl.in/vi/blog/open-source-tts-builtin-voices)
- So sánh nhân bản giọng nói: [Thử nhân bản giọng nói bằng AI với 11 mô hình TTS mã nguồn mở](https://terryl.in/vi/blog/open-source-tts-voice-cloning)

## Repo liên quan

| Repo | Mô hình | Bài thử nghiệm |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [Thử VoxCPM2 nhân bản giọng nói miễn phí với câu chêm tiếng Anh](https://terryl.in/vi/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [AI lồng tiếng Anh miễn phí: Kokoro TTS cho nhân vật game](https://terryl.in/vi/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [Fish Audio Drama 3: nhân bản giọng nói, không cần card rời](https://terryl.in/vi/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: nhân bản giọng nói AI miễn phí, chạy trên CPU](https://terryl.in/vi/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: nhân bản giọng nói, GPU Intel ~8 giây/câu](https://terryl.in/vi/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [Chatterbox TTS: clone giọng nói AI miễn phí bằng CPU laptop](https://terryl.in/vi/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS: thử nhân bản giọng nói trên laptop](https://terryl.in/vi/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [Thử IndexTTS-2.5: nhân bản giọng nói, dùng thương mại miễn phí](https://terryl.in/vi/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice: nhân bản giọng nói 646 ngôn ngữ, TTS phi thương mại](https://terryl.in/vi/blog/omnivoice-voice-cloning) |

## Tính năng

- Nhân bản giọng từ bản ghi âm và có thể làm theo chỉ dẫn phương ngữ tiếng Trung.
- Xử lý theo lô chỉ với một lần nạp mô hình và lưu seed của từng bản thu. `--n` mặc định là 1, tối đa 10.
- Chuẩn hóa văn bản tiếng Trung và hỗ trợ âm vị CMU cho từ tiếng Anh trong câu tiếng Trung.
- Đối chiếu các bản thu với kịch bản bằng Whisper khi bạn thêm `--verify`.

## Cài đặt

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

Hoặc chỉ cần bảo agent của bạn:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

Nếu chỉ dùng cho một dự án, hãy clone vào `.claude/skills/cosyvoice3-tts` (Claude Code) hoặc `.agents/skills/cosyvoice3-tts` (Codex) bên trong dự án. Khởi động lại agent nếu skill không hiện ra.

Cài đặt cần Linux x86-64 hoặc macOS, Python 3.9+, `git`, [`uv`](https://docs.astral.sh/uv/), `unzip` và `ffmpeg`.

## Cách dùng

Chạy `doctor` trước, xem kế hoạch của `setup`, rồi đồng ý cài đặt. Chuẩn bị sẵn một bản ghi âm bạn được phép dùng và lời thoại của nó.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (gõ `$` thay cho `/`, hoặc chọn skill bằng `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### Hoặc chỉ cần nói

```
Nhân bản giọng tôi từ me.wav và đọc "Chào mừng đến căn cứ mặt trăng" bằng CosyVoice
Đọc câu này bằng tiếng Quảng Đông với giọng của tôi, chậm hơn một chút
Lồng tiếng mọi câu trong lines.json bằng giọng tôi, mỗi câu 3 phiên bản, xuất ogg cho Godot
```

| Lệnh con | Chức năng |
|---|---|
| `doctor` | Kiểm tra phần cứng, ổ đĩa, công cụ và thành phần đã cài. |
| `setup` | Hiển thị kế hoạch hoặc cài đặt với `--yes`. |
| `clone` | Tổng hợp giọng nói từ bản ghi tham chiếu. |
| `transcribe` | Soạn bản nháp lời thoại tham chiếu bằng Whisper. |
| `codex-rule` | In quy tắc riêng của script để truy cập GPU Intel. |

### Kết quả

`./cosyvoice3-tts-output/<time>-<name>/` mặc định chứa `<id>-seed<seed>.wav` và `.mp3` (OGG tùy chọn), WAV gốc trong `raw/`, chi tiết bản thu trong `manifest.json` và một `index.html` để nghe thử. Hậu kỳ cắt khoảng lặng, thêm fade-out 30 ms và chuẩn hóa về -16 LUFS ở tần số lấy mẫu của mô hình.

## Phần cứng

CPU, GPU Intel (PyTorch XPU) hoặc GPU NVIDIA (CUDA). Trên macOS (Apple Silicon hoặc Intel), mô hình chạy bằng CPU. Xem [phần cứng](../references/hardware.md) về chọn thiết bị, thời gian và dung lượng đĩa.

Để truy cập GPU Intel từ Codex, xem [khắc phục sự cố sandbox](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). In quy tắc cho bản cài cấp người dùng bằng lệnh này.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## Những gì không làm được

- Tạo giọng nói khi không có bản ghi tham chiếu. CosyVoice 3 không có giọng có sẵn.
- Đọc ổn định các câu có nhiều thuật ngữ tiếng Anh hoặc tạo giọng nói tiếng Nhật. Xem [độ chính xác đo được](../references/accuracy.md).
- Nói tiếng Phúc Kiến hoặc thể hiện cảm xúc mạnh chỉ bằng chỉ dẫn. Xem [phương ngữ](../references/dialects.md).

## Giấy phép

Skill này dùng giấy phép [MIT](../LICENSE). Mô hình và mã nguồn dùng Apache-2.0, cho phép dùng thương mại. Hãy dùng bản ghi tham chiếu mà bạn được phép nhân bản. Xem [giấy phép và liên kết gốc](../references/license.md).

## Thêm từ tác giả

[Bài viết về công cụ AI cho phát triển game](https://terryl.in/vi/blog).
