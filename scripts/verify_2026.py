#!/usr/bin/env python3
"""Verification for the 2026 paper numericals. Output saved to 2026_verify_output.txt"""
import itertools, functools

print("=== Q5a semaphore: 20 P and 12 V, largest initial S that still blocks at least one P ===")
def can_avoid_block(s, nP=20, nV=12):
    # DP over (p done, v done): value = s + v - p; a P is allowed without blocking only if value >= 1
    @functools.lru_cache(None)
    def go(p, v):
        if p == nP and v == nV: return True
        ok = False
        if v < nV: ok |= go(p, v+1)
        if p < nP and s + v - p >= 1: ok |= go(p+1, v)
        return ok
    return go(0, 0)
def must_block_every_order(s): return not can_avoid_block(s)
def some_order_blocks(s, nP=20, nV=12):
    # order with all P first blocks iff s < nP
    return s < nP
print("largest S where EVERY ordering leaves a P blocked:", max(s for s in range(0, 40) if must_block_every_order(s)))
print("largest S where SOME ordering blocks a P:", max(s for s in range(0, 40) if some_order_blocks(s)))
for s in (7, 8): print(f" S={s}: ordering exists with no blocked P? {can_avoid_block(s)}; final value if none blocked = {s+12-20}")

print("\n=== Q5b priority scheduling (1 = highest) ===")
P = [("P0",0,5,3),("P1",2,7,1),("P2",6,3,4),("P3",7,5,2),("P4",10,3,1),("P5",11,4,4)]
def np_priority(P):
    t=0; done=[]; rem=list(P); gantt=[]; res={}
    while rem:
        ready=[p for p in rem if p[1]<=t]
        if not ready:
            t=min(p[1] for p in rem); continue
        p=min(ready,key=lambda x:(x[3],x[1]))
        rem.remove(p); gantt.append((t,t+p[2],p[0])); t+=p[2]; res[p[0]]=(t, t-p[1], t-p[1]-p[2])
    return gantt,res
def pre_priority(P):
    t=0; rem={p[0]:p[2] for p in P}; gantt=[]; comp={}
    while rem:
        ready=[p for p in P if p[0] in rem and p[1]<=t]
        if not ready: t=min(p[1] for p in P if p[0] in rem); continue
        p=min(ready,key=lambda x:(x[3],x[1]))
        nxt=[q[1] for q in P if q[0] in rem and q[1]>t]
        run=1
        if gantt and gantt[-1][2]==p[0] and gantt[-1][1]==t: gantt[-1]=(gantt[-1][0],t+run,p[0])
        else: gantt.append((t,t+run,p[0]))
        rem[p[0]]-=1; t+=1
        if rem[p[0]]==0: del rem[p[0]]; comp[p[0]]=t
    res={p[0]:(comp[p[0]],comp[p[0]]-p[1],comp[p[0]]-p[1]-p[2]) for p in P}
    return gantt,res
for name,fn in (("NON-PREEMPTIVE",np_priority),("PREEMPTIVE",pre_priority)):
    g,r=fn(P); print(name); print(" Gantt:", " | ".join(f"{a}-{b}:{n}" for a,b,n in g))
    for p in P: c,tat,wt=r[p[0]]; print(f"  {p[0]} completion={c} TAT={tat} WT={wt}")
    print(f"  avg TAT={sum(v[1] for v in r.values())/6:.3f} avg WT={sum(v[2] for v in r.values())/6:.3f}")

print("\n=== Q5c worst fit ===")
holes=[200,400,600,500,300,250]; procs=[357,210,468,491]
for pr in procs:
    i=max(range(len(holes)),key=lambda k:holes[k])
    if holes[i]>=pr:
        print(f" P{pr}: largest hole {holes[i]} KB (index {i+1}) -> leftover {holes[i]-pr}"); holes[i]-=pr
    else: print(f" P{pr}: largest hole {holes[i]} KB < {pr} -> cannot be allocated")
    print("   holes now:",holes)
print(" total free:",sum(holes))

