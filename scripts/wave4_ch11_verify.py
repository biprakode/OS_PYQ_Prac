#!/usr/bin/env python3
"""Wave 4 / C11 Mass storage: one shared disk-scheduling simulator.
Algorithms: FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK.
Options (printed every time):
  scan_to_end  : SCAN/C-SCAN go to the physical end cylinder (min_cyl / max_cyl); LOOK/C-LOOK only to last request.
  direction    : +1 (towards higher cylinders) or -1; None = not stated (FCFS/SSTF do not need it).
  seek_ms      : ms per cylinder of seek;  fly_ms : ms per cylinder of the C-SCAN/C-LOOK return trip (None = not priced).
Direction changes = sign changes between consecutive NON-ZERO head moves (a fly-back is counted as a move and reported separately).
"""
import sys

def sign(x): return (x > 0) - (x < 0)

class Result:
    def __init__(s, name, start):
        s.name = name; s.path = [start]; s.kinds = []; s.order = []; s.ties = 0
    def move(s, to, kind="seek"):
        s.path.append(to); s.kinds.append(kind)
    def serve(s, c):
        s.order.append(c)
    def moves(s):
        return [(s.path[i], s.path[i+1], abs(s.path[i+1]-s.path[i]), s.kinds[i]) for i in range(len(s.kinds))]
    def seek_cyl(s): return sum(d for a, b, d, k in s.moves() if k == "seek")
    def fly_cyl(s): return sum(d for a, b, d, k in s.moves() if k == "fly")
    def changes(s, init_dir=None):
        signs = [sign(b-a) for a, b, d, k in s.moves() if d != 0]
        n = sum(1 for i in range(1, len(signs)) if signs[i] != signs[i-1])
        if init_dir and signs and signs[0] != init_dir: n += 1
        return n

def fcfs(reqs, start, **kw):
    r = Result("FCFS", start)
    for c in reqs: r.move(c); r.serve(c)
    return r

def sstf(reqs, start, direction=None, **kw):
    r = Result("SSTF", start); pend = list(reqs); pos = start
    while pend:
        dmin = min(abs(c-pos) for c in pend)
        cands = sorted(set(c for c in pend if abs(c-pos) == dmin))
        if len(cands) > 1: r.ties += 1
        c = cands[0] if direction is None else (next((x for x in cands if sign(x-pos) == direction), cands[0]))
        pend.remove(c); r.move(c); r.serve(c); pos = c
    return r

def scan(reqs, start, direction, min_cyl, max_cyl, scan_to_end=True, **kw):
    r = Result("SCAN" if scan_to_end else "LOOK", start); pos = start
    up = sorted(c for c in reqs if c >= start); down = sorted((c for c in reqs if c < start), reverse=True)
    first, second = (up, down) if direction > 0 else (down, up)
    end1 = max_cyl if direction > 0 else min_cyl
    for c in first: r.move(c); r.serve(c)
    if second:
        if scan_to_end and r.path[-1] != end1: r.move(end1)
        for c in second: r.move(c); r.serve(c)
    elif scan_to_end and r.path[-1] != end1:
        r.move(end1)
    return r

def cscan(reqs, start, direction, min_cyl, max_cyl, scan_to_end=True, **kw):
    r = Result("C-SCAN" if scan_to_end else "C-LOOK", start)
    up = sorted(c for c in reqs if c >= start); down = sorted(c for c in reqs if c < start)
    if direction > 0:
        for c in up: r.move(c); r.serve(c)
        if down:
            if scan_to_end and r.path[-1] != max_cyl: r.move(max_cyl)
            r.move(min_cyl if scan_to_end else down[0], "fly")      # fly-back, no service
            for c in down:
                if r.path[-1] != c: r.move(c)
                r.serve(c)
    else:
        down_d = sorted(down, reverse=True); up_d = sorted(up, reverse=True)
        for c in down_d: r.move(c); r.serve(c)
        if up_d:
            if scan_to_end and r.path[-1] != min_cyl: r.move(min_cyl)
            r.move(max_cyl if scan_to_end else up_d[0], "fly")
            for c in up_d:
                if r.path[-1] != c: r.move(c)
                r.serve(c)
    return r

