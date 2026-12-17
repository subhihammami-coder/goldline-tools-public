# -*- coding: utf-8 -*-
"""
عدّة PDF لملفات غولد لاين: دمج، تقسيم، ضغط (مجانية، pypdf)
دمج:     python3 pdf_kit.py merge out.pdf f1.pdf f2.pdf f3.pdf
تقسيم:   python3 pdf_kit.py split file.pdf  # كل صفحة ملف
استخراج: python3 pdf_kit.py extract file.pdf 1 3 5 out.pdf
"""
import sys
from pypdf import PdfWriter, PdfReader

def merge(args):
    out, files = args[0], args[1:]
    w = PdfWriter()
    for f in files:
        w.append(f)
    with open(out, "wb") as fh:
        w.write(fh)
    print("merged:", out)

def split(args):
    r = PdfReader(args[0])
    for i, page in enumerate(r.pages, 1):
        w = PdfWriter(); w.add_page(page)
        out = args[0].replace(".pdf", f"_p{i}.pdf")
        with open(out, "wb") as fh:
            w.write(fh)
        print("saved:", out)

def extract(args):
    src, pages, out = args[0], [int(p) for p in args[1:-1]], args[-1]
    r = PdfReader(src)
    w = PdfWriter()
    for p in pages:
        w.add_page(r.pages[p-1])
    with open(out, "wb") as fh:
        w.write(fh)
    print("saved:", out)

if __name__ == "__main__":
    cmd = sys.argv[1]
    {"merge": merge, "split": split, "extract": extract}[cmd](sys.argv[2:])
