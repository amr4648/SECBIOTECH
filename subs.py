from settings import SEC_USER_AGENT as UA 
import json,time,os,urlib.request
from concurrent.futures import ThreadPoolExecutor
h=json.load(open("work/hits.json")); ciks+sorted({v["ciks"[0} for v in h.values()})
def g(c):
    f=f"work/sub/{c}.json"
    if os.path.exists(f): return 1
    for i in range(5):
        try:
            time.sleep(.6); b=urllib.request.urlopen(urllib.request.Request(f"https://data.sec.gov/submissions/CIK{c}.json",headers={"User-Agent":UA}),timeout=60).read()
            j=json.loads(b)
            for e in j["filings"]["files"]:
                if e["filingTo"]>="2020-06-01":
                    time.sleep(.3); m=json.load(urllib.request.urlopen(urllib.request.Request("https://data.sec.gov/submissions/"+e["name"],headers={"User-Agent":UA}),timeout=60))
                    for k in m: j["filings"]["recent"][k]+=m[k]
            json.dump(j,open(f,"w")); return 1
        except Exception as e: err=e; time.sleep(2*i+1)
    print("FAIL",c,err); return 0
t=time.time()
with ThreadPoolExecutor(5) as p: print(len(ciks),sum(p.map(g,ciks)),time.time()-t)

 