def report(title, reqs, start, algs, direction=None, min_cyl=0, max_cyl=299, seek_ms=1.0, fly_ms=None, init_dir=None, extra=None):
    print("="*100); print(title)
    print(f"requests (cylinders, in arrival order) = {reqs}; arm at {start}; direction={direction}; disk cylinders {min_cyl}..{max_cyl}; seek {seek_ms} ms/cyl; fly-back {fly_ms} ms/cyl")
    out = {}
    for a in algs:
        if a == "FCFS": r = fcfs(reqs, start)
        elif a == "SSTF": r = sstf(reqs, start, direction=direction)
        elif a == "SCAN": r = scan(reqs, start, direction, min_cyl, max_cyl, True)
        elif a == "LOOK": r = scan(reqs, start, direction, min_cyl, max_cyl, False)
        elif a == "C-SCAN": r = cscan(reqs, start, direction, min_cyl, max_cyl, True)
        elif a == "C-LOOK": r = cscan(reqs, start, direction, min_cyl, max_cyl, False)
        sc, fc = r.seek_cyl(), r.fly_cyl()
        t_seek = sc*seek_ms; t_fly = fc*fly_ms if fly_ms is not None else 0.0
        print(f"--- {a}: service order {r.order}")
        print("    path:", " -> ".join(str(p) for p in r.path))
        print("    moves:", ", ".join(f"{a_}->{b_}={d}{'(fly)' if k=='fly' else ''}" for a_, b_, d, k in r.moves()))
        print(f"    seek cylinders = {sc}; fly-back cylinders = {fc}; total cylinders = {sc+fc}")
        print(f"    seek time = {sc} x {seek_ms} = {t_seek} ms; fly-back time = {fc} x {fly_ms} = {t_fly} ms; TOTAL = {t_seek+t_fly} ms")
        print(f"    direction changes (between non-zero moves, first move not compared with initial dir) = {r.changes()}; "
              f"(incl. initial direction {init_dir}) = {r.changes(init_dir)}; SSTF ties = {r.ties}")
        out[a] = (r, t_seek+t_fly, sc, fc)
    return out

