import settings
import json,random
r=json.load(open("data/candidates_228.json")); random.seed(20261222)
r.sort(key=lambda x:(x["cik"],x["filed"])); random.shuffle(r)
seen=set();A=[];B=[]
for x in r:
    if x["cik"] in seen: continue
    t=A if x["lab"] in("Q1","Q3") else B
    if len(t)<25: t.append(x); seen.add(x["cik"])
s=A+B
for i,x in enumerate(s):
    x["id"]=i+1; x["url"]=f"https://www.sec.gov/Archives/edgar/data/{int(x['cik'])}/{x['adsh'].replace('-','')}/{x['doc']}"
    print(i+1,x["lab"],x["filed"],x["name"],x["exch"],x["next"] and x["next"][0],x["url"].replace("https://www.sec.gov/Archives/edgar/data/",""))
json.dump(s,open("work/sample.json","w"))
