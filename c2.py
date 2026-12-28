from settings import SEC_USER_AGENT as UA
import json,datetime as d,time,urllib.parse,urllib.request,csv,statistics as st
S=json.load(open("work/sample.json")); R={r["id"]:r for r in json.load(open("work/res.json"))}
# Entered by hand after reading the filings.
clean=[1,2,3,6,7,9,12,14,16,17,19,20,21,23]
def q(**k):
    for i in range(5):
        try: time.sleep(.3); return json.load(urllib.request.urlopen(urllib.request.Request("https://efts.sec.gov/LATEST/search-index?"+urllib.parse.urlencode(k),headers={"User-Agent":UA}),timeout=60))["hits"]["hits"]
        except Exception as e: err=e; time.sleep(2*i+1)
    raise err
for i in clean:
    x=S[i-1]; f=d.date.fromisoformat(x["filed"]); r=json.load(open(f"work/sub/{x['cik']}.json"))["filings"]["recent"]
    pr=[(r["filingDate"][k],r["items"][k]) for k in range(len(r["form"])) if r["form"][k]=="8-K" and "2.02" in r["items"][k] and abs((d.date.fromisoformat(r["filingDate"][k])-f).days)<=7]
    nx=q(q='"substantial doubt"',ciks=x["cik"],dateRange="custom",startdt=x["next"][0],enddt=x["next"][0],forms="10-Q,10-K")
    run=q(q='"going concern" OR "runway" OR "sufficient to fund" OR "fund operations" OR "fund its operations"',ciks=x["cik"],forms="8-K",dateRange="custom",startdt=f-d.timedelta(3),enddt=f+d.timedelta(3))
    print(i,x["name"],x["filed"],R[i]["delay"],"| earnings 8-K",pr,"| next mentions SD",[z["_source"]["file_type"] for z in nx],"| runway words",[z["_id"] for z in run])
print(st.median(R[i]["delay"] for i in clean))
c=json.load(open("data/candidates_228.json")); print(len(c),len({x['cik'] for x in c}))
