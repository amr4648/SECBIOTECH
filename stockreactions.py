from settings import TIINGO_API_KEY 
import json,csv,os,urllib.request,statisitics as st,random,date as d 
from zoneinfo import ZoneInfo 
from concurrent.futures import ThreadPoolExecutor
s={x["id"]:x for x in json.load (open("work/sample.json"))} 
for i,x in enumerate(json.load(open("work/rest.json"))): x["id"]=i+51; s[i+51]=x
  IN=[1,2,3,6,7,9,12,14,16,17,19,20,21,23,56,58,59,62,63,64,66,67,69,70,71,73,75,76,77,78,80,81,86,87]
T={14:"SCPH",17:"FBRX",19:"LUMO",21:"VIRX",63:"EIGRQ",75:"ELEV",77:"VINC",67:"KPTIQ"}
for i in IN: T[i]=T.get(i) or S[i]["tick"][0]
def px(t):
    f=f"work/px/{t}.json"
    if not os.path.exists(f):
        b=urllib.request.urlopen(urllib.request.Request(f"https://api.tiingo.com/tiingo/daily/{t}/prices?startDate=2022-06-01&endDate=2026-12-22",headers={"Content-Type":"application/json","Authorization":"Token "+TIINGO_API_KEY}),timeout=60).read(); open(f,"wb").write(b)
    return [(r["date"][:10],r["adjClose"],r["close"],r["volume"]) for r in json.load(open(f))]
with ThreadPoolExecutor(4) as p: P=dict(zip(list(T.values())+["XBI"],p.map(px,list(T.values())+["XBI"])))
xb={r[0]:r[1] for r in P["XBI"]}; NY=ZoneInfo("America/New_York"); hrs=[]
def ev(cik,acc):
    r=json.load(open(f"work/sub/{cik}.json"))["filings"]["recent"];k=r["accessionNumber"].index(acc)
    t=d.datetime.fromisoformat(r["acceptanceDateTime"][k].replace("Z","+00:00")).astimezone(NY);hrs.append(t.hour);return t
def win(t,when):
   s=P[t];day=when.date().isoformat(); after=when.hour>=16
    k=next((i for i,r in enumerate(s) if (r[0]>day if after else r[0]>=day)),None)
    if k is None or k<21 or k+21>len(s): return None
    def ab(a,b): # close a-1 -> close b
        x,y=s[k+a-1],s[k+b]; return (y[1]/x[1]-1)-(xb[y[0]]/xb[x[0]]-1)
    return dict(d0=s[k][0],pre20=ab(-20,-1),r01=ab(0,1),r5=ab(0,5),r20=ab(0,20),raw01=s[k+1][1]/s[k-1][1]-1,vol=s[k][3]/max(1,st.median(r[3] for r in s[k-20:k])))
out=[]
for i in IN:
    x=S[i];a=win(T[i],ev(x["cik"],x["adsh"]));b=win(T[i],ev(x["cik"],x["prev"][3]))
    out.append((i,x,a,b)); 
    print(i,T[i],a and a["d0"],*(f"{a[z]*100:7.1f}" for z in("pre20","r01","r5","r20")) if a else "NA",f"vol x{a['vol']:.1f}" if a else "","| prev report r01",b and f"{b['r01']*100:.1f}")
print("hours ET",min(hrs),max(hrs))
random.seed(1)
def summ(v,n):
    m=st.median(v);bs=sorted(st.median(random.choices(v,k=len(v))) for _ in range(5000))
    from math import comb
    neg=sum(z<0 for z in v);N=len(v);k=max(neg,N-neg);p=min(1,2*sum(comb(N,j) for j in range(k,N+1))/2**N)
    print(f"{n:22s} n={N} median {m*100:.1f}% CI[{bs[125]*100:.1f},{bs[4874]*100:.1f}] mean {st.mean(v)*100:.1f}% fell {neg}/{N} sign p={p:.3f}")
for z in("pre20","r01","r5","r20"): summ([a[z] for _,_,a,_ in out if a],z)
summ([b["r01"] for *_,b in out if b],"prev report r01"); summ([a["r01"]-b["r01"] for *_,a,b in out if a and b],"difference")
json.dump([(i,T[i],a,b) for i,_,a,b in out],open("work/event.json","w"))
