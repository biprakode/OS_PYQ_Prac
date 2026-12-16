"""Generate slot-based page-replacement trace tables and substitute {{TBL:key}} placeholders in the Wave 3 answer files.
Cross-checks fault counts against wave3_verify.sim()."""
import re, pathlib, importlib.util, io, contextlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("v", ROOT/"scripts"/"wave3_verify.py")
# import only the sim() function without re-running the report prints
src = (ROOT/"scripts"/"wave3_verify.py").read_text().split('print("="*70')[0]
ns = {}; exec(src, ns); sim = ns["sim"]

def S(s): return s.replace(","," ").split()
STR = {
 "2025-Q4c": "A1 B2 C3 D4 A1 B2 E5 A1 B2 C3 D4 E5".split(),
 "2024-Q5A": S("7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1"),
 "2024-Q6A": S("1 2 3 4 2 1 5 6 2 1 2 3 7 6 3 2 1 2 3 6"),
 "2023-Q5A": "A1 B2 C3 D4 A1 B2 E5 A1 B2 C3 D4 E5".split(),
 "2021-Q1a": S("25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25"),
 "2021-Q2a": S("25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25"),
 "2019-Q1a": S("5,6,7,8,9,5,6,7,1,2,5,6,7,1,2,8,9,1,2,5"),
 "2019-Q2a": S("3,2,1,0,3,2,4,3,2,1,0,4,2,3,2,1,0,4"),
}
def table(ref, n, policy):
    slots=[None]*n; last=[-1]*n; ptr=0; cols=[]; res=[]; faults=0
    for t,x in enumerate(ref):
        if x in slots:
            i=slots.index(x); last[i]=t; res.append("hit")
        else:
            faults+=1; res.append("**F**")
            if None in slots: i=slots.index(None)
            elif policy=="FIFO": i=ptr; ptr=(ptr+1)%n
            else: i=min(range(n),key=lambda k:last[k])
            if slots[i] is None and policy=="FIFO": ptr=(ptr+1)%n
            slots[i]=x; last[i]=t
        cols.append(list(slots))
    f,h,_=sim(ref,n,policy); assert f==faults, (policy,n,f,faults)
    hdr="| frame | "+" | ".join(ref)+" |"; sep="|---|"+"---|"*len(ref)
    rows=[f"| F{r+1} | "+" | ".join("" if c[r] is None else c[r] for c in cols)+" |" for r in range(n)]
    rows.append("| result | "+" | ".join(res)+" |")
    return "\n".join([hdr,sep]+rows), faults, len(ref)-faults

def render(key):
    qid, pol, n = key.rsplit("-",2) if key.count("-")==3 else (None,None,None)
    return None
pat = re.compile(r"\{\{TBL:([^:}]+):(FIFO|LRU):(\d+)\}\}")
for f in sorted((ROOT/"answers").glob("wave3_*.md")):
    t = f.read_text()
    def sub(m):
        qid,pol,n = m.group(1),m.group(2),int(m.group(3))
        tb,fa,hi = table(STR[qid],n,pol)
        return tb + f"\n\n*({pol}, {n} frames: {fa} faults / page transfers, {hi} hits, hit ratio = {hi}/{len(STR[qid])} = {hi/len(STR[qid]):.3f})*"
    new = pat.sub(sub,t)
    if new!=t: f.write_text(new); print("filled",f.name, len(pat.findall(t)),"tables")
