import json, glob, re, csv, os, collections
sp = r"C:\Users\mateu\AppData\Local\Temp\claude\C--Users-mateu-OneDrive-Documents-UTFPR-2-Semestre-Engenharia-de-Software-Empirica\95740528-57f6-48e1-ade9-e9156f613628\scratchpad\opus"
ev = r"C:\Users\mateu\OneDrive\Documents\UTFPR\2-Semestre\Engenharia-de-Software-Empirica\Artigo-1\evidencias\etapa-1"

def norm(s):
    s = s.lower().replace("\u00ad", "").replace("-\n", "")
    s = re.sub(r"[\W_]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()

rows = []
for f in sorted(glob.glob(sp + r"\saidas2\pair*.json"), key=lambda p: int(re.search(r"pair(\d+)", p).group(1))):
    for d in json.load(open(f, encoding="utf-8")):
        rows.append((os.path.basename(f), d))
sonn = {r["id"]: r for r in csv.DictReader(open(ev + r"\triagem-etapa-1.csv", encoding="utf-8-sig"))}
agy = {r["id"]: r for r in csv.DictReader(open(ev + r"\triagem-agy\leitura-agy.csv", encoding="utf-8-sig"))}
op1 = {r["id"]: r for r in csv.DictReader(open(sp + r"\triagem-etapa-1-opus.csv", encoding="utf-8-sig"))}
final15 = {r["id"] if "id" in r else r.get("ordem") for r in csv.DictReader(open(ev + r"\incluidos-final.csv", encoding="utf-8-sig"))}
print("colunas incluidos-final:", list(csv.DictReader(open(ev + r"\incluidos-final.csv", encoding="utf-8-sig")).fieldnames))

out = []
nok = 0
stat = []
for pf, d in rows:
    i = re.match(r"(ieee|acm)-\d+", d["arquivo"]).group(0)
    txt = norm(open(sp + r"\full\\" + d["arquivo"], encoding="utf-8").read())
    segs = re.findall(r'["\u201c\u2018\']([^"\u201d\u2019]{12,}?)["\u201d\u2019\']', d["evidencia"])
    frags = [f for sg in segs for f in re.split(r"\.\.\.|\u2026|\[\.\.\.\]", sg) if len(f.split()) >= 4]
    if not frags:
        status = "sem aspas"; ok = False
    else:
        hit = [norm(f) in txt for f in frags]
        ok = all(hit); status = "achada" if ok else ("parcial" if any(hit) else "não achada")
    nok += ok
    stat.append(status)
    a = agy.get(i)
    out.append(dict(id=i, arquivo=d["arquivo"], decisao_opus=d["decisao"], codigo_opus=d["codigo"], motivo_opus=d["motivo"],
                    estilo_alvo_opus=d["estilo_alvo"], modelos_opus=d["modelos"], evidencia_opus=d["evidencia"], evidencia_no_texto=status,
                    etapa1_opus=op1[i]["decisao_opus"], etapa1_sonnet=sonn[i]["decisao"],
                    decisao_agy=(a["agy"] if a else ""), motivo_agy=(a["motivo_agy"] if a else ""), saida=pf))
print("entradas:", len(out), collections.Counter(stat))
for o in out:
    if o["evidencia_no_texto"]!="achada": print("  ",o["evidencia_no_texto"],end=" "); print("  NÃO ACHADA:", o["id"], "|", o["evidencia_opus"][:110])
w = csv.DictWriter(open(sp + r"\texto-completo-opus.csv", "w", encoding="utf-8-sig", newline=""), fieldnames=out[0].keys())
w.writeheader(); w.writerows(out)
print("Opus texto completo:", dict(collections.Counter(o["decisao_opus"] for o in out)))
print("\nid | agy | opus | etapa1 sonnet | etapa1 opus")
for o in out:
    print(o["id"], "|", o["decisao_agy"] or "(sem agy)", "|", o["decisao_opus"], o["codigo_opus"], "|", o["etapa1_sonnet"], "|", o["etapa1_opus"])