print("\n=== Q5d frames ===")
mem=2**30; page=4*1024; print(" frames =",mem//page,"= 2^%d"%((mem//page).bit_length()-1), "; offset bits =", (page-1).bit_length(), "; frame number bits =", (mem//page-1).bit_length())

print("\n=== Q6a/Q7a LRU, and FIFO for Belady ===")
ref=[1,2,3,4,1,2,5,1,2,3,4,5]
def lru(ref,n):
    fr=[]; faults=0; rows=[]
    for x in ref:
        hit=x in fr
        if hit: fr.remove(x); fr.append(x)
        else:
            faults+=1
            if len(fr)==n: fr.pop(0)
            fr.append(x)
        rows.append((x,list(fr),"hit" if hit else "fault"))
    return faults,rows
def fifo(ref,n):
    fr=[]; faults=0
    for x in ref:
        if x not in fr:
            faults+=1
            if len(fr)==n: fr.pop(0)
            fr.append(x)
    return faults
for n in (4,3):
    f,rows=lru(ref,n); print(f" LRU {n} frames: {f} faults (LRU order, least recent first)")
    for x,fr,h in rows: print(f"   {x}: {fr} {h}")
print(" FIFO faults:",{n:fifo(ref,n) for n in (3,4)}, " LRU faults:",{n:lru(ref,n)[0] for n in (3,4)})
print(" LRU faults for frames 1..7:",[lru(ref,n)[0] for n in range(1,8)])
print(" FIFO faults for frames 1..7:",[fifo(ref,n) for n in range(1,8)])

print("\n=== Q6b SSTF, Q7b FCFS (head 42 moving up) ===")
req=[71,23,40,27,56,33,69,13,85,42,12,60]
def fcfs(h,req):
    order=list(req); t=0; p=h
    for r in order: t+=abs(r-p); p=r
    return order,t
def sstf(h,req,up=True):
    rem=list(req); order=[]; t=0; p=h
    while rem:
        m=min(abs(r-p) for r in rem)
        c=[r for r in rem if abs(r-p)==m]
        if len(c)>1: print("  tie at",p,c)
        r=sorted(c, key=lambda x:(x<p))[0] if up else c[0]
        t+=m; p=r; rem.remove(r); order.append(r)
    return order,t
o,t=sstf(42,req); print(" SSTF order:",o,"total cylinders =",t,"-> time =",t,"ms")
o,t=fcfs(42,req); print(" FCFS order:",o,"total cylinders =",t,"-> time =",t,"ms")
print(" FCFS per-move:",[abs(b-a) for a,b in zip([42]+req,req)])
o,t=sstf(42,req); print(" SSTF per-move:",[abs(b-a) for a,b in zip([42]+o,o)])

def scan_like(h,req,maxc=99,up=True):
    lo=sorted(r for r in req if r<h); hi=sorted(r for r in req if r>=h)
    if up: return (maxc-h)+(maxc-(lo[0] if lo else maxc))
    return h+( (hi[-1] if hi else 0))
print("\n=== Q3a spread example: head at 50, 6 requests, cylinders 0..99 ===")
def alg_totals(h,req):
    f=fcfs(h,req)[1]; s=sstf(h,req)[1]
    lo=sorted(r for r in req if r<h); hi=sorted(r for r in req if r>=h)
    look_up=(hi[-1]-h if hi else 0)+((hi[-1] if hi else h)-(lo[0] if lo else h))
    scan_up=(99-h)+(99-(lo[0] if lo else 99))
    return f,s,look_up,scan_up
cl=[52,48,55,45,53,47]; sc=[5,95,20,80,35,65]
for nm,r in (("clustered",cl),("scattered",sc)):
    f,s,l,sc_=alg_totals(50,r); print(f" {nm} {r}: FCFS={f} SSTF={s} LOOK(up first)={l} SCAN(up first)={sc_}  spread(max-min)={max(r)-min(r)}")

print("\n=== Q4a allocation vs disk scheduling: 8 blocks of one file, head at 50 ===")
contig=[60,61,62,63,64,65,66,67]; scat=[12,87,33,71,5,94,48,60]
f1=fcfs(50,contig)[1]; f2=fcfs(50,scat)[1]; s2=sstf(50,scat)[1]
print(" contiguous (cyl 60..67) FCFS =",f1,"; SSTF =",sstf(50,contig)[1])
print(" scattered (index-style, all addresses known up front):",scat," FCFS =",f2," SSTF =",s2)
print(" linked allocation: next address unknown until the block is read, so requests arrive one at a time and the order is forced = FCFS =",f2)

print("\n=== Q8e symmetric keys N(N-1)/2 ===")
for n in (2,5,10,100,1000): print(f" N={n}: {n*(n-1)//2}")
