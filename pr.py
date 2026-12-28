from settings import SEC_USER_AGENT as UA
import json,time,urllib.request,urllib.parse,datetime as d
from concurrent.futures import ThreadPoolExecutor
S=json.load(open("work/sample.json"))
def f(i):
    x=S[i-1];dt=d.date.fromisoformat(x["filed"])
    k=dict(q='"financial results" OR "corporate update"',ciks=x["cik"],forms="8-K",dateRange="custom",startdt=dt-d.timedelta(7),enddt=dt+d.timedelta(2))
    h=None
    for t in range(6):
      try:
        time.sleep(.5+t); h=json.load(urllib.request.urlopen(urllib.request.Request("https://efts.sec.gov/LATEST/search-index?"+urllib.parse.urlencode(k),headers={"User-Agent":UA}),timeout=60))["hits"]["hits"]; break
      except Exception: pass
    if h is None: return i,"FAILED"
    return i,[(z["_source"]["file_type"],"https://www.sec.gov/Archives/edgar/data/%d/%s"%(int(x["cik"]),z["_id"].replace("-","",2).replace(":","/"))) for z in h]
with ThreadPoolExecutor(4) as p:
    for r in p.map(f,[1,2,3,6,7,9,14,16,17,19,20,23]): print(*r)
