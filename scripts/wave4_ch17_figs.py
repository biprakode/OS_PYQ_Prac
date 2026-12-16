#!/usr/bin/env python3
"""Draw the C17 figures as Excalidraw scenes (matrix data from Silberschatz 10e Fig 17.5 / 17.6)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from excalidraw_lib import Scene
ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "excalidraw" / "src"

OBJ = ["F1", "F2", "F3", "printer"]
DOM = ["D1", "D2", "D3", "D4"]
M = {("D1","F1"):["read"], ("D1","F3"):["read"],
     ("D2","printer"):["print"],
     ("D3","F2"):["read"], ("D3","F3"):["execute"],
     ("D4","F1"):["read","write"], ("D4","F3"):["read","write"]}
SW = {("D1","D2"):["switch"], ("D2","D3"):["switch"], ("D2","D4"):["switch"], ("D4","D1"):["switch"]}

def grid(s, x0, y0, cols, rows, data, cw=140, ch=52, rowlab_w=70, size=14, hl=None):
    hdr = {}
    s.box(x0, y0, rowlab_w, ch, "domain \\\nobject", color="grey", size=12)
    for j, c in enumerate(cols):
        hdr[c] = s.box(x0+rowlab_w+j*cw, y0, cw, ch, c, color="grey", size=size+2)
    for i, r in enumerate(rows):
        s.box(x0, y0+ch*(i+1), rowlab_w, ch, r, color="grey", size=size+2)
        for j, c in enumerate(cols):
            v = data.get((r, c))
            col = "white"
            if v and "switch" in v: col = "orange"
            elif v: col = "blue"
            s.box(x0+rowlab_w+j*cw, y0+ch*(i+1), cw, ch, ", ".join(v) if v else "", color=col, size=size)

def fig_matrix():
    s = Scene()
    s.text(20, 0, "Access matrix (Silberschatz Fig 17.5): rows = domains, columns = objects", size=18)
    grid(s, 20, 50, OBJ, DOM, M)
    s.text(20, 50+52*5+14, "entry access(i,j) = set of operations a process in domain Di may invoke on object Oj", size=14)
    s.save(SRC / "ch17_access_matrix.excalidraw")

def fig_switch():
    s = Scene()
    cols = OBJ + DOM
    d = dict(M); d.update(SW)
    s.text(20, 0, "Access matrix with domains as objects (Fig 17.6): switch right controls domain switching", size=18)
    grid(s, 20, 50, cols, DOM, d, cw=100, size=12)
    s.text(20, 50+52*5+14, "Di -> Dj allowed iff  switch in access(i,j):  D1->D2,  D2->D3,  D2->D4,  D4->D1", size=15)
    s.save(SRC / "ch17_domain_switch.excalidraw")

def fig_acl_cap():
    s = Scene()
    cw, ch, lw = 150, 52, 70
    x0, y0 = 20, 60
    s.text(20, 0, "Same matrix, two implementations: columns = access lists, rows = capability lists", size=18)
    grid(s, x0, y0, OBJ, DOM, M, cw=cw, ch=ch, rowlab_w=lw, size=13)
    xr = x0 + lw + len(OBJ)*cw + 50
    s.text(xr, y0+8, "Capability list of the domain (row)", size=15)
    for i, r in enumerate(DOM):
        items = [f"<{o},{{{','.join(M[(r,o)])}}}>" for o in OBJ if (r, o) in M]
        s.box(xr, y0+ch*(i+1)+6, 330, ch-12, "  ".join(items), color="green", size=12)
    yb = y0 + ch*5 + 30
    s.text(x0, yb, "Access list of the object (column)", size=15)
    for j, o in enumerate(OBJ):
        items = [f"<{r},{{{','.join(M[(r,o)])}}}>" for r in DOM if (r, o) in M]
        s.box(x0+lw+j*cw+4, yb+30, cw-8, 24*len(items)+28, "\n".join(items), color="yellow", size=12)
    s.save(SRC / "ch17_acl_vs_capability.excalidraw")

fig_matrix(); fig_switch(); fig_acl_cap()
print("ok")
