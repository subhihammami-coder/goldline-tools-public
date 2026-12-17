"""توليد ملف ترجمة SRT من صوت أي فيديو أو تسجيل، مجانًا وبشكل محلي.

الاستخدام:
    python video_subtitles.py <فيديو أو صوت> [النموذج]

ينتج ملف .srt بنفس اسم الملف المدخل، بتوقيتات متزامنة مع الصوت.
"""
import sys

from faster_whisper import WhisperModel


def fmt(ts):
    h = int(ts // 3600)
    m = int((ts % 3600) // 60)
    s = ts % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")


def main():
    if len(sys.argv) < 2:
        print("الاستخدام: python video_subtitles.py <فيديو أو صوت> [النموذج]")
        sys.exit(1)
    media = sys.argv[1]
    model_size = sys.argv[2] if len(sys.argv) > 2 else "small"
    out = media.rsplit(".", 1)[0] + ".srt"
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, info = model.transcribe(media, language="ar", vad_filter=True)
    count = 0
    with open(out, "w", encoding="utf-8") as f:
        for i, s in enumerate(segments, 1):
            f.write(f"{i}\n{fmt(s.start)} --> {fmt(s.end)}\n{s.text.strip()}\n\n")
            count = i
    print(f"تم إنشاء ملف الترجمة: {out} ({count} مقطع)")
