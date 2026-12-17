"""تحويل تسجيل صوتي إلى نص عربي بمكتبة faster-whisper المجانية.

الاستخدام:
    python voice_to_text.py <ملف صوتي> [النموذج]

النموذج الافتراضي small، ويمكن استخدام base (أسرع) أو medium (أدق).
"""
import sys

from faster_whisper import WhisperModel


def main():
    if len(sys.argv) < 2:
        print("الاستخدام: python voice_to_text.py <ملف صوتي> [النموذج]")
        sys.exit(1)
    audio_path = sys.argv[1]
    model_size = sys.argv[2] if len(sys.argv) > 2 else "small"
    model = WhisperModel(model_size, device="cpu", compute_type="int8")
    segments, info = model.transcribe(audio_path, language="ar", vad_filter=True)
    print(f"اللغة: {info.language} (ثقة {info.language_probability:.2f})")
    for s in segments:
        print(f"[{s.start:6.1f} - {s.end:6.1f}] {s.text}")
