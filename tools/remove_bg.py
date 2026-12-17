# -*- coding: utf-8 -*-
"""
إزالة خلفية الصور بالذكاء الاصطناعي (مجانية ومحلية، بلا أي حساب)
مبنية على rembg: https://github.com/danielgatis/rembg
التثبيت:  pip install rembg onnxruntime pillow
التشغيل:  python3 remove_bg.py input.png output.png
المخرجات: PNG شفاف جاهز للتركيب بأي تصميم
"""
import sys
from rembg import remove, new_session
from PIL import Image

def main():
    src, dst = sys.argv[1], sys.argv[2]
    sess = new_session("u2net")  # النموذج يُنزّل مرة واحدة ثم يعمل محلياً
    im = Image.open(src).convert("RGBA")
    out = remove(im, session=sess)
    out.save(dst)
    print("saved:", dst, out.size)

if __name__ == "__main__":
    main()
