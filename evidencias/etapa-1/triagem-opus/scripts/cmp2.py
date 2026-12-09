import csv, collections
ev=r"C:\Users\mateu\OneDrive\Documents\UTFPR\2-Semestre\Engenharia-de-Software-Empirica\Artigo-1\evidencias\etapa-1"
R=list(csv.DictReader(open("texto-completo-opus.csv",encoding="utf-8-sig")))
fin={r["id"] for r in csv.DictReader(open(ev+r"\incluidos-final.csv",encoding="utf-8-sig"))}
print("final15:",len(fin))
op={r["id"]:r["decisao_opus"] for r in R}
ag={r["id"]:r["decisao_agy"].split()[0] for r in R if r["decisao_agy"]}
com=[i for i in ag]
def three(x): return {"incluir":"I","excluir":"E","talvez":"T"}[x]
ct=collections.Counter((three(ag[i]),three(op[i])) for i in com)
print("n com agy:",len(com),"agy x opus (I/E/T):",dict(ct))
agree=sum(ag[i]==op[i] for i in com); print("concordância",agree,"/",len(com))
# kappa
a=[ag[i] for i in com]; o=[op[i] for i in com]; n=len(a)
po=agree/n; ca=collections.Counter(a); co=collections.Counter(o); pe=sum(ca[k]*co[k] for k in set(ca)|set(co))/n**2
print("kappa",round((po-pe)/(1-pe),2))
print("Opus incluídos:",sum(v=="incluir" for v in op.values()),"| agy incluídos:",sum(v=="incluir" for v in ag.values()))
inc_op={i for i,v in op.items() if v=="incluir"}; inc_ag={i for i,v in ag.items() if v=="incluir"}
print("só Opus (vs agy):",sorted(inc_op-inc_ag)); print("só agy:",sorted(inc_ag-inc_op))
print("final15 que Opus incluiu:",len(fin&inc_op),"não incluiu:",sorted(fin-inc_op))
print("Opus incluiu e fora do final15:",sorted(inc_op-fin))
e1={r["id"]:r["etapa1_opus"] for r in R}
pas=[i for i in op if e1[i] in("incluir","talvez")]
print("pipeline Opus ponta a ponta: passou etapa1",len(pas),"->incluídos etapa2",sum(op[i]=="incluir" for i in pas),sorted(i for i in pas if op[i]=="incluir"))
# final15 fora do stage1 opus
print("final15 que não passaram na etapa 1 Opus:",sorted(i for i in fin if e1.get(i) not in("incluir","talvez")))

