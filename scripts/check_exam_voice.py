#!/usr/bin/env python3
import re,sys,os
f=sys.argv[1]; t=open(f).read(); base=os.path.dirname(os.path.abspath(f))
ids=re.findall(r"^### (2026-Q\w+)",t,re.M)
print("headings:",len(ids),"unique:",len(set(ids)))
bad=[r"\bthe book\b",r"\bthe text\b",r"silberschatz",r"\bchapter\b",r"§",r"\bslide",r"draw/refer",r"already (solved|answered)",r"same as",r"see above",r"\bfigure \d",r"\bsection \d"]
for b in bad:
    m=[ (i+1,l.strip()[:80]) for i,l in enumerate(t.splitlines()) if re.search(b,l,re.I)]
    print(f"banned {b!r}:",len(m),m[:3])
for l in re.findall(r"!\[[^\]]*\]\(([^)]+)\)",t):
    print("image",l,os.path.exists(os.path.normpath(os.path.join(base,l))))
prose=[l for l in t.splitlines() if l and not l.startswith(("|","#","```","-","!","*","  "))]
body="\n".join(prose); print("semicolons in prose:",body.count(";"),"em dashes:",t.count("—"),"en dashes:",t.count("–"))
print("words:",len(t.split()))
