import settings
import json,collections,datetime as d
h=json.load(open("work/hits.json")); D=d.date.fromisoformat
H=collections.defaultdict(set)
for v in h.values():
    if v["file_type"] in("10-Q","10-K","10-K/A","10-Q/A"): H[v["ciks"][0]].add(v["adsh"])
res=[];cnt=collections.Counter()
for c,hs in H.items():
    j=json.load(open(f"work/sub/{c}.json")); r=j["filings"]["recent"]
    per=sorted((r["filingDate"][i],r["reportDate"][i],r["form"][i],r["accessionNumber"][i],r["primaryDocument"][i]) for i in range(len(r["form"])) if r["form"][i] in("10-Q","10-K","10-KT") and r["reportDate"][i])
    # Q number since last 10-K
    q=None;seq=[]
    for p in per:
        if p[2]!="10-Q": q=0; seq.append((p,"FY"))
        else:
            if q is not None:q+=1
            seq.append((p,f"Q{q}" if q else "?"))
    for i,(p,lab) in enumerate(seq):
        if p[3] in hs:
            # clean window: 4 prior periodic reports, all inside the search window, none a hit
            pr=seq[max(0,i-4):i]
            if len(pr)<4 or pr[0][0][0]<"2022-01-01": 
                cnt["no clean history"]+=1; break_=False
                continue
            if any(x[0][3] in hs for x in pr): continue
            nxt=seq[i+1] if i+1<len(seq) else None
            res.append(dict(cik=c,name=j["name"],tick=j["tickers"],exch=j["exchanges"],lab=lab,filed=p[0],period=p[1],form=p[2],adsh=p[3],doc=p[4],next=nxt and nxt[0],nextlab=nxt and nxt[1],prev=pr[-1][0]))
print(len(H),cnt,len(res)); print(collections.Counter(x["lab"] for x in res))
json.dump(res,open("work/candidates_rebuilt.json","w"))
