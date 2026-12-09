import json, csv, collections
sp = r"C:\Users\mateu\AppData\Local\Temp\claude\C--Users-mateu-OneDrive-Documents-UTFPR-2-Semestre-Engenharia-de-Software-Empirica\95740528-57f6-48e1-ade9-e9156f613628\scratchpad\opus"
ev = r"C:\Users\mateu\OneDrive\Documents\UTFPR\2-Semestre\Engenharia-de-Software-Empirica\Artigo-1\evidencias\etapa-1"
L = lambda p: {d["id"]: d for d in json.load(open(p, encoding="utf-8"))}
oA, oB, arb = L(sp + r"\judgeA.json"), L(sp + r"\judgeB.json"), L(sp + r"\arbitragem.json")
lista = {d["id"]: d for d in json.load(open(sp + r"\lista.json", encoding="utf-8"))}
son = {r["id"]: r for r in csv.DictReader(open(ev + r"\triagem-etapa-1.csv", encoding="utf-8-sig"))}
rows = []
for i in oA:
    if oA[i]["decisao"] == oB[i]["decisao"]:
        d, c, m, o = oA[i]["decisao"], oA[i]["codigo"], oA[i]["motivo"], "concordância"
        if oA[i]["codigo"] != oB[i]["codigo"]: c = f'{oA[i]["codigo"]}/{oB[i]["codigo"]}'
    else:
        d, c, m, o = arb[i]["decisao"], arb[i]["codigo"], arb[i]["motivo"], "arbitrado"
    s = son[i]
    rows.append(dict(id=i, titulo=lista[i]["title"], opus_A=f'{oA[i]["decisao"]} {oA[i]["codigo"]}',
                     opus_B=f'{oB[i]["decisao"]} {oB[i]["codigo"]}', decisao_opus=d, codigo_opus=c, origem_opus=o,
                     motivo_opus=m, decisao_sonnet=s["decisao"], codigo_sonnet=s["codigo"], origem_sonnet=s["origem"]))
w = csv.DictWriter(open(sp + r"\triagem-etapa-1-opus.csv", "w", encoding="utf-8-sig", newline=""), fieldnames=rows[0].keys())
w.writeheader(); w.writerows(rows)
print("Opus final:", dict(collections.Counter(r["decisao_opus"] for r in rows)))
print("Sonnet final:", dict(collections.Counter(r["decisao_sonnet"] for r in rows)))
print("origem opus:", dict(collections.Counter(r["origem_opus"] for r in rows)))
tab = collections.Counter((r["decisao_sonnet"], r["decisao_opus"]) for r in rows)
for k, v in sorted(tab.items()): print("Sonnet", k[0], "-> Opus", k[1], v)
print("DIFERENTES:")
for r in rows:
    if r["decisao_sonnet"] != r["decisao_opus"]:
        print(r["id"], "| Sonnet:", r["decisao_sonnet"], r["codigo_sonnet"], "| Opus:", r["decisao_opus"], r["codigo_opus"], "|", r["titulo"][:70])
son35 = {i for i, r in son.items() if r["decisao"] in ("incluir", "talvez")}
op35 = {r["id"] for r in rows if r["decisao_opus"] in ("incluir", "talvez")}
print("Sonnet inc+talvez:", len(son35), "Opus inc+talvez:", len(op35), "união:", len(son35 | op35), "só Opus:", sorted(op35 - son35), "só Sonnet:", sorted(son35 - op35))
json.dump(sorted(son35 | op35), open(sp + r"\uniao.json", "w"))
