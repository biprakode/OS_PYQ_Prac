"""Wave 2 numerical checks: Banker's algorithm, semaphore puzzles, interleavings."""
import itertools
from collections import deque

def need(alloc, mx):
    return {p: [m - a for a, m in zip(alloc[p], mx[p])] for p in alloc}

def safe_seq(alloc, nd, avail, order=None, verbose=False):
    """Banker's safety algorithm. Scans processes in index order each pass (textbook)."""
    work = list(avail); fin = {p: False for p in alloc}; seq = []
    procs = order or list(alloc)
    while len(seq) < len(procs):
        progressed = False
        for p in procs:
            if not fin[p] and all(n <= w for n, w in zip(nd[p], work)):
                if verbose: print(f"   {p}: need {nd[p]} <= work {work} -> run; work becomes ", end="")
                work = [w + a for w, a in zip(work, alloc[p])]
                if verbose: print(work)
                fin[p] = True; seq.append(p); progressed = True
        if not progressed: break
    return (len(seq) == len(procs)), seq, work

def request(alloc, mx, avail, p, req):
    nd = need(alloc, mx)
    if any(r > n for r, n in zip(req, nd[p])): return "exceeds claim", None
    if any(r > a for r, a in zip(req, avail)): return "must wait (not available)", None
    a2 = {k: list(v) for k, v in alloc.items()}
    a2[p] = [x + r for x, r in zip(a2[p], req)]
    av2 = [a - r for a, r in zip(avail, req)]
    nd2 = need(a2, mx)
    ok, seq, _ = safe_seq(a2, nd2, av2)
    return ("GRANT (safe)" if ok else "DENY (unsafe)"), seq

print("=== 2025-Q4b and 2023-Q2B (same matrices; 3 free of each of R1,R2,R3) ===")
alloc = {"P0":[1,0,1],"P1":[1,1,2],"P2":[1,0,3],"P3":[2,0,0]}
mx    = {"P0":[4,3,1],"P1":[2,1,4],"P2":[1,3,3],"P3":[5,4,1]}
avail = [3,3,3]
tot = [sum(alloc[p][i] for p in alloc)+avail[i] for i in range(3)]
print("allocated sums:", [sum(alloc[p][i] for p in alloc) for i in range(3)], "total instances:", tot)
nd = need(alloc, mx); print("need:", nd)
print("safe:", safe_seq(alloc, nd, avail, verbose=True))
# all safe sequences
allseq=[]
for perm in itertools.permutations(alloc):
    w=list(avail); okp=True
    for p in perm:
        if all(n<=x for n,x in zip(nd[p],w)): w=[x+a for x,a in zip(w,alloc[p])]
        else: okp=False;break
    if okp: allseq.append(perm)
print("number of safe sequences:", len(allseq), allseq[:6])

print("\n=== 2021-Q4b (4 resources, 5 processes; totals 8 6 7 8) ===")
alloc = {"P0":[2,1,0,2],"P1":[0,2,1,3],"P2":[1,1,2,1],"P3":[2,2,2,2],"P4":[3,0,2,2]}
mx    = {"P0":[3,2,0,4],"P1":[2,3,3,5],"P2":[4,3,5,2],"P3":[2,5,4,3],"P4":[4,0,4,5]}
totals=[8,6,7,8]
sums=[sum(alloc[p][i] for p in alloc) for i in range(4)]
avail=[t-s for t,s in zip(totals,sums)]
print("allocated sums", sums, "available", avail)
nd=need(alloc,mx); print("need:", nd)
print("safe:", safe_seq(alloc, nd, avail, verbose=True))
print("P3 requests R2+2,R3+2:", request(alloc,mx,avail,"P3",[0,2,2,0]))

print("\n=== 2024-Q5D / Q6E (2 resources; Allocation and Request given, Avail (1,4)) ===")
alloc = {"P1":[1,3],"P2":[4,1],"P3":[1,2],"P4":[2,0]}
req   = {"P1":[1,2],"P2":[3,3],"P3":[1,7],"P4":[5,1]}
avail=[1,4]
print("Request-matrix interpretation (detection style, Request = pending need)")
print(" safe/finish order:", safe_seq(alloc, req, avail, verbose=True))
for p in ("P2","P3"):
    r=req[p]
    print(f" grant {p} request {r} now? fits avail:", all(x<=a for x,a in zip(r,avail)))
