import json, csv, collections, sys
sp = r"C:\Users\mateu\AppData\Local\Temp\claude\C--Users-mateu-OneDrive-Documents-UTFPR-2-Semestre-Engenharia-de-Software-Empirica\95740528-57f6-48e1-ade9-e9156f613628\scratchpad"
ev = r"C:\Users\mateu\OneDrive\Documents\UTFPR\2-Semestre\Engenharia-de-Software-Empirica\Artigo-1\evidencias\etapa-1"
L = lambda p: {d["id"]: d for d in json.load(open(p, encoding="utf-8"))}
sA, sB = L(ev + r"\triagem\judgeA.json"), L(ev + r"\triagem\judgeB.json")
oA, oB = L(sp + r"\opus\judgeA.json"), L(sp + r"\opus\judgeB.json")
ids = list(sA)
assert list(oA) == ids == list(oB) == list(sB), "ids diferentes"

def kappa(x, y):
    n = len(x); po = sum(a == b for a, b in zip(x, y)) / n
    cx, cy = collections.Counter(x), collections.Counter(y)
    pe = sum(cx[k] * cy[k] for k in set(cx) | set(cy)) / n**2
    return po, (po - pe) / (1 - pe)

def dec(J): return [J[i]["decisao"] for i in ids]
pares = {"Sonnet A x Sonnet B": (sA, sB), "Opus A x Opus B": (oA, oB),
         "Sonnet A x Opus A": (sA, oA), "Sonnet B x Opus B": (sB, oB),
         "Sonnet A x Opus B": (sA, oB), "Sonnet B x Opus A": (sB, oA)}
for nome, (a, b) in pares.items():
    po, k = kappa(dec(a), dec(b))
    print(f"{nome}: concordância {sum(x==y for x,y in zip(dec(a),dec(b)))}/{len(ids)} = {po:.3f}, kappa {k:.2f}")
for nome, J in [("Sonnet A", sA), ("Sonnet B", sB), ("Opus A", oA), ("Opus B", oB)]:
    print(nome, dict(collections.Counter(dec(J))))

div = [i for i in ids if oA[i]["decisao"] != oB[i]["decisao"]]
print("divergências Opus:", len(div))
json.dump([{"id": i, "titulo": next(d for d in json.load(open(sp + r"\opus\lista.json", encoding="utf-8")) if d["id"] == i)["title"],
            "A": oA[i], "B": oB[i]} for i in div], open(sp + r"\opus\divergencias.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for i in div:
    print(i, "| A:", oA[i]["decisao"], oA[i]["codigo"], "| B:", oB[i]["decisao"], oB[i]["codigo"])
