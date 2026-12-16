#!/usr/bin/env python3
"""CPU-scheduling simulator used to verify every Wave-1 numerical.
Algorithms: FCFS, SJF (non-preemptive), SRTN (preemptive SJF), RR(q).
RR convention (default): a process arriving at the same instant a quantum expires is queued BEFORE the pre-empted process.
Ties in SJF/SRTN are broken by earlier arrival, then lower index.
"""
import sys
from collections import deque


def gantt_from_timeline(tl):
    """tl: list of (start, end, name) -> merge adjacent same-name slices."""
    out = []
    for s, e, n in tl:
        if out and out[-1][2] == n and out[-1][1] == s:
            out[-1] = (out[-1][0], e, n)
        else:
            out.append((s, e, n))
    return out


def metrics(procs, finish):
    res = {}
    for n, a, b in procs:
        tat = finish[n] - a
        res[n] = dict(arrival=a, burst=b, finish=finish[n], tat=tat, wait=tat - b)
    return res


def fcfs(procs):
    t, tl, fin = 0, [], {}
    for n, a, b in sorted(procs, key=lambda p: (p[1], procs.index(p))):
        if t < a:
            tl.append((t, a, "idle")); t = a
        tl.append((t, t + b, n)); t += b; fin[n] = t
    return gantt_from_timeline(tl), metrics(procs, fin)


def sjf(procs):
    t, tl, fin, left = 0, [], {}, list(procs)
    while left:
        ready = [p for p in left if p[1] <= t]
        if not ready:
            nxt = min(p[1] for p in left); tl.append((t, nxt, "idle")); t = nxt; continue
        p = min(ready, key=lambda p: (p[2], p[1], procs.index(p)))
        left.remove(p); tl.append((t, t + p[2], p[0])); t += p[2]; fin[p[0]] = t
    return gantt_from_timeline(tl), metrics(procs, fin)


def srtn(procs):
    rem = {n: b for n, a, b in procs}
    arr = {n: a for n, a, b in procs}
    order = {n: i for i, (n, a, b) in enumerate(procs)}
    t, tl, fin = 0, [], {}
    while len(fin) < len(procs):
        ready = [n for n in rem if rem[n] > 0 and arr[n] <= t]
        if not ready:
            nxt = min(arr[n] for n in rem if rem[n] > 0); tl.append((t, nxt, "idle")); t = nxt; continue
        n = min(ready, key=lambda n: (rem[n], arr[n], order[n]))
        tl.append((t, t + 1, n)); rem[n] -= 1; t += 1
        if rem[n] == 0:
            fin[n] = t
    return gantt_from_timeline(tl), metrics(procs, fin)


def rr(procs, q, arrive_first=True):
    procs = sorted(procs, key=lambda p: p[1])
    rem = {n: b for n, a, b in procs}
    t, tl, fin, queue, i = 0, [], {}, deque(), 0

    def admit(upto):
        nonlocal i
        while i < len(procs) and procs[i][1] <= upto:
            queue.append(procs[i][0]); i += 1

    admit(0)
    while len(fin) < len(procs):
        if not queue:
            nxt = procs[i][1]; tl.append((t, nxt, "idle")); t = nxt; admit(t); continue
        n = queue.popleft()
        run = min(q, rem[n])
        tl.append((t, t + run, n)); t += run; rem[n] -= run
        if arrive_first:
            admit(t)
            if rem[n] > 0: queue.append(n)
        else:
            if rem[n] > 0: queue.append(n)
            admit(t)
        if rem[n] == 0:
            fin[n] = t
    return gantt_from_timeline(tl), metrics(procs, fin)


def show(title, procs, algo, **kw):
    g, m = algo(procs, **kw)
    print(f"\n=== {title}")
    print("Gantt: " + " ".join(f"|{n} {s}-{e}" for s, e, n in g) + "|")
    tw = tt = 0
    for n, a, b in procs:
        r = m[n]; tw += r["wait"]; tt += r["tat"]
        print(f"  {n}: arr={a} burst={b} finish={r['finish']} TAT={r['tat']} WT={r['wait']}")
    print(f"  avg WT={tw/len(procs):.2f}  avg TAT={tt/len(procs):.2f}")
    return g, m


if __name__ == "__main__":
    # 2019-Q4b
    p = [("A", 0, 7), ("B", 3, 3), ("C", 5, 4), ("D", 7, 5)]
    show("2019-Q4b SRTN", p, srtn); show("2019-Q4b FCFS", p, fcfs)
    # 2019-Q5b
    p = [("A", 0, 5), ("B", 3, 5), ("C", 5, 4), ("D", 7, 5)]
    show("2019-Q5b SJN", p, sjf)
    # 2021-Q3b / Q4a
    p = [("A", 0, 12), ("B", 2, 8), ("C", 6, 18), ("D", 10, 10)]
    show("2021-Q3b SRTN", p, srtn); show("2021-Q3b RR q=4", p, rr, q=4)
    show("2021-Q3b RR q=4 (preempted-first convention)", p, rr, q=4, arrive_first=False)
    show("2021-Q4a SJF", p, sjf)
    # 2022 MCQ block
    p = [("P1", 0, 6), ("P2", 4, 8), ("P3", 5, 7), ("P4", 8, 3)]
    show("2022-Q7/Q8 FCFS", p, fcfs)
    show("2022-Q9..Q12 RR q=4 (new arrival first)", p, rr, q=4)
    show("2022-Q9..Q12 RR q=4 (preempted first)", p, rr, q=4, arrive_first=False)
    # 2023-Q2A
    p = [("P0", 0, 7), ("P1", 2, 4), ("P2", 5, 5), ("P3", 8, 6), ("P4", 10, 3)]
    show("2023-Q2A SRTN", p, srtn)
    # 2024
    p = [("P0", 0, 6), ("P1", 2, 4), ("P2", 5, 7), ("P3", 8, 4)]
    show("2024-Q3A SJF", p, sjf); show("2024-Q4A FCFS", p, fcfs)
    # 2025
    p = [("P0", 0, 5), ("P1", 2, 4), ("P2", 4, 6), ("P3", 7, 3), ("P4", 8, 4)]
    show("2025-Q4a FCFS", p, fcfs); show("2025-Q4a SRTN", p, srtn)