# Max = Alloc+Request interpretation (Banker's)
mx={p:[a+r for a,r in zip(alloc[p],req[p])] for p in alloc}
for p in ("P2","P3"):
    print(f" Banker's on {p} (Max=Alloc+Request):", request(alloc,mx,avail,p,req[p]))

print("\n=== 2019-Q5c (one resource, 18 total) ===")
hold={"A":7,"B":3,"C":2,"D":4}; mxr={"A":10,"B":6,"C":5,"D":7}
free=18-sum(hold.values()); print("free =",free, "need:", {p:mxr[p]-hold[p] for p in hold})
a1={p:[hold[p]] for p in hold}; m1={p:[mxr[p]] for p in hold}
print("safe:", safe_seq(a1, need(a1,m1), [free]))

print("\n=== 2019-Q5d: three binary semaphores, P0 loops, P1 and P2 run once each ===")
# state: (s0,s1,s2, pc0, pc1, pc2, prints). pc0: 0=P(s0) 1=print+V(s1) 2=V(s2). pc1: 0=P(s1) 1=V(s0) 2=done. same pc2.
# binary-semaphore semantics: V on 1 leaves 1 (saturating); also test counting semantics.
def explore(binary):
    start=(1,0,0,0,0,0,0); seen={start}; q=deque([start]); best=0
    while q:
        s0,s1,s2,pc0,pc1,pc2,pr=q.popleft(); best=max(best,pr)
        nxt=[]
        sat=(lambda x: min(1,x+1)) if binary else (lambda x: x+1)
        if pc0==0 and s0>0: nxt.append((s0-1,s1,s2,1,pc1,pc2,pr))
        if pc0==1: nxt.append((s0,sat(s1),s2,2,pc1,pc2,pr+1))
        if pc0==2: nxt.append((s0,s1,sat(s2),0,pc1,pc2,pr))
        if pc1==0 and s1>0: nxt.append((s0,s1-1,s2,pc0,1,pc2,pr))
        if pc1==1: nxt.append((sat(s0),s1,s2,pc0,2,pc2,pr))
        if pc2==0 and s2>0: nxt.append((s0,s1,s2-1,pc0,pc1,1,pr))
        if pc2==1: nxt.append((sat(s0),s1,s2,pc0,pc1,2,pr))
        for n in nxt:
            if n not in seen and n[6]<=10: seen.add(n); q.append(n)
    return best
print("max prints, strict binary semaphores:", explore(True))
print("max prints, counting semantics      :", explore(False))

print("\n=== 2019-Q4a: 9 processes P(mutex);CS;V(mutex) + P10 V;CS;V, mutex counting semaphore init 1 ===")
# state: mutex value, set of procs in CS (as count normal, p10 in CS flag), p10 phase
def explore_q4a(binary):
    start=(1,0,0,0)  # (mutex, normals_in_cs, normals_waiting_to_enter_or_idle implicit, p10pc)
    # normals_in_cs count n; normals not in CS are in "before P" state. p10pc: 0=before first V, 1=in CS, 2=after CS V pending
    seen={start}; q=deque([start]); best=0
    sat=(lambda x:min(1,x+1)) if binary else (lambda x:x+1)
    while q:
        m,n,_,pc=q.popleft(); best=max(best,n+(1 if pc==1 else 0))
        nxt=[]
        if n<9 and m>0: nxt.append((m-1,n+1,0,pc))      # a normal does P and enters
        if n>0: nxt.append((sat(m),n-1,0,pc))           # a normal in CS does V and leaves (back to start)
        if pc==0: nxt.append((sat(m),n,0,1))            # P10: V then enters CS
        if pc==1: nxt.append((sat(m),n,0,0))            # P10 leaves CS (V), loops
        for s in nxt:
            if s not in seen and s[0]<=12: seen.add(s); q.append(s)
    return best
print("max in CS, counting-semaphore semantics:", explore_q4a(False))
print("max in CS, strictly binary semaphore   :", explore_q4a(True))

print("\n=== 2023-Q3b: counting semaphore init 10, 6 P and 4 V ===")
print("value =", 10-6+4)

