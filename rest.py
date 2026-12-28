from settings import SEC_USER_AGENT as UA
import json,time,urllib.parse,urllib.request,datetime as d
from concurrent.futures import ThreadPoolExecutor
H=json.load(open("work/hits.json")); hit={v["adsh"] for v in H.values()}
C=[x for x in json.load(open("data/candidates_228.json")) if x["lab"] in("Q1","Q3")]
done={x["adsh"] for x in json.load(open("work/sample.json"))}
C=[x for x in C if x["adsh"] not in done]; C.sort(key=lambda x:(x["cik"],x["filed"]))
D=d.date.fromisoformat
def q(**k):
    for i in range(7):
        try: time.sleep(.5); return json.load(urllib.request.urlopen(urllib.request.Request("https://efts.sec.gov/LATEST/search-index?"+urllib.parse.urlencode(k),headers={"User-Agent":UA}),timeout=60))["hits"]["hits"]
        except Exception as e: err=e; time.sleep(i+1)
    raise err
def one(x):
    c=x["cik"];f=D(x["filed"]);r=json.load(open(f"work/sub/{c}.json"))["filings"]["recent"]
    prior=[(z["_source"]["file_date"],z["_source"]["file_type"]) for z in q(q='"substantial doubt"',ciks=c,dateRange="custom",startdt=f-d.timedelta(430),enddt=f-d.timedelta(1))]
    K=dict(ciks=c,forms="8-K",dateRange="custom",startdt=f-d.timedelta(7),enddt=f+d.timedelta(3))
    base="https://www.sec.gov/Archives/edgar/data/%d/"%int(c)
    pr=[base+z["_id"].replace("-","",2).replace(":","/") for z in q(q='"financial results" OR "corporate update" OR "business update"',**K) if z["_source"]["file_type"].startswith("EX-99")]
    w8=[z["_id"] for z in q(q='"substantial doubt" OR "going concern"',**K)]
    e202=[r["filingDate"][k] for k in range(len(r["form"])) if r["form"][k]=="8-K" and "2.02" in r["items"][k] and abs((D(r["filingDate"][k])-f).days)<=7]
    nx=None
    if x["next"]: nx=bool(q(q='"substantial doubt"',ciks=c,dateRange="custom",startdt=x["next"][0],enddt=x["next"][0],forms="10-Q,10-K"))
    x.update(url=base+x["adsh"].replace("-","")+"/"+x["doc"],prior=prior,pr=pr,w8=w8,e202=e202,nextSD=nx,delay=(D(x["next"][0])-f).days if x["next"] else None,sic=json.load(open(f"work/sub/{c}.json"))["sicDescription"]); return x
with ThreadPoolExecutor(5) as p: R=list(p.map(one,C))
json.dump(R,open("work/rest.json","w"),indent=1)
for i,x in enumerate(R): print(i+51,x["name"],x["lab"],x["filed"],"delay",x["delay"],"nextSD",x["nextSD"],"\n  prior",[p for p in x["prior"]][:6],"\n  ",x["url"],"\n   PR",x["pr"],"w8",x["w8"],"2.02",x["e202"])
