import settings
import json,csv,sys,statistics as st
S={x["id"]:x for x in json.load(open("work/sample.json"))};R={r["id"]:r for r in json.load(open("work/res.json"))}
for i,x in enumerate(json.load(open("work/rest.json"))): x["id"]=i+51; S[i+51]=x
# Entered by hand from an AI-assisted reading of each filing and release, not computed.
# The numbers are company ids; they match data/candidates_228.json only.
A=[1,2,3,6,7,9,12,14,16,17,19,20,21,23]; B=[56,58,59,62,63,64,66,67,69,70,71,73,75,76,77,80,81,86,87]
why={4:"blank-check company",10:"blank-check company",22:"blank-check company",5:"doubt alleviated",8:"no doubt found",18:"no current doubt",11:"warned earlier (merger proxy)",13:"warned earlier",15:"warned earlier",24:"warned earlier",25:"warned earlier",
51:"already in Chapter 11",52:"warned earlier",53:"no doubt stated",54:"already announced dissolution",55:"warned earlier",57:"warned earlier",60:"no doubt stated",61:"warned earlier",65:"no doubt stated",68:"warned earlier",72:"warned earlier",74:"warned earlier",78:"earlier filing uses the words",79:"earlier filing uses the words",82:"blank-check company, warned earlier",83:"warned earlier",84:"warned days earlier in late-filing notice",85:"blank-check company, warned earlier"}
none={12,56,64,69,70}
rel={i:"no mention" for i in A+B if i not in none}; rel.update({21:"generic mention only",76:"generic mention only",67:"states substantial doubt"}); rel.update({i:"no earnings release found" for i in none})
run={1:"",2:"into Q4 2026",3:"into 2026 (conditional)",6:"into H2 2024",7:"into Q2 2026",9:"into H2 2026",14:"",16:"into Sep 2024",17:"",19:"through Q3 2024",20:"into Q3 2026",21:"through late 2024",23:"",58:"into Q3 2026",59:"through end of 2024 (with planned transactions)",62:"",63:"into Q3 2024",66:"into Q2 2026",67:"into Q1 2026 (conditional)",71:"into Q1 2026",73:"into Q2 2024",75:"",76:"into Q4 2026",77:"into late 2024",80:"into Q2 2026",81:"into Q2 2024",86:"",87:"into Q4 2026"}
P={i:x["pr"][0] for i,x in S.items() if x.get("pr")}
gone={2,14,16,17,66,75}
Q=[i for i in S if S[i]["lab"] in("Q1","Q3")]
assert len(Q)==62 and set(Q)==set(A+B)|set(why)&set(Q) and not set(A+B)&set(why)
w=csv.writer(open(sys.argv[1],"w",newline="")); w.writerow(["id","company","quarter","filed","next_report","days_to_next_report","included","exclusion_reason","release_wording","release_cash_runway","warning_words_absent_from_next_report","filing_url","release_url"])
for i in sorted(Q):
    x=S[i];c=i in A+B; dl=x.get("delay",R[i]["delay"] if i in R else "")
    w.writerow([i,x["name"],x["lab"],x["filed"],x["next"][0] if x["next"] else "",dl,"yes" if c else "no",why.get(i,""),rel.get(i,""),run.get(i,"") or ("none given" if i in run else ""),("yes" if i in gone else "no") if c else "",x["url"],P.get(i,"") if c else ""])
import collections
print(len(A+B),collections.Counter(rel.values())); nm=[i for i in rel if rel[i]=="no mention"]; print(len(nm),"with runway",sum(bool(run[i]) for i in nm))
d=[R[i]["delay"] if i in R else S[i]["delay"] for i in A+B];print(st.median(d),len(gone),collections.Counter(S[i]["lab"] for i in A+B))
print(collections.Counter(why[i] for i in Q if i in why))
