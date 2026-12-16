"""Wave 3 numerical checks: FIFO/LRU page replacement (with contents), Belady, first/best fit, EAT."""
from collections import deque

def sim(ref, frames, policy, show=True):
    mem=[]            # for FIFO: arrival order list; for LRU: recency order list (LRU first)
    faults=0; hits=0; rows=[]
    for x in ref:
        hit = x in mem
        if hit:
            hits+=1
            if policy=="LRU": mem.remove(x); mem.append(x)
        else:
            faults+=1
            if len(mem)==frames: mem.pop(0)
            mem.append(x)
        rows.append((x,"H" if hit else "F",list(mem)))
    return faults,hits,rows

def report(title, ref, frames, policy, show_rows=True):
    f,h,rows=sim(ref,frames,policy)
    print(f"{title}: {policy}, {frames} frames -> faults(page transfers)={f}, hits={h}, hit ratio={h}/{len(ref)}={h/len(ref):.3f}")
    if show_rows:
        for x,r,m in rows: print(f"    ref {x!s:>3} {r}  memory={m}")
    print("    final memory:", rows[-1][2])
    return f,h

def S(s): return s.replace(","," ").split()

print("="*70,"\n2025-Q4c  LRU, 4 frames, A1 B2 C3 D4 A1 B2 E5 A1 B2 C3 D4 E5")
ref="A1 B2 C3 D4 A1 B2 E5 A1 B2 C3 D4 E5".split()
report("2025-Q4c",ref,4,"LRU")

print("="*70,"\n2024-Q5A  LRU, 3 vs 4 frames")
ref=S("7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1")
report("2024-Q5A",ref,3,"LRU"); report("2024-Q5A",ref,4,"LRU")

print("="*70,"\n2024-Q6A  FIFO, 3 vs 4 frames")
ref=S("1 2 3 4 2 1 5 6 2 1 2 3 7 6 3 2 1 2 3 6")
report("2024-Q6A",ref,3,"FIFO"); report("2024-Q6A",ref,4,"FIFO")

print("="*70,"\n2023-Q5A  FIFO, 3 vs 4 frames (Belady)")
ref="A1 B2 C3 D4 A1 B2 E5 A1 B2 C3 D4 E5".split()
report("2023-Q5A",ref,3,"FIFO"); report("2023-Q5A",ref,4,"FIFO")
print("   faults vs frames (FIFO):",[(n,sim(ref,n,'FIFO')[0]) for n in range(1,8)])
print("   faults vs frames (LRU) :",[(n,sim(ref,n,'LRU')[0]) for n in range(1,8)])

print("="*70,"\n2022-Q17..Q20  hits on 25,46,17,38,39,25,46,17,11,22,25,46")
ref=S("25,46,17,38,39,25,46,17,11,22,25,46")
for q,(fr,pol) in zip((17,18,19,20),[(5,"FIFO"),(5,"LRU"),(4,"FIFO"),(4,"LRU")]):
    f,h,rows=sim(ref,fr,pol); print(f"Q{q}: {pol} {fr} frames -> hits={h}, faults={f}")

print("="*70,"\n2021-Q1a  FIFO and LRU, 4 frames")
ref=S("25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25")
print("length",len(ref))
report("2021-Q1a",ref,4,"FIFO"); report("2021-Q1a",ref,4,"LRU")
print("="*70,"\n2021-Q2a  FIFO, 5 and 6 frames")
report("2021-Q2a",ref,5,"FIFO"); report("2021-Q2a",ref,6,"FIFO")

print("="*70,"\n2019-Q1a  FIFO and LRU, 4 frames")
ref=S("5,6,7,8,9,5,6,7,1,2,5,6,7,1,2,8,9,1,2,5")
print("length",len(ref))
report("2019-Q1a",ref,4,"FIFO"); report("2019-Q1a",ref,4,"LRU")
print("="*70,"\n2019-Q2a  FIFO, 3 and 4 frames")
ref=S("3,2,1,0,3,2,4,3,2,1,0,4,2,3,2,1,0,4")
print("length",len(ref))
report("2019-Q2a",ref,3,"FIFO"); report("2019-Q2a",ref,4,"FIFO")

print("="*70,"\n2023-Q6a / Q7a  partitions 200 400 600 500 300 250 ; processes 357 210 468 491")
def alloc(parts, procs, how):
    free=list(parts); used=[None]*len(parts); out=[]
    for p in procs:
        cand=[i for i,s in enumerate(free) if used[i] is None and s>=p]
        if not cand: out.append((p,None)); continue
        i = cand[0] if how=="first" else min(cand,key=lambda i:free[i])
        used[i]=p; out.append((p,free[i]))
    unalloc=[free[i] for i in range(len(free)) if used[i] is None]
    return out,unalloc
for how in ("first","best"):
    out,un=alloc([200,400,600,500,300,250],[357,210,468,491],how)
    print(f"{how}-fit:",out,"| partitions not allotted:",un)
    print("   internal fragmentation per allotted:",[(p,s-p) for p,s in out if s])

