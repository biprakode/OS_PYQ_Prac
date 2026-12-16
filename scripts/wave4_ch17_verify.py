#!/usr/bin/env python3
"""Wave 4 / C17 Protection: build the access matrix, capability lists, access lists and
domain-switch reachability from the <Domain, Object, right-set> triples PRINTED in the papers.
The triples are parsed out of pyqs/2024.md (2024-Q1D) and pyqs/2019.md (2019-Q9b-iii), not typed.
Also exports generated text blocks (used by wave4_ch17_build.py)."""
import re, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
TRIPLE = re.compile(r"\{\s*(D\d+)\s*,\s*(\w+)\s*,\s*([^}]+?)\s*\}")

def parse(year):
    txt = (ROOT / "pyqs" / f"{year}.md").read_text()
    line = next(l for l in txt.splitlines() if "Construct the *capability list*" in l)
    tail = line.split("as given below:")[1]
    out = []
    for d, o, r in TRIPLE.findall(tail):
        rights = [x.strip() for x in re.split(r"&|,", r) if x.strip()]
        out.append((d, o, rights))
    return out

def structures(triples):
    doms = sorted({d for d, _, _ in triples})
    objs = sorted({o for _, o, _ in triples}, key=lambda s: (s[0] != "O", s))   # O1..On first, then domains
    M = {}
    for d, o, r in triples:
        M.setdefault((d, o), []).extend(r)
    return doms, objs, M

def fmt_rights(r): return "{" + ", ".join(r) + "}"

def cap_lists(triples):
    doms, objs, M = structures(triples)
    return {d: [(o, M[(d, o)]) for o in objs if (d, o) in M] for d in doms}

def acls(triples):
    doms, objs, M = structures(triples)
    return {o: [(d, M[(d, o)]) for d in doms if (d, o) in M] for o in objs}

def matrix_md(triples):
    doms, objs, M = structures(triples)
    head = "| domain \\ object | " + " | ".join(objs) + " |"
    sep = "|---|" + "---|" * len(objs)
    rows = [f"| **{d}** | " + " | ".join(", ".join(M.get((d, o), [])) for o in objs) + " |" for d in doms]
    return "\n".join([head, sep] + rows)

def caplist_md(triples):
    return "\n".join(f"- **{d}**: " + ", ".join(f"<{o}, {fmt_rights(r)}>" for o, r in cl)
                     for d, cl in cap_lists(triples).items())

def switch_reach(triples):
    doms, objs, M = structures(triples)
    direct = {d: sorted(o for o in objs if o in doms and "switch" in M.get((d, o), [])) for d in doms}
    reach = {}
    for d in doms:
        seen, stack = set(), list(direct[d])
        while stack:
            x = stack.pop()
            if x not in seen: seen.add(x); stack += direct.get(x, [])
        reach[d] = sorted(seen)
    return direct, reach

if __name__ == "__main__":
    t24, t19 = parse("2024"), parse("2019")
    lines = []
    P = lines.append
    P(f"Triples parsed from pyqs/2024.md (2024-Q1D): {len(t24)}")
    P(f"Triples parsed from pyqs/2019.md (2019-Q9b-iii): {len(t19)}")
    P(f"Two printed sets identical? {t24 == t19}")
    for name, t in (("2024-Q1D", t24), ("2019-Q9b-iii", t19)):
        doms, objs, M = structures(t)
        P(f"\n===== {name} =====")
        P("raw triples: " + "; ".join(f"<{d},{o},{fmt_rights(r)}>" for d, o, r in t))
        P(f"domains {doms}; objects (incl. domains as objects) {objs}; non-empty entries {len(M)}")
        P("\nAccess matrix:\n" + matrix_md(t))
        P("\nCapability list per domain (rows of the matrix):\n" + caplist_md(t))
        P("\nAccess list per object (columns of the matrix), for contrast:")
        for o, al in acls(t).items():
            P(f"  {o}: " + ", ".join(f"<{d}, {fmt_rights(r)}>" for d, r in al))
        direct, reach = switch_reach(t)
        P("\nDirect switch rights: " + str(direct))
        P("Domains reachable by repeated switching: " + str(reach))
        P(f"Total capabilities (non-empty entries) = {sum(len(v) for v in cap_lists(t).values())}")
        total_cells = len(doms) * len(objs)
        P(f"Matrix cells = {len(doms)} x {len(objs)} = {total_cells}; empty = {total_cells - len(M)} ({100*(total_cells-len(M))/total_cells:.1f}% sparse)")
    out = "\n".join(lines)
    print(out)
    (ROOT / "wave4_ch17_verify_output.txt").write_text(out + "\n")
