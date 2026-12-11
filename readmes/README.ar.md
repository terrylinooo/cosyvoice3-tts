# cosyvoice3-tts

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · **العربية** · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

skill غير رسمي لـ Claude Code وCodex يستنسخ الأصوات ويقرأ الحوارات أو السرد دون اتصال باستخدام CosyVoice 3 من Alibaba.

## مقالات ذات صلة

- تجربة النموذج: [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning)
- مقارنة الأصوات المدمجة في TTS: [أصوات جاهزة: مقارنة 12 نموذجًا مفتوح المصدر لتحويل النص إلى كلام](https://terryl.in/ar/blog/open-source-tts-builtin-voices)
- مقارنة استنساخ الصوت: [استنساخ الصوت مجانًا: جرّبت 11 نموذجًا مفتوح المصدر](https://terryl.in/ar/blog/open-source-tts-voice-cloning)

## مستودعات ذات صلة

| المستودع | النموذج | مقال التجربة |
|---|---|---|
| [voxcpm2-tts](https://github.com/terrylinooo/voxcpm2-tts) | VoxCPM2 | [استنساخ الصوت مجانًا مع VoxCPM2 حين أمزج العربية بالإنجليزية](https://terryl.in/ar/blog/voxcpm2-voice-cloning) |
| [kokoro-tts](https://github.com/terrylinooo/kokoro-tts) | Kokoro | [تحويل النص إلى صوت مجانًا: Kokoro TTS لدبلجة الألعاب بالإنجليزية](https://terryl.in/ar/blog/open-source-tts-game-voice) |
| [ming-tts](https://github.com/terrylinooo/ming-tts) | Ming 3.0 TTS | [Ming 3.0 TTS: استنساخ الصوت مجانًا لأغراض تجارية](https://terryl.in/ar/blog/ming-tts-voice-cloning) |
| [fish-drama3-tts](https://github.com/terrylinooo/fish-drama3-tts) | Fish Audio Drama 3 | [تجربة Fish Audio Drama 3: استنساخ الصوت بلا بطاقة مستقلة](https://terryl.in/ar/blog/fish-audio-drama-3) |
| [cosyvoice3-tts](https://github.com/terrylinooo/cosyvoice3-tts) ⭐ | CosyVoice 3 | [CosyVoice 3: استنساخ الصوت بالذكاء الاصطناعي مجانًا على المعالج](https://terryl.in/ar/blog/cosyvoice-3-voice-cloning) |
| [bluemagpie-tts](https://github.com/terrylinooo/bluemagpie-tts) | BlueMagpie-TTS | — |
| [qwen3-tts](https://github.com/terrylinooo/qwen3-tts) | Qwen3-TTS | [Qwen3-TTS: استنساخ الصوت، Intel GPU نحو 8 ثوانٍ للجملة](https://terryl.in/ar/blog/qwen3-tts-intel-gpu) |
| [chatterbox-tts](https://github.com/terrylinooo/chatterbox-tts) | Chatterbox | [استنساخ الصوت مجانًا مع Chatterbox TTS على معالج حاسوب محمول](https://terryl.in/ar/blog/chatterbox-voice-cloning) |
| [glm-tts](https://github.com/terrylinooo/glm-tts) | GLM-TTS | [GLM-TTS لاستنساخ الصوت: اختبار النطق بالصينية والإنجليزية](https://terryl.in/ar/blog/glm-tts-voice-cloning) |
| [indextts2-tts](https://github.com/terrylinooo/indextts2-tts) | IndexTTS-2.5 | [IndexTTS-2.5 لاستنساخ الصوت: مجاني حتى للاستخدام التجاري](https://terryl.in/ar/blog/indextts-2-5-voice-cloning) |
| [omnivoice-tts](https://github.com/terrylinooo/omnivoice-tts) | OmniVoice | [OmniVoice لاستنساخ الصوت بـ600 لغة: TTS غير تجاري](https://terryl.in/ar/blog/omnivoice-voice-cloning) |

## ما الذي يفعله

- يستنسخ الأصوات من تسجيل، ويستطيع اتباع تعليمات اللهجات الصينية.
- يعالج الدفعات بتحميل النموذج مرة واحدة ويحفظ قيمة seed لكل تسجيل. القيمة الافتراضية لـ `--n` هي 1 وتصل حتى 10.
- يوحّد صيغة النص الصيني ويدعم صوتيات CMU للكلمات الإنجليزية داخل الجمل الصينية.
- يطابق التسجيلات مع النص باستخدام Whisper عند تمرير `--verify`.

## التثبيت

Claude Code:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.claude/skills/cosyvoice3-tts
```

Codex:
```
git clone https://github.com/terrylinooo/cosyvoice3-tts ~/.agents/skills/cosyvoice3-tts
```

أو أخبر الـ agent ببساطة:
```
Install this skill: https://github.com/terrylinooo/cosyvoice3-tts
```

لمشروع واحد فقط، انسخه بـ clone إلى `.claude/skills/cosyvoice3-tts` (Claude Code) أو `.agents/skills/cosyvoice3-tts` (Codex) داخل المشروع. أعد تشغيل الـ agent إذا لم يظهر الـ skill.

يتطلب الإعداد Linux x86-64 أو macOS وPython 3.9+ و`git` و[`uv`](https://docs.astral.sh/uv/) و`unzip` و`ffmpeg`.

## الاستخدام

شغّل `doctor` أولًا، وراجع خطة `setup`، ثم وافق على التثبيت. جهّز تسجيلًا يحق لك استخدامه مع نصه المكتوب.

Claude Code:
```
/cosyvoice3-tts doctor
/cosyvoice3-tts setup
/cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
/cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
/cosyvoice3-tts clone me.wav every line in lines.json, 3 versions each
/cosyvoice3-tts transcribe me.wav
```

Codex (اكتب `$` بدلًا من `/`، أو اختر الـ skill عبر `/skills`):
```
$cosyvoice3-tts doctor
$cosyvoice3-tts setup
$cosyvoice3-tts clone me.wav Last weekend I took my camera for a walk on the beach.
$cosyvoice3-tts clone me.wav in Cantonese: 歡迎嚟到月球基地嘅酒吧。今日想飲啲咩？
```

### أو قلها ببساطة

```
استنسخ صوتي من me.wav واقرأ "أهلًا بك في قاعدة القمر" باستخدام CosyVoice
اقرأ هذه الجملة بالكانتونية بصوتي، أبطأ قليلًا
أنشئ صوتًا لكل جملة في lines.json بصوتي، 3 نسخ لكل منها، بصيغة ogg لـ Godot
```

| الأمر الفرعي | الوظيفة |
|---|---|
| `doctor` | يفحص العتاد والقرص والأدوات والمكونات المثبّتة. |
| `setup` | يعرض الخطة أو يثبّت مع `--yes`. |
| `clone` | يركّب الكلام من تسجيل مرجعي. |
| `transcribe` | يكتب مسودة النص المرجعي باستخدام Whisper. |
| `codex-rule` | يطبع قاعدة خاصة بالسكربت للوصول إلى Intel GPU. |

### المخرجات

يحتوي `./cosyvoice3-tts-output/<time>-<name>/` افتراضيًا على `<id>-seed<seed>.wav` و`.mp3` (و OGG اختياريًا)، وملفات WAV الأصلية في `raw/`، وتفاصيل التسجيلات في `manifest.json`، وملف `index.html` قابل للتشغيل. تقصّ المعالجة اللاحقة الصمت، وتضيف تلاشيًا بطول 30 ms، وتضبط الصوت على -16 LUFS بمعدل العينات الأصلي للنموذج.

## العتاد

CPU أو Intel GPU (PyTorch XPU) أو NVIDIA GPU (CUDA). يعمل macOS (Apple Silicon أو Intel) على CPU. راجع [العتاد](../references/hardware.md) لاختيار الجهاز والأزمنة ومساحة القرص.

للوصول إلى Intel GPU من Codex، راجع [استكشاف أخطاء الـ sandbox](../references/troubleshooting.md#gpu_not_visible-inside-an-agent). اطبع القاعدة للتثبيت على مستوى المستخدم بهذا الأمر.

```
python3 ~/.agents/skills/cosyvoice3-tts/scripts/cosyvoice3_tts.py codex-rule
```

## ما لا يستطيع فعله

- توليد الكلام دون تسجيل مرجعي. لا توجد أصوات مدمجة في CosyVoice 3.
- قراءة الجمل المليئة بالمصطلحات الإنجليزية بثبات، أو توليد كلام باليابانية. راجع [الدقة المقيسة](../references/accuracy.md).
- التحدث بلهجة الهوكين، أو التعبير عن مشاعر قوية بالتعليمات وحدها. راجع [اللهجات](../references/dialects.md).

## الترخيص

هذا الـ skill مرخّص بـ [MIT](../LICENSE). النموذج والكود مرخّصان بـ Apache-2.0 ويسمحان بالاستخدام التجاري. استخدم تسجيلًا مرجعيًا لديك إذن باستنساخه. راجع [التراخيص وروابط المصدر](../references/license.md).

## المزيد من المؤلف

[مقالات عن أدوات الذكاء الاصطناعي لتطوير الألعاب](https://terryl.in/ar/blog).
