# -*- coding: utf-8 -*-
"""
مولّد QR لأي رابط (مجانية) — بدّل رابط goldlinesy.com وقت ما تحتاج
التثبيت:  pip install qrcode pillow
التشغيل:  python3 qr_gen.py "https://goldlinesy.com" qr.png
"""
import sys
import qrcode

def main():
    data, out = sys.argv[1], sys.argv[2]
    img = qrcode.make(data, box_size=20, border=2)
    img.save(out)
    print("saved:", out)

if __name__ == "__main__":
    main()