if __name__ == "__main__":
    # ---------- 2025-Q4d / 2022-Q26 : SSTF, 10 requests, arm at 50, 1 ms/cyl
    q26 = [4, 34, 10, 7, 19, 73, 2, 15, 6, 20]
    report("2025-Q4d and 2022-Q26: SSTF, arm at cylinder 50, 1 ms/cylinder (disk 0..149 per 2022 header)", q26, 50, ["SSTF", "FCFS"], min_cyl=0, max_cyl=149, seek_ms=1.0)
    # ---------- 2022-Q25 : SSTF power
    q25 = [72, 134, 20, 86, 116, 16]
    o = report("2022-Q25: SSTF, arm at 80 moving UP, 150 cylinders 0..149", q25, 80, ["SSTF"], direction=+1, min_cyl=0, max_cyl=149, seek_ms=1.0, init_dir=+1)
    r, _, sc, fc = o["SSTF"]
    for ch in (r.changes(+1), r.changes()):
        print(f"    power = {sc} cyl x 20/100 mW + {ch} reversal(s) x 15 mW = {sc*20/100 + ch*15} mW")
    # ---------- 2022-Q27 / 2023-Q1D / 2024-Q1C : FCFS direction changes
    q27 = [98, 37, 14, 124, 65, 67]
    report("2024-Q1C, 2023-Q1D, 2022-Q27: FCFS, arm at 32 (direction not stated)", q27, 32, ["FCFS"], min_cyl=0, max_cyl=149, seek_ms=1.0)
    # ---------- 2022-Q28 : SCAN
    report("2022-Q28: SCAN, arm at 32 moving UP, 150 cylinders 0..149 (strict SCAN to end vs LOOK-style turn at last request)", q27, 32, ["SCAN", "LOOK"], direction=+1, min_cyl=0, max_cyl=149, seek_ms=1.0, init_dir=+1)
    # ---------- 2024-Q2C illustration: SCAN vs C-SCAN on same list
    report("2024-Q2C illustration: SCAN vs C-SCAN, arm at 32 moving UP, cylinders 0..149", q27, 32, ["SCAN", "C-SCAN", "LOOK", "C-LOOK"], direction=+1, min_cyl=0, max_cyl=149, seek_ms=1.0, fly_ms=None, init_dir=+1)
    # ---------- 2024-Q5E : SSTF, C-SCAN, 1.5 ms/cyl, fly 0.5
    q24 = [151, 223, 128, 109, 238, 142, 243]
    report("2024-Q5E: SSTF and C-SCAN, arm at 117, up, 0..299, 1.5 ms/cyl, fly-back 0.5 ms/cyl", q24, 117, ["SSTF", "C-SCAN", "C-LOOK"], direction=+1, min_cyl=0, max_cyl=299, seek_ms=1.5, fly_ms=0.5, init_dir=+1)
    # ---------- 2024-Q6F : FCFS and LOOK, 2 ms/cyl
    report("2024-Q6F: FCFS and LOOK, arm at 117, up, 0..299, 2 ms/cyl, fly-back 0.5 ms/cyl (LOOK does not fly back)", q24, 117, ["FCFS", "LOOK", "C-LOOK", "SCAN"], direction=+1, min_cyl=0, max_cyl=299, seek_ms=2.0, fly_ms=0.5, init_dir=+1)
    # ---------- 2019-Q7c : SSTF and C-SCAN, 2 ms/cyl, fly 1.5
    report("2019-Q7c: SSTF and C-SCAN, arm at 117, up, 0..299, 2 ms/cyl, fly-back 1.5 ms/cyl", q24, 117, ["SSTF", "C-SCAN", "C-LOOK"], direction=+1, min_cyl=0, max_cyl=299, seek_ms=2.0, fly_ms=1.5, init_dir=+1)
    # ---------- 2019-Q8d : SCAN, 2 ms/cyl, direction not stated
    report("2019-Q8d: SCAN, arm at 117, direction UP assumed (as in Q7c), 0..299, 2 ms/cyl", q24, 117, ["SCAN", "LOOK"], direction=+1, min_cyl=0, max_cyl=299, seek_ms=2.0, init_dir=+1)
    report("2019-Q8d alternative: SCAN, arm at 117 moving DOWN first", q24, 117, ["SCAN", "LOOK"], direction=-1, min_cyl=0, max_cyl=299, seek_ms=2.0, init_dir=-1)
    # ---------- 2021-Q5b : SCAN and C-SCAN
    q21 = [5, 29, 11, 91, 38, 14, 24, 19, 82, 41, 27, 78, 56, 97, 33]
    report("2021-Q5b: SCAN and C-SCAN, arm at 17 moving UP towards 99, cylinders 0..99, 2.5 ms/cyl, fly-back 1.5 ms/cyl", q21, 17, ["SCAN", "C-SCAN", "LOOK", "C-LOOK"], direction=+1, min_cyl=0, max_cyl=99, seek_ms=2.5, fly_ms=1.5, init_dir=+1)
    # ---------- 2021-Q6c : FCFS
    report("2021-Q6c: FCFS, arm at 11, 2 ms/cyl", q21, 11, ["FCFS"], min_cyl=0, max_cyl=99, seek_ms=2.0)
    # ---------- Disk timing examples used in theory answers
    print("="*100); print("Rotational latency examples: average = half a rotation = 0.5 x 60000/RPM ms")
    for rpm in (5400, 7200, 10000, 15000):
        full = 60000/rpm
        print(f"  {rpm} RPM: full rotation {full:.3f} ms, average latency {full/2:.3f} ms")
    # ---------- book/slide example queue (head 53, 0..199) used in the theory answers
    qb = [98, 183, 37, 122, 14, 124, 65, 67]
    report("Book/slide example: queue 98,183,37,122,14,124,65,67, head 53, cylinders 0..199 (moving down first for SCAN, as in Fig. 11.7)", qb, 53, ["FCFS", "SSTF", "SCAN", "LOOK"], direction=-1, min_cyl=0, max_cyl=199, seek_ms=1.0)
    # ---------- ratios quoted in the comparison comments
    print("="*100); print("Ratios / differences quoted in the answers")
    for name, a, b in [("2024-Q5E C-SCAN / SSTF", 586.0, 213.0), ("2019-Q7c C-SCAN / SSTF", 1030.5, 284.0),
                       ("2024-Q6F FCFS / LOOK", 1092.0, 520.0), ("2021-Q5b SCAN / C-SCAN", 440.0, 388.5),
                       ("2025-Q4d FCFS / SSTF (illustration)", 276.0, 119.0), ("2019-Q8d SCAN(to end) / LOOK", 744.0, 520.0)]:
        print(f"  {name}: {a} / {b} = {a/b:.3f}; difference = {a-b:.1f} ms; saving of the smaller vs larger = {(a-b)/a*100:.1f} %")