print("\n=== 2023-Q4b: distinct final values of B (B=2); P1: C=B-1; B=2*C   P2: D=2*B; B=D-1 ===")
steps1=[("C","B-1"),("B","2*C")]; steps2=[("D","2*B"),("B","D-1")]
vals=set(); detail=[]
for mask in set(itertools.permutations([1,1,2,2])):
    env={"B":2,"C":0,"D":0}; i=j=0
    for who in mask:
        if who==1: var,ex=steps1[i]; i+=1
        else: var,ex=steps2[j]; j+=1
        env[var]=eval(ex,{},env)
    vals.add(env["B"]); detail.append((mask,env["B"]))
print("distinct final B values:", sorted(vals))
for m,b in sorted(detail): print("  order", m, "-> B =", b)

print("\n=== 2023-Q1B-i: P1: while(S1==S2); CS; S1=S2    P2: while(S1!=S2); CS; S2=!S1 ===")
# Model check mutual exclusion and strict alternation. pc: 0 = trying (spin), 1 = in CS. 'want' flag models a process wanting CS.
bad=0; entries=set()
for S1,S2 in itertools.product([False,True],repeat=2):
    start=(S1,S2,0,0); seen={start}; q=deque([start])
    while q:
        a,b,p1,p2=q.popleft()
        if p1==1 and p2==1: bad+=1
        nxt=[]
        if p1==0 and a!=b: nxt.append((a,b,1,p2))        # P1 enters when S1!=S2
        if p1==1: nxt.append((b,b,0,p2))                 # S1=S2
        if p2==0 and a==b: nxt.append((a,b,p1,1))        # P2 enters when S1==S2
        if p2==1: nxt.append((a,not a,p1,0))             # S2=!S1
        for s in nxt:
            if s not in seen: seen.add(s); q.append(s)
print("states where both are in CS:", bad, "(0 => mutual exclusion holds)")
# progress: if P1 never wants CS again, P2 can enter at most once more, then is blocked
print("Progress check: after P2 has entered once, S1==S2 becomes False; P2 spins until P1 runs CS. If P1 stays in its remainder section P2 is blocked forever -> no progress.")

print("\n=== 2021-Q4b: sensitivity to the inconsistent R4 total (alloc sum R4 = 10, printed total = 8) ===")
alloc = {"P0":[2,1,0,2],"P1":[0,2,1,3],"P2":[1,1,2,1],"P3":[2,2,2,2],"P4":[3,0,2,2]}
mx    = {"P0":[3,2,0,4],"P1":[2,3,3,5],"P2":[4,3,5,2],"P3":[2,5,4,3],"P4":[4,0,4,5]}
nd=need(alloc,mx)
print("Reading A: Available = Total - Allocated, negative R4 clipped to 0 (equivalently R4 total = 10) ->", [0,0,0,0])
print("  safe:", safe_seq(alloc, nd, [0,0,0,0]))
print("  P3 request (0,2,2,0) vs Available (0,0,0,0): not satisfiable ->", request(alloc,mx,[0,0,0,0],"P3",[0,2,2,0]))
print("Reading B: last printed row (8,6,7,8) taken as the Available vector")
print("  safe:", safe_seq(alloc, nd, [8,6,7,8], verbose=True))
print("  P3 request (0,2,2,0):", request(alloc,mx,[8,6,7,8],"P3",[0,2,2,0]))

print("\n=== 2024-Q5D/Q6E: step-by-step Banker's resource-request algorithm on P2 and P3 ===")
alloc = {"P1":[1,3],"P2":[4,1],"P3":[1,2],"P4":[2,0]}
req   = {"P1":[1,2],"P2":[3,3],"P3":[1,7],"P4":[5,1]}
avail=[1,4]
mx={p:[a+r for a,r in zip(alloc[p],req[p])] for p in alloc}
print("Need = Request matrix (Max taken as Allocation+Request):", req)
# After P1 completes, can P2 / P3 be granted?
w=[a+b for a,b in zip(avail,alloc["P1"])]; print("after P1 finishes, Available =", w)
for p in ("P2","P3"):
    print(f"  {p} request {req[p]} <= Available?", all(r<=x for r,x in zip(req[p],w)))
a2={k:list(v) for k,v in alloc.items()}; del a2["P1"]; m2={k:v for k,v in mx.items() if k!="P1"}
print("  P2 request after P1 finished ->", request(a2,m2,w,"P2",req["P2"]))
print("  P3 request after P1 finished ->", request(a2,m2,w,"P3",req["P3"]))
