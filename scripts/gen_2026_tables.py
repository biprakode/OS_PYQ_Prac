ref=[1,2,3,4,1,2,5,1,2,3,4,5]
def lru_slots(n):
    slots=[None]*n; last={}; rows=[]; faults=0
    for t,x in enumerate(ref):
        if x in slots: res="Hit"
        else:
            faults+=1; res="Fault"
            if None in slots: i=slots.index(None)
            else: i=min(range(n),key=lambda k:last[slots[k]])
            slots[i]=x
        last[x]=t; rows.append((x,list(slots),res))
    return rows,faults
for n in (4,3):
    rows,f=lru_slots(n)
    print(f"LRU {n} frames faults={f}")
    print("| Reference | "+" | ".join(map(str,[r[0] for r in rows]))+" |")
    print("|"+"---|"*(len(rows)+1))
    for k in range(n):
        print(f"| Frame {k+1} | "+" | ".join(str(r[1][k]) if r[1][k] else "-" for r in rows)+" |")
    print("| Result | "+" | ".join("F" if r[2]=="Fault" else "H" for r in rows)+" |")
    print()
