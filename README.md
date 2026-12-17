# أدوات غولد لاين المجانية

مخزن عام لأدوات الشغل: كل الأدوات مفتوحة المصدر ومجانية وتعمل محليًا على جهازك.

## الأدوات

| الملف | الوظيفة |
|---|---|
| `tools/voice_to_text.py` | تحويل أي تسجيل صوتي (ogg / mp3 / wav) إلى نص عربي |
| `tools/video_subtitles.py` | توليد ملف ترجمة SRT من صوت أي فيديو أو تسجيل |
| `tools/media_convert.py` | ضغط/قص فيديو، استخراج صوت، تحويل GIF (عبر ffmpeg) |
| `tools/pdf_kit.py` | دمج وتقسيم واستخراج صفحات من ملفات PDF |
| `tools/qr_gen.py` | توليد رمز QR لأي رابط |
| `tools/remove_bg.py` | إزالة خلفية الصور محليًا بالذكاء الاصطناعي (rembg) |
| `tools/blender_3d_title.py` | توليد عنوان 3D ذهبي بـ Blender دون واجهة رسومية |

## التثبيت

```
pip install faster-whisper imageio-ffmpeg pypdf qrcode pillow rembg onnxruntime
```

## أمثلة التشغيل

```
python tools/voice_to_text.py recording.ogg
python tools/video_subtitles.py episode.mp4
python tools/media_convert.py compress فيديو.mp4 مضغوط.mp4
python tools/pdf_kit.py merge out.pdf f1.pdf f2.pdf
python tools/qr_gen.py "https://example.com" qr.png
python tools/remove_bg.py input.png output.png
python tools/blender_3d_title.py
```

## ملاحظات

- نموذج التحويل الافتراضي `small`، ويمكن تحديده كوسيط ثانٍ (`base` أسرع وأقل دقة، `medium` أدق وأبطأ).
- النصوص اللاتينية (أكواد، أرقام حاويات، تواريخ) تبقى كما هي دون تحويل.
- كل الأدوات تعمل محليًا ولا ترسل بياناتك لأي خدمة خارجية.
