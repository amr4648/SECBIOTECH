from settings import SEC_USER_AGENT as UA
import json,time,urllib.parse,urllib.request,datetime as d,statistics as st
from concurrent.futures import ThreadPoolExecutor
S=json.load(open("work/sample.json")); H=json.load(open("work/hits.json")); hit={v["adsh"] for v in H.values()}
# Entered by hand after reading the 25 Q1/Q3 filings.
real=[1,2,3,6,7,9,11,12,13,14,15,16,17,19,20,21,23,24,25]
D=d.date.fromisoformat
def q(**k):
    for i in range(6):
        try: time.sleep(.5); return json.load(urllib.request.urlopen(urllib.request.Request("https://efts.sec.gov/LATEST/search-index?"+urllib.parse.urlencode(k),headers={"User-Agent":UA}),timeout=60))["hits"]["hits"]
        except Exception as e: err=e; time.sleep(2*i+1)
    raise err
def one(i):
    x=S[i-1]; c=x["cik"]; f=D(x["filed"]); r=json.load(open(f"work/sub/{c}.json"))["filings"]["recent"]
    prior=[(z["_source"]["file_date"],z["_source"]["file_type"]) for z in q(q='"substantial doubt"',ciks=c,dateRange="custom",startdt=f-d.timedelta(430),enddt=f-d.timedelta(1))]
    end=D(x["next"][0]) if x["next"] else None
    e2=(end or f+d.timedelta(150))
    pr8=[(z["_source"]["file_date"],z["_source"]["file_type"]) for z in q(q='"substantial doubt" OR "going concern"',forms="8-K",ciks=c,dateRange="custom",startdt=f-d.timedelta(5),enddt=e2)]
    L=[(r["filingDate"][k],r["form"][k],r["items"][k]) for k in range(len(r["form"])) if x["filed"]<r["filingDate"][k]<str(e2)]
    off=[l[:2] for l in L if l[1].startswith("424B") or l[1] in("S-1","S-3","D") or "3.02" in l[2]]
    dist=[l for l in L if any(t in l[2] for t in("1.03","2.04","3.01","2.05"))]
    return dict(id=i,name=x["name"],lab=x["lab"],filed=x["filed"],next=x["next"] and x["next"][0],delay=end and (end-f).days,next_warn=bool(x["next"] and x["next"][3] in hit),prior=prior,pr8=pr8,off=off,dist=dist)
with ThreadPoolExecutor(4) as p: R=list(p.map(one,real))
json.dump(R,open("work/res.json","w"),indent=1)
for r in R: print(r["id"],r["name"][:24],r["lab"],r["filed"],r["next"],r["delay"],"nextwarn",r["next_warn"],"\n   prior",r["prior"],"\n   8K",r["pr8"],"\n   offer",r["off"],"\n   distress",r["dist"])
dl=[r["delay"] for r in R if r["delay"]]; print("n",len(dl),"median",st.median(dl),min(dl),max(dl))
