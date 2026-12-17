# -*- coding: utf-8 -*-
"""media_convert.py - أدوات فيديو وصوت سريعة تعتمد ffmpeg (مجاني مفتوح المصدر).
أمثلة:
  python3 media_convert.py info فيديو.mp4
  python3 media_convert.py compress فيديو.mp4 مضغوط.mp4
  python3 media_convert.py audio فيديو.mp4 صوت.mp3
  python3 media_convert.py trim فيديو.mp4 مقطع.mp4 0 10
  python3 media_convert.py gif صورة.png نتيجة.gif
"""
import sys, subprocess
import imageio_ffmpeg

FF = imageio_ffmpeg.get_ffmpeg_exe()

def run(args):
    r = subprocess.run([FF, "-hide_banner", "-y"] + args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("فشل ffmpeg:\n" + r.stderr[-2000:])
    return r

def main():
    if len(sys.argv) < 3:
        print(__doc__); return
    cmd, src = sys.argv[1], sys.argv[2]
    if cmd == "info":
        r = run(["-i", src]); print(r.stderr[-1200:])
    elif cmd == "compress":
        out = sys.argv[3] if len(sys.argv) > 3 else "مضغوط_" + src
        run(["-i", src, "-vcodec", "libx264", "-crf", "28", "-preset", "medium", out])
        print("تم:", out)
    elif cmd == "audio":
        out = sys.argv[3] if len(sys.argv) > 3 else "صوت.mp3"
        run(["-i", src, "-vn", "-acodec", "libmp3lame", "-q:a", "4", out])
        print("تم:", out)
    elif cmd == "trim":
        start, dur, out = sys.argv[3], sys.argv[4], sys.argv[5] if len(sys.argv) > 5 else "مقطع.mp4"
        run(["-ss", start, "-i", src, "-t", dur, "-c", "copy", out])
        print("تم:", out)
    elif cmd == "gif":
        out = sys.argv[3] if len(sys.argv) > 3 else "نتيجة.gif"
        run(["-i", src, "-vf", "fps=12,scale=720:-1:flags=lanczos", out])
        print("تم:", out)
    else:
        print("أمر غير معروف:", cmd)

if __name__ == "__main__":
    main()
