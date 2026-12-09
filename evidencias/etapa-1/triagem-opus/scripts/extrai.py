import sys, os, glob
from pypdf import PdfReader

src, dst = sys.argv[1], sys.argv[2]
os.makedirs(dst, exist_ok=True)
for f in sorted(glob.glob(os.path.join(src, "*.pdf"))):
    out = os.path.join(dst, os.path.basename(f)[:-4] + ".txt")
    try:
        r = PdfReader(f)
        parts = [f"[[PÁGINA {i+1}]]\n" + (p.extract_text() or "") for i, p in enumerate(r.pages)]
        open(out, "w", encoding="utf-8").write("\n".join(parts))
        print(os.path.basename(f), len(r.pages), sum(len(p) for p in parts))
    except Exception as e:
        print("ERRO", f, e)