print("="*70,"\nEAT with TLB (single-level page table in memory): EAT = h(t+m) + (1-h)(t+2m)")
def eat(h,t,m): return h*(t+m)+(1-h)*(t+2*m)
print("2023-Q6c h=0.97 t=15 m=100 ->",round(eat(.97,15,100),4),"ns")
print("2023-Q7c h=0.90 t=18 m=115 ->",round(eat(.90,18,115),4),"ns")
print("2021-Q2b h=0.95 t=20 m=125 ->",round(eat(.95,20,125),4),"ns")
print("  (book's simplified form, TLB time ignored: h*m+(1-h)*2m):",round(.97*100+.03*200,3),round(.9*115+.1*230,3),round(.95*125+.05*250,3))

print("="*70,"\n2025-Q5c / 2023-Q5B demand-paging EAT = (1-p)*ma + p*T_fault")
ma=200; T=8_000_000
print("book example: ma=200 ns, T=8 ms: EAT = 200 + 7,999,800 p ns ; (1-p)*200 + p*8e6 =", (lambda p:(1-p)*ma+p*T)(0.001),"ns at p=0.001")
p_max=(1.10*ma-ma)/(T-ma); print("max p for <10% slowdown:",p_max, "= 1 page fault per", round(1/p_max),"accesses")

print("="*70,"\nOPT (optimal) reference faults, used only to justify comments")
def opt(ref,frames):
    mem=[];f=0
    for i,x in enumerate(ref):
        if x in mem: continue
        f+=1
        if len(mem)<frames: mem.append(x); continue
        def nxt(p):
            try: return ref.index(p,i+1)
            except ValueError: return 10**9
        mem.remove(max(mem,key=nxt)); mem.append(x)
    return f
s21=S("25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25")
s19a=S("5,6,7,8,9,5,6,7,1,2,5,6,7,1,2,8,9,1,2,5")
s19b=S("3,2,1,0,3,2,4,3,2,1,0,4,2,3,2,1,0,4")
for name,ref,frs in (("2021 string",s21,(4,5,6)),("2019-Q1a string",s19a,(4,)),("2019-Q2a string",s19b,(3,4))):
    print(name,{n:opt(ref,n) for n in frs})
print("distinct pages: 2021 string",len(set(s21)),"| 2019-Q1a",len(set(s19a)))

# Belady chart
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
ref="A1 B2 C3 D4 A1 B2 E5 A1 B2 C3 D4 E5".split()
xs=list(range(1,8)); fifo=[sim(ref,n,'FIFO')[0] for n in xs]; lru=[sim(ref,n,'LRU')[0] for n in xs]
fig,ax=plt.subplots(figsize=(6,3.6),dpi=130)
ax.plot(xs,fifo,"o-",label="FIFO",color="#c0392b"); ax.plot(xs,lru,"s--",label="LRU",color="#2471a3")
ax.annotate("Belady's anomaly:\n3 frames -> 9 faults\n4 frames -> 10 faults",xy=(4,10),xytext=(4.6,11.2),arrowprops=dict(arrowstyle="->"),fontsize=8)
ax.set_xlabel("number of frames"); ax.set_ylabel("page faults"); ax.set_ylim(0,13.5); ax.set_xticks(xs); ax.grid(alpha=.3); ax.legend()
ax.set_title("Reference string A1 B2 C3 D4 A1 B2 E5 A1 B2 C3 D4 E5",fontsize=9)
fig.tight_layout(); fig.savefig("images/belady_faults_vs_frames.png"); print("chart saved")

print("="*70,"\n2019-Q3d two-level paging arithmetic (32-bit logical address, 4 KB pages, 4-byte PTE)")
la=32; ps=4096; pte=4
pages=2**la//ps; flat=pages*pte
print("pages =",pages,"=2^20 ; flat page table =",flat,"bytes =",flat//2**20,"MB =",flat//ps,"pages")
entries_per_page=ps//pte
print("entries per page-sized table =",entries_per_page,"=2^10 -> split 20-bit page number into p1=10, p2=10; offset d=12 bits")
print("outer table size =",entries_per_page*pte,"bytes (one page); each inner table =",entries_per_page*pte,"bytes (one page)")
print("worked address 0x00403ABC: p1 =",0x00403ABC>>22,"p2 =",(0x00403ABC>>12)&0x3FF,"d =",0x00403ABC&0xFFF)
print("="*70,"\nInternal fragmentation: buddy 21 KB -> 32 KB wastes",32-21,"KB ; 33 KB -> 64 KB wastes",64-33,"KB (",round((64-33)/64*100,1),"% of block)")
print("Paging: process of 72,766 bytes, page 2,048 B ->",-(-72766//2048),"pages, internal frag =",-(-72766//2048)*2048-72766,"bytes")
