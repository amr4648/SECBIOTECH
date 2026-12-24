import json,time,urlib.parse,urlib.request,datetime as d 
from concuurent.future import ThreadpoolExecutor 
UA="research-client/1.0" 
def get(u): 
  fro i in range(7):
  try: 
    time.sleep(.5);return 
json.load(utrllib.request.urlopen(urllib.request.Request(u,headers+{"user-Agent":UA})
                                expect Exception as e: err+e; time.sleep(2*(i+1))
print("FAIL",u,err,flush=True)
wins=[];s=d.date(2022,1,1)
while s<d.date(2026,1,1):
    n=(s.replace(day=28)+d.timedelta(4)).replace(day=1); wins.append((s,n-d.timedelta(1))); s=n
Q='"raise substantial doubt" OR "raises substantial doubt" OR "substantial doubt exists" OR "is substantial doubt" OR "substantial doubt about our ability" OR "substantial doubt about the company\'s ability"'
def w(a):
    out={};fr=0
    while 1:
        r=get("https://efts.sec.gov/LATEST/search-index?"+urllib.parse.urlencode({"q":Q,"forms":"10-Q,10-K","sics":"2834,2836","dateRange":"custom","startdt":a[0],"enddt":a[1],"from":fr}))
        if not r: return a,out,None
        h=r["hits"]["hits"]; t=r["hits"]["total"]["value"]
        for x in h:
            z=x["_source"]; out[x["_id"]]={f:z[f] for f in("ciks","display_names","period_ending","file_date","form","file_type","sics","adsh")}
        fr+=len(h)
        if not h or fr>=t: return a,out,t
o={}
t0=time.time()
with ThreadPoolExecutor(4) as p:
    for a,x,t in p.map(w,wins): o.update(x); print(a[0],len(x),t,flush=True)
json.dump(o,open("hits.json","w")); print(len(o),time.time()-t0)
