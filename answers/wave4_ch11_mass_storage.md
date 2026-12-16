# Wave 4 - Chapter 11: Mass-Storage Structure (22 questions, newest paper first)

Reference: Silberschatz 10th ed. §11.1 Overview of Mass-Storage Structure (positioning time = seek time + rotational latency), §11.2 HDD Scheduling (§11.2.1 FCFS, §11.2.2 SCAN, §11.2.3 C-SCAN, §11.2.4 Selection of an algorithm). Slide deck: ch10-mass_storage (9th-ed. Ch10). Every numerical below was produced by one shared simulator, `scripts/wave4_ch11_verify.py` (FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK; output saved in `scripts/wave4_ch11_verify_output.txt`).

**Where the book is silent.** The 10th-edition body of §11.2 describes only FCFS, SCAN and C-SCAN. SSTF and LOOK/C-LOOK appear in its glossary and exercises, and in the 9th-edition slides (p14 SSTF, p19-20 C-LOOK), so their working below follows the slides and the glossary definitions plus standard textbook knowledge.

**Conventions used in every disk-scheduling numerical.**
- Requests are [sector, cylinder, platter] where that form is printed; the **cylinder (middle number) is what the arm moves to**. Sector and platter do not move the arm (all heads are on one arm assembly); rotational latency is not priced unless the question says so.
- SSTF: always go to the nearest pending cylinder. FCFS: arrival order. 
- **SCAN / C-SCAN go to the physical end cylinder** of the disk (0 or the last cylinder) before reversing / flying back, as in the book (§11.2.2-11.2.3). **LOOK / C-LOOK** turn round at the last request in that direction (glossary: "stops the head after the last request").
- C-SCAN: after the end cylinder the arm *flies back* to cylinder 0 without servicing; the fly-back is priced at the given fly-back rate, the climb from 0 to the first pending request at the normal seek rate.
- Direction changes are counted between consecutive non-zero arm moves; a C-SCAN fly-back counts as one reversal and the next climb as another.
- When a question is silent (direction, disk size) the assumption is stated and the alternative result is given.

**Printed-question points flagged.**
- 2019-Q8: part (d) is printed before part (c); answered by ID.
- 2022-Q28 (SCAN): the printed options (a) 202, 1 match the *LOOK-style* turn at the last request, whereas strict SCAN to cylinder 149 gives 252, 1 (option d). Both are shown.
- 2023-Q1D: the printed options 5, 6, 7 do not contain the computed value 4, so (d) none of the above.
- 2024-Q6F: a fly-back rate is printed "in all cases", but FCFS and LOOK never fly back; the rate is unused for them (it matters only for C-SCAN/C-LOOK, shown as an alternative).
- 2019-Q8d: no direction is printed; "up" is assumed (as in 2019-Q7c), the "down first" result is also given.

Order: 2025 -> 2024 -> 2023 -> 2022 -> 2021 -> 2019.

IDs: 2025-Q4d, 2025-Q1b; 2024-Q1C, 2024-Q2C, 2024-Q5E, 2024-Q6F; 2023-Q1D, 2023-Q8a, 2023-Q8b, 2023-Q8c, 2023-Q8d; 2022-Q25, 2022-Q26, 2022-Q27, 2022-Q28, 2022-Q30; 2021-Q5b, 2021-Q6c; 2019-Q7b, 2019-Q7c, 2019-Q8d, 2019-Q8c.

---

## 2025

### 2025-Q4d  [4 marks]
> **Question (as printed):** "The following disk requests are received by the disk controller at the same time: [150, 4, 0], [120, 34, 4], [160, 10, 1], [202, 7, 3], [236, 19, 5], [138, 73, 2], [152, 2, 0], [120, 15, 4], [160, 6, 1], [202, 20, 3]. Disk requests come in the form [sector number, cylinder number, platter number]. Currently head is positioned at sector number 100 of cylinder 50. Using *Shortest Seek Time First (SSTF)*, find out the time required to service all requests if time taken to move from one cylinder to another is 1 ms."

**SSTF (shortest-seek-time-first)** always serves the pending request whose cylinder is nearest to the current head position (slide p14; the glossary of Silberschatz 10e defines it as sorting requests by the seek time required, shortest first). Only the cylinder (second field of [sector, cylinder, platter]) matters, and only cylinder-to-cylinder movement is priced at 1 ms per cylinder.

Cylinder queue (arrival order): 4, 34, 10, 7, 19, 73, 2, 15, 6, 20; head at cylinder 50.

| Step | From -> to | Cylinders moved |
|---|---|---|
| 1 | 50 -> 34 | 16 |
| 2 | 34 -> 20 | 14 |
| 3 | 20 -> 19 | 1 |
| 4 | 19 -> 15 | 4 |
| 5 | 15 -> 10 | 5 |
| 6 | 10 -> 7 | 3 |
| 7 | 7 -> 6 | 1 |
| 8 | 6 -> 4 | 2 |
| 9 | 4 -> 2 | 2 |
| 10 | 2 -> 73 | 71 |

Service order: 34, 20, 19, 15, 10, 7, 6, 4, 2, 73. Total movement = 16 + 14 + 1 + 4 + 5 + 3 + 1 + 2 + 2 + 71 = **119 cylinders**, so

**time = 119 cylinders x 1 ms = 119 ms** (code-checked; there were no distance ties).

Remark: the far request at 73 is served last, which shows how SSTF can postpone distant requests (starvation). For comparison FCFS on the same queue needs 276 cylinders = 276 ms.

Draw/refer: ch10-mass_storage slide 14 (SSTF head movement).

---

### 2025-Q1b  [3 marks]
> **Question (as printed):** "Suppose requests for disk access are concentrated in the middle of the disk. Which disk scheduling technique will be advantageous in this scenario. Justify your answer."

**Answer: SSTF (shortest-seek-time-first)** is the most advantageous. (Safe alternative if starvation matters: LOOK/C-LOOK.)

**Justification.**
- The access time of an HDD is dominated by seek time, and seek time is roughly proportional to the distance the arm travels (slides p7, p10). If all requests lie in a narrow band in the middle, the nearest pending request is always only a few cylinders away. SSTF always picks that nearest request, so the arm shuffles locally and the total head movement is close to the minimum (SSTF behaves like SJF for the disk, slide p14).
- SSTF also naturally favours middle cylinders (the arm is most often in the middle), which is exactly where the load is. The usual SSTF weakness, starvation of far-away requests, is small here because almost no requests are far away.
- The alternatives waste movement: **SCAN / C-SCAN** run the arm to the physical end of the disk (§11.2.2-11.2.3) and C-SCAN even flies back across the whole disk, although there are no requests near the ends; **FCFS** serves requests in arrival order and zig-zags inside the cluster, giving a much longer total movement than SSTF (§11.2.1).
- If requests keep arriving and fairness must be guaranteed, **LOOK / C-LOOK** are the next best choice: the arm sweeps only between the outermost pending requests (slide p19), so it still stays inside the busy middle band and no request starves.

---

## 2024

### 2024-Q1C  [5 marks]
> **Question (as printed):** "The following disk requests are received by the disk controller at the same time [Disk requests come in the form {sector number, cylinder number, platter number}]: [150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]. Currently head is positioned at sector number 100 of cylinder 32. Using First Come First Served (FCFS), find out the no. of times the direction of the move changes."

**Only the cylinder number of each request matters for the arm movement** (all heads sit on one arm assembly, so the sector and platter fields do not move the arm). Requests are [sector, cylinder, platter], so the cylinder queue is 98, 37, 14, 124, 65, 67 and the head starts at cylinder 32. FCFS serves them strictly in arrival order (Silberschatz 10e, §11.2.1):

| Move | Cylinders moved | Direction | Direction change? |
|---|---|---|---|
| 32 -> 98 | 66 | up | (first move) |
| 98 -> 37 | 61 | down | **1** |
| 37 -> 14 | 23 | down | no |
| 14 -> 124 | 110 | up | **2** |
| 124 -> 65 | 59 | down | **3** |
| 65 -> 67 | 2 | up | **4** |

Total head movement = 66 + 61 + 23 + 110 + 59 + 2 = 321 cylinders. The head reverses at cylinders 98, 14, 124 and 65, so **the direction of the move changes 4 times** (code-checked, `wave4_ch11_verify_output.txt`).

Draw/refer: ch10-mass_storage slide 13 (FCFS head-movement zig-zag).

**Answer: 4.**

---

### 2024-Q2C  [4 marks]
> **Question (as printed):** "How does SCAN disk scheduling technique work? Compare SCAN with CSCAN."

**Working of SCAN (elevator algorithm; Silberschatz 10e, §11.2.2).** The arm starts at one end of the disk and moves towards the other end, servicing every pending request at the cylinder it reaches. On reaching the other end the direction of movement is reversed and servicing continues on the way back; the head thus sweeps back and forth over the disk, like an elevator that serves all requests going up and then all requests going down. The direction of movement must be known in addition to the head position. A request just in front of the head is served almost immediately; one just behind it must wait until the arm goes to the end, reverses and comes back.

**C-SCAN (Circular SCAN, §11.2.3).** The head also sweeps from one end to the other servicing requests, but when it reaches the far end it **immediately returns to the beginning without servicing anything on the return trip**, and starts the next sweep in the same direction. The cylinders are treated as a circular list that wraps from the last cylinder to the first. It gives a more uniform wait time.

**Comparison.**

| Point | SCAN | C-SCAN |
|---|---|---|
| Requests served | In **both** directions of the sweep | In **one** direction only; return trip is a fly-back with no service |
| Waiting time | Non-uniform: after the arm turns, the cylinders just visited have few requests ahead, while the far end holds the densest and longest-waiting requests; a request just behind the head waits almost two sweeps | More uniform: every request waits for at most one sweep plus the return |
| Head movement | Less total movement per request served (no idle return) | The fly-back is non-productive movement, but it is one fast jump |
| Starvation | None (bounded wait) | None (bounded wait) |
| Under heavy load | Both perform better than SSTF/FCFS (§11.2.4) | Both perform better than SSTF/FCFS (§11.2.4); preferred when uniform wait matters |

Small code-checked illustration (queue 98, 37, 14, 124, 65, 67; head at 32 moving up; disk cylinders 0..149): SCAN moves 32 -> 149 -> 14 = **252 cylinders** with 1 reversal; C-SCAN moves 32 -> 149 (117 cylinders), flies back 149 -> 0 (149 cylinders) and then climbs 0 -> 14 (14 cylinders): 131 cylinders of seek plus the 149-cylinder fly-back. Both serve the same requests; C-SCAN's order is 37, 65, 67, 98, 124, 14 as well, but 14 is reached on a fresh upward sweep rather than the return sweep.

Draw: slide 16 (SCAN) and slide 18 (C-SCAN).

![ch10 slide 16 - SCAN head movement (book example)](../images/ch10-mass_storage_p16.png)

![ch10 slide 18 - C-SCAN head movement (book example)](../images/ch10-mass_storage_p18.png)

---

### 2024-Q5E  [5 marks]
> **Question (as printed):** "Disk requests come into the disk driver for cylinders [210, 151,6] ,[190, 223,4], [120,128,3], [150,109,5], [100,238,5], [120,142,1], [135,243,2] in that order. A seek takes 1.5 msec per cylinder move. What is the total seek time to execute all requests for the following disk scheduling policies: (i) Shortest Seek Time First and (ii) C-SCAN (initially moving up from cylinder 0 towards cylinder 299). In all cases disk arm is initially at cylinder 117. Assume the disk arm flies back to cylinder 0 at a rate of 0.5 msec per cylinder. Compare the seek times and comment."

**Reading of the data (flagged).** Each triple is [sector, cylinder, platter] (the form used in the other paper questions, and the same cylinder list 151, 223, 128, 109, 238, 142, 243 as 2019-Q7c). The cylinder queue is therefore **151, 223, 128, 109, 238, 142, 243**; arm at 117; disk 0..299; seek 1.5 ms/cylinder; fly-back 0.5 ms/cylinder.

**(i) SSTF.** Nearest first: 117 -> 109 (8; 109 is nearer than 128 at 11) -> 128 (19) -> 142 (14) -> 151 (9) -> 223 (72) -> 238 (15) -> 243 (5).
Total = 8 + 19 + 14 + 9 + 72 + 15 + 5 = **142 cylinders**; time = 142 x 1.5 = **213.0 ms** (1 direction change).

**(ii) C-SCAN, moving up.** 117 -> 128 (11) -> 142 (14) -> 151 (9) -> 223 (72) -> 238 (15) -> 243 (5) -> end cylinder 299 (56), then **fly back 299 -> 0** (299 cylinders), then climb 0 -> 109 (109) to serve the only remaining request.
- Seek cylinders = 11 + 14 + 9 + 72 + 15 + 5 + 56 + 109 = 291; seek time = 291 x 1.5 = 436.5 ms.
- Fly-back = 299 x 0.5 = 149.5 ms.
- **Total = 436.5 + 149.5 = 586.0 ms.**

| Policy | Cylinders | Time |
|---|---|---|
| SSTF | 142 | **213.0 ms** |
| C-SCAN | 291 seek + 299 fly-back | **586.0 ms** |

**Comment.** C-SCAN takes about 2.75 times as long as SSTF (586.0 / 213.0 = 2.75; 373 ms more). All requests lie between cylinders 109 and 243, in the middle of a 0..299 disk. SSTF stays inside that band, whereas C-SCAN wastes travel on the empty stretches: 56 cylinders to the end, a 299-cylinder fly-back, and 109 cylinders to climb back to the first request. SSTF's price is that it can starve distant requests and has high variance of waiting time, while C-SCAN guarantees a bounded, uniform wait; with a fixed batch of requests all present at once (as here) SSTF is clearly faster.

*Alternative reading (arm turns at the last request, i.e. C-LOOK):* up to 243 (126 cylinders = 189.0 ms), fly back 243 -> 109 (134 x 0.5 = 67.0 ms) = **256.0 ms**; the conclusion (SSTF is still faster) is unchanged.

Draw/refer: slide 14 (SSTF) and slide 17-18 (C-SCAN).

![ch10 slide 14 - SSTF head movement (book example)](../images/ch10-mass_storage_p14.png)

---

### 2024-Q6F  [5 marks]
> **Question (as printed):** "Disk requests come into the disk driver for cylinders [210, 151,6] ,[190, 223,4], [120,128,3], [150,109,5], [100,238,5], [120,142,1], [135,243,2] in that order. A seek takes 2 msec per cylinder move. What is the total seek time to execute all requests for the following disk scheduling policies: (i) First Come First Served (FCFS) and (ii) LOOK (initially moving up from cylinder 0 towards cylinder 299). In all cases disk arm is initially at cylinder 117. Assume the disk arm flies back to cylinder 0 at a rate of 0.5 msec per cylinder. Compare the seek times and comment."

**Reading of the data (flagged).** Triples are [sector, cylinder, platter]; the cylinder queue is **151, 223, 128, 109, 238, 142, 243**; arm at 117, moving up; disk 0..299; seek 2 ms/cylinder. The printed fly-back rate (0.5 ms/cylinder) is not needed: FCFS and LOOK never fly back (only C-SCAN/C-LOOK do).

**(i) FCFS (arrival order).** 117 -> 151 (34) -> 223 (72) -> 128 (95) -> 109 (19) -> 238 (129) -> 142 (96) -> 243 (101).
Total = 34 + 72 + 95 + 19 + 129 + 96 + 101 = **546 cylinders**; time = 546 x 2 = **1092.0 ms** (4 direction changes).

**(ii) LOOK, moving up.** Serve upwards 128, 142, 151, 223, 238, 243, reverse at the last request in that direction (243, not at 299), then serve 109: 117 -> 128 (11) -> 142 (14) -> 151 (9) -> 223 (72) -> 238 (15) -> 243 (5) -> 109 (134).
Total = 11 + 14 + 9 + 72 + 15 + 5 + 134 = **260 cylinders**; time = 260 x 2 = **520.0 ms** (1 reversal, at 243).

| Policy | Cylinders | Time |
|---|---|---|
| FCFS | 546 | **1092.0 ms** |
| LOOK | 260 | **520.0 ms** |

**Comment.** LOOK needs less than half the time of FCFS (1092.0 / 520.0 = 2.10; 572 ms or 52.4 % saved), because FCFS follows the arrival order and makes long back-and-forth swings (for example 128 -> 109 -> 238 -> 142 -> 243), whereas LOOK sweeps once up and once down and never goes to the unused ends. FCFS is fair and simple but gives the worst throughput; LOOK is not starvation-prone and its wait is bounded by two sweeps.

*Alternatives (same code):* strict SCAN going to cylinder 299 first would be 372 cylinders = 744.0 ms; C-LOOK (jump back to 109 at the fly-back rate) = 126 x 2 + 134 x 0.5 = 319.0 ms. In every reading LOOK/C-LOOK beat FCFS.

Draw/refer: slide 19-20 (C-LOOK; LOOK is the same sweep but reverses and serves on the way back).

![ch10 slide 20 - C-LOOK head movement (book example; LOOK reverses at the last request instead of jumping back)](../images/ch10-mass_storage_p20.png)

---

## 2023

### 2023-Q1D  [4 marks]
> **Question (as printed):** "The following disk requests are received by the disk controller at the same time [Disk requests come in the form (sector number, cylinder number, platter number)]: [150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]. Currently head is positioned at sector number 100 of cylinder 32. Using First Come First Served (FCFS), find out the no. of times the direction of the move changes. a. 5  b. 6  c. 7  d. none of the above"

**Only the cylinder number of each request matters for the arm movement** (all heads sit on one arm assembly, so the sector and platter fields do not move the arm). Requests are [sector, cylinder, platter], so the cylinder queue is 98, 37, 14, 124, 65, 67 and the head starts at cylinder 32. FCFS serves them strictly in arrival order (Silberschatz 10e, §11.2.1):

| Move | Cylinders moved | Direction | Direction change? |
|---|---|---|---|
| 32 -> 98 | 66 | up | (first move) |
| 98 -> 37 | 61 | down | **1** |
| 37 -> 14 | 23 | down | no |
| 14 -> 124 | 110 | up | **2** |
| 124 -> 65 | 59 | down | **3** |
| 65 -> 67 | 2 | up | **4** |

Total head movement = 66 + 61 + 23 + 110 + 59 + 2 = 321 cylinders. The head reverses at cylinders 98, 14, 124 and 65, so **the direction of the move changes 4 times** (code-checked, `wave4_ch11_verify_output.txt`).

Draw/refer: ch10-mass_storage slide 13 (FCFS head-movement zig-zag).

**Answer: option (d) none of the above** (the computed value is 4; the printed options 5, 6 and 7 are all wrong).

---

### 2023-Q8a  [4 marks]
> **Question (as printed):** "What is rotational latency? How does rotational latency affect performance of disk request access?"

**Rotational latency** is the additional time, after the arm has reached the right cylinder, that the disk must wait for the desired sector to rotate under the read-write head (Silberschatz 10e, §11.1 and §11.2). It is the second part of the positioning (random-access) time, after the seek time.
- Worst case it is one full rotation, best case zero, so on average it is **half a rotation**: average latency = 1/2 x (60 / RPM) seconds (slide p7).
- Code-checked values: 5,400 RPM: full rotation 11.111 ms, average latency 5.556 ms; 7,200 RPM: 8.333 ms and 4.167 ms; 10,000 RPM: 6.000 ms and 3.000 ms; 15,000 RPM: 4.000 ms and 2.000 ms.

Draw/refer: ch10-mass_storage slide 6 (moving-head disk mechanism: platter, track, sector, cylinder, arm assembly, read-write head).

**How rotational latency affects the performance of a disk request.**
- The time to access a block is seek time + rotational latency + transfer time (+ controller overhead). The latency is paid on every random access, and it is of the same order as the seek (several ms) while the transfer itself is tiny: for a 4 KB block on a 7,200 RPM disk with 5 ms average seek, 4.17 ms average latency, 0.1 ms controller overhead and 0.031 ms transfer, the average I/O time is about 9.3 ms (slide p8). Seek plus latency are nearly all of it, so latency directly limits the number of random I/Os per second.
- A faster spindle (higher RPM) lowers latency: 5,400 RPM gives 5.556 ms average, 15,000 RPM only 2.000 ms.
- The OS can reduce seek time by ordering requests (FCFS, SSTF, SCAN ...), but rotational latency is hard to optimise in the OS because the exact rotational position of the platter is not known to it (slide p21); modern drives map logical blocks to physical positions themselves and the controller can reorder requests by sector. Sequential access avoids most latency, because consecutive sectors pass under the head one after another.

![ch10 slide 6 - moving-head disk mechanism: platter, track, sector, cylinder, arm, read-write head](../images/ch10-mass_storage_p06.png)

---

### 2023-Q8b  [4 marks]
> **Question (as printed):** "What is seek time? Why or why not is it considered to affect performance of disk request access?"

**Seek time** is the time the disk arm takes to move the read-write heads to the cylinder that holds the desired sector (Silberschatz 10e, §11.1 and §11.2). It is one of the two parts of a disk's positioning (random-access) time; the other part is the rotational latency.
- It is a purely mechanical delay: the arm assembly must start, travel across the cylinders and settle. It grows with the *seek distance* (number of cylinders crossed), so "seek time is roughly proportional to seek distance" (slide p10). On a modern HDD it is a few milliseconds (about 3 to 12 ms; 9 ms is common on desktop drives, slide p7).
- Only the cylinder number matters: all heads sit on one arm assembly, so choosing another platter (head) of the same cylinder needs no arm movement.

Draw/refer: ch10-mass_storage slide 6 (moving-head disk mechanism: platter, track, sector, cylinder, arm assembly, read-write head).

**Does seek time affect the performance of disk request access? Yes, it is the dominant factor.**
- Access time = seek time + rotational latency + transfer time (+ controller overhead), and seek time is the largest and most variable term. It is mechanical (milliseconds, against nanoseconds for memory), and it depends on how far the arm must move, so the order in which requests are served changes the total time. "Seek time is approximately seek distance" (slide p10).
- Example from the book/slides (queue 98, 183, 37, 122, 14, 124, 65, 67 with head at 53): FCFS moves the head 640 cylinders but SSTF only 236 (SCAN to cylinder 0 is also 236; the slide counts 208 because it turns at cylinder 14), so the same requests cost very different seek times depending on the algorithm (Fig. 11.6 and slides p13-p16; code-checked).
- That is why the OS spends effort on disk scheduling, to minimise total head movement and so raise disk bandwidth (bytes transferred divided by total time, §11.2), and why sequential access (no arm movement) is the fastest pattern.
- Seek time is *not* the only factor: rotational latency and transfer time add to it, but only the seek part can be easily reduced by OS-level request ordering.

---

### 2023-Q8c  [4 marks]
> **Question (as printed):** "Suppose requests to disk are concentrated at one end of the disk. Which disk scheduling technique would be appropriate to be implemented? Justify your answer."

**Answer: SSTF (shortest-seek-time-first).** (If starvation must be excluded: LOOK / C-LOOK.)

**Justification.**
- Seek time is roughly proportional to arm travel (slide p10), so the best algorithm keeps the arm inside the busy region. With all requests near one end (say the low cylinders), the nearest pending request is always very close, so SSTF keeps the arm in that region and its total head movement is close to the minimum (SSTF behaves like SJF for the disk, slide p14).
- **SCAN and C-SCAN are wasteful here**: they run the arm to the physical end of the disk (§11.2.2) and C-SCAN additionally flies back across the whole disk (§11.2.3), although there are no requests in the far part; every sweep spends most of its time in empty territory.
- **FCFS** serves in arrival order and zig-zags within the cluster (§11.2.1), so it moves the arm more than necessary.
- SSTF's weakness is starvation of an occasional far-away request, but with requests concentrated at one end there are few such requests. If a bounded wait must be guaranteed, use **LOOK** (or C-LOOK): the arm sweeps only up to the last request in each direction (slide p19), so it does not travel to the empty end and no request starves.

---

### 2023-Q8d  [4 marks]
> **Question (as printed):** "Suppose requests to a disk are scattered all over the disk. Which disk scheduling technique would be appropriate to be implemented in such case? Justify your answer."

**Answer: C-SCAN** (SCAN, or in practice LOOK / C-LOOK, are equally good; the choice among them is about uniform waiting).

**Justification.**
- When requests are spread uniformly over the whole disk the arm has to visit all regions anyway, so a sweep over the full disk is not wasted. SCAN and C-SCAN serve requests in cylinder order during each sweep, so total head movement is small, and they bound the waiting time of every request (at most about two sweeps for SCAN, one sweep plus the return for C-SCAN) so there is **no starvation** (§11.2.2-11.2.4).
- The book states that SCAN and C-SCAN perform better for systems that place a heavy load on the disk, because they are less likely to cause starvation (§11.2.4).
- **C-SCAN** gives a more uniform wait time than SCAN: after a reversal SCAN meets few requests ahead of it while the densest, longest-waiting requests lie at the far end (§11.2.2), whereas C-SCAN treats the cylinders as a circular list and serves all positions alike (§11.2.3).
- **SSTF** is a poor choice with scattered requests: it favours the middle cylinders and can starve those at the extremes, and the variance of waiting time is high. **FCFS** makes long random jumps (average seek about one third of the disk, slide p7), so it has the worst throughput under load.

---

## 2022

### 2022-Q25  [2 marks]
> **Question (as printed):** "Consider a storage disk with 8 platters (numbered as 0...7), 150 cylinders (numbered as 0...149), and 256 sectors per track (numbered as 0, 1, ... 255). Disk requests come in the form [sector number, cylinder number, platter number]. The following disk requests are received by the disk controller at the same time: [150, 72, 0], [120, 134, 4], [160, 20, 1], [202, 86, 3], [236, 116, 5], [138, 16, 2]. Currently head is positioned at sector number 100 of cylinder 80, and is moving towards higher cylinder numbers. The average power dissipation in moving the head over 100 cylinders is 20 milliwatts and for reversing the direction of the head movement once is 15 milliwatts. Considering Shortest Seek Time First (SSTF), what is the dissipated power? a) 45  b) 80  c) 85  d) None of these"

Cylinder queue: 72, 134, 20, 86, 116, 16; head at 80, moving up.

SSTF order: 80 -> 86 (6, up) -> 72 (14, down) -> 116 (44, up) -> 134 (18, up) -> 20 (114, down) -> 16 (4, down).
- Total head movement = 6 + 14 + 44 + 18 + 114 + 4 = **200 cylinders**.
- Direction reversals: up -> down at 86, down -> up at 72, up -> down at 134 = **3 reversals** (the first move is up, equal to the initial direction, so it is not a reversal).
- Power = movement: 200 x (20 mW / 100 cylinders) = 40 mW; reversals: 3 x 15 mW = 45 mW; **total = 85 mW**.

**Answer: option (c) 85** (code-checked).

---

### 2022-Q26  [2 marks]
> **Question (as printed):** "Consider a storage disk with 8 platters (numbered as 0...7), 150 cylinders (numbered as 0...149), and 256 sectors per track (numbered as 0, 1, ... 255). Disk requests come in the form [sector number, cylinder number, platter number]. The following disk requests are received by the disk controller at the same time: [150, 4, 0], [120, 34, 4], [160, 10, 1], [202, 7, 3], [236, 19, 5], [138, 73, 2], [152, 2, 0], [120, 15, 4], [160, 6, 1], [202, 20, 3]. Currently head is positioned at sector number 100 of cylinder 50. Using shortest seek time first (SSTF), find out the time required to service all requests if time taken to move from one cylinder to another is 1 ms. a) 119 ms  b) 98 ms  c) 121 ms  d) none of the above"

**SSTF (shortest-seek-time-first)** always serves the pending request whose cylinder is nearest to the current head position (slide p14; the glossary of Silberschatz 10e defines it as sorting requests by the seek time required, shortest first). Only the cylinder (second field of [sector, cylinder, platter]) matters, and only cylinder-to-cylinder movement is priced at 1 ms per cylinder.

Cylinder queue (arrival order): 4, 34, 10, 7, 19, 73, 2, 15, 6, 20; head at cylinder 50.

| Step | From -> to | Cylinders moved |
|---|---|---|
| 1 | 50 -> 34 | 16 |
| 2 | 34 -> 20 | 14 |
| 3 | 20 -> 19 | 1 |
| 4 | 19 -> 15 | 4 |
| 5 | 15 -> 10 | 5 |
| 6 | 10 -> 7 | 3 |
| 7 | 7 -> 6 | 1 |
| 8 | 6 -> 4 | 2 |
| 9 | 4 -> 2 | 2 |
| 10 | 2 -> 73 | 71 |

Service order: 34, 20, 19, 15, 10, 7, 6, 4, 2, 73. Total movement = 16 + 14 + 1 + 4 + 5 + 3 + 1 + 2 + 2 + 71 = **119 cylinders**, so

**time = 119 cylinders x 1 ms = 119 ms** (code-checked; there were no distance ties).

Remark: the far request at 73 is served last, which shows how SSTF can postpone distant requests (starvation). For comparison FCFS on the same queue needs 276 cylinders = 276 ms.

Draw/refer: ch10-mass_storage slide 14 (SSTF head movement).

**Answer: option (a) 119 ms.**

---

### 2022-Q27  [2 marks]
> **Question (as printed):** "Consider a storage disk with 8 platters (numbered as 0...7), 150 cylinders (numbered as 0...149), and 256 sectors per track (numbered as 0, 1, ... 255). Disk requests come in the form [sector number, cylinder number, platter number]. The following disk requests are received by the disk controller at the same time: [150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]. Currently head is positioned at sector number 100 of cylinder 32. Using First Come First Served (FCFS), find out the no. of disk head moves and the no. of times the direction of the move changes. a) 319, 5  b) 298, 6  c) 321, 4  d) none of the above"

**Only the cylinder number of each request matters for the arm movement** (all heads sit on one arm assembly, so the sector and platter fields do not move the arm). Requests are [sector, cylinder, platter], so the cylinder queue is 98, 37, 14, 124, 65, 67 and the head starts at cylinder 32. FCFS serves them strictly in arrival order (Silberschatz 10e, §11.2.1):

| Move | Cylinders moved | Direction | Direction change? |
|---|---|---|---|
| 32 -> 98 | 66 | up | (first move) |
| 98 -> 37 | 61 | down | **1** |
| 37 -> 14 | 23 | down | no |
| 14 -> 124 | 110 | up | **2** |
| 124 -> 65 | 59 | down | **3** |
| 65 -> 67 | 2 | up | **4** |

Total head movement = 66 + 61 + 23 + 110 + 59 + 2 = 321 cylinders. The head reverses at cylinders 98, 14, 124 and 65, so **the direction of the move changes 4 times** (code-checked, `wave4_ch11_verify_output.txt`).

Draw/refer: ch10-mass_storage slide 13 (FCFS head-movement zig-zag).

**Number of disk head moves (cylinders moved) = 321 and direction changes = 4, so the answer is option (c) 321, 4.**

---

### 2022-Q28  [2 marks]
> **Question (as printed):** "Consider a storage disk with 8 platters (numbered as 0...7), 150 cylinders (numbered as 0...149), and 256 sectors per track (numbered as 0, 1, ... 255). Disk requests come in the form [sector number, cylinder number, platter number]. The following disk requests are received by the disk controller at the same time: [150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]. Currently head is positioned at sector number 100 of cylinder 32, and is moving towards higher cylinder numbers. Using SCAN, find out the no. of disk head moves and the no. of times the direction of the move changes. a) 202, 1  b) 212, 2  c) 221, 4  d) none of the above"

Cylinder queue: 98, 37, 14, 124, 65, 67; head at 32 moving up; cylinders 0..149 (SCAN, Silberschatz 10e §11.2.2).

**Primary reading (SCAN as defined in the book: the arm goes to the end of the disk before reversing).**
32 -> 37 (5) -> 65 (28) -> 67 (2) -> 98 (31) -> 124 (26) -> **149 (25, end of disk)** -> 14 (135).
Service order: 37, 65, 67, 98, 124, then 14 on the way back. Head moves = 5 + 28 + 2 + 31 + 26 + 25 + 135 = **252 cylinders**; direction changes = **1** (at cylinder 149). 252, 1 is not among the options, so **option (d) none of the above**.

**Alternative reading (arm reverses at the last request, 124, i.e. LOOK).**
32 -> 124 (92) -> 14 (110) = **202 cylinders**, 1 direction change: this is **option (a) 202, 1**. If the examiner's SCAN means "turn at the last request", write (a).

(Both values are code-checked. In the answer script state which version of SCAN you use; the book version is the first one.)

Draw/refer: slide 16 (SCAN head movement).

---

### 2022-Q30  [2 marks]
> **Question (as printed):** "What is seek time? What is rotational latency?"

**Seek time** is the time the disk arm takes to move the read-write heads to the cylinder that holds the desired sector (Silberschatz 10e, §11.1 and §11.2). It is one of the two parts of a disk's positioning (random-access) time; the other part is the rotational latency.
- It is a purely mechanical delay: the arm assembly must start, travel across the cylinders and settle. It grows with the *seek distance* (number of cylinders crossed), so "seek time is roughly proportional to seek distance" (slide p10). On a modern HDD it is a few milliseconds (about 3 to 12 ms; 9 ms is common on desktop drives, slide p7).
- Only the cylinder number matters: all heads sit on one arm assembly, so choosing another platter (head) of the same cylinder needs no arm movement.

Draw/refer: ch10-mass_storage slide 6 (moving-head disk mechanism: platter, track, sector, cylinder, arm assembly, read-write head).

**Rotational latency** is the additional time, after the arm has reached the right cylinder, that the disk must wait for the desired sector to rotate under the read-write head (Silberschatz 10e, §11.1 and §11.2). It is the second part of the positioning (random-access) time, after the seek time.
- Worst case it is one full rotation, best case zero, so on average it is **half a rotation**: average latency = 1/2 x (60 / RPM) seconds (slide p7).
- Code-checked values: 5,400 RPM: full rotation 11.111 ms, average latency 5.556 ms; 7,200 RPM: 8.333 ms and 4.167 ms; 10,000 RPM: 6.000 ms and 3.000 ms; 15,000 RPM: 4.000 ms and 2.000 ms.

Draw/refer: ch10-mass_storage slide 6 (moving-head disk mechanism: platter, track, sector, cylinder, arm assembly, read-write head).

---

## 2021

### 2021-Q5b  [8+4 marks]
> **Question (as printed):** "Disk requests come into the disk driver for cylinders 5, 29, 11, 91, 38, 14, 24, 19, 82, 41, 27, 78, 56, 97, 33 in that order. A seek takes 2.5 msec per cylinder move. What is the total seek time to access all blocks for the following disk scheduling policies: (i) SCAN and (ii) C-SCAN (for both cases consider disk arm to be initially at cylinder 17 and moving towards cylinder 99). Assume the disk arm flies back to cylinder 0 at a rate of 1.5 msec per cylinder. Compare the seek times and comment."

**Assumptions.** Disk cylinders 0..99 (the arm moves "towards cylinder 99", which is taken as the last cylinder); arm at 17, moving up; seek 2.5 ms/cylinder; fly-back (C-SCAN only) 1.5 ms/cylinder. Sorted pending cylinders: below 17: 5, 11, 14; above 17: 19, 24, 27, 29, 33, 38, 41, 56, 78, 82, 91, 97.

**(i) SCAN (8 marks).** Up to the end, reverse, serve the rest on the way down: 17 -> 19 -> 24 -> 27 -> 29 -> 33 -> 38 -> 41 -> 56 -> 78 -> 82 -> 91 -> 97 (80 cylinders) -> 99 (2) -> 14 (85) -> 11 (3) -> 5 (6).
- Upward 17 -> 99 = 82 cylinders; downward 99 -> 5 = 94 cylinders; **total = 176 cylinders**.
- Seek time = 176 x 2.5 = **440.0 ms** (1 reversal).

**(ii) C-SCAN (8 marks).** Up to 99 serving 19 ... 97 (82 cylinders), **fly back 99 -> 0 without service** (99 cylinders at 1.5 ms), then climb 0 -> 5 -> 11 -> 14 (14 cylinders) serving the remaining requests.
- Seek cylinders = 82 + 14 = 96; seek time = 96 x 2.5 = 240.0 ms.
- Fly-back time = 99 x 1.5 = 148.5 ms.
- **Total = 240.0 + 148.5 = 388.5 ms.**

| Policy | Cylinders | Time |
|---|---|---|
| SCAN | 176 | **440.0 ms** |
| C-SCAN | 96 seek + 99 fly-back | **388.5 ms** |

**Compare and comment (4 marks).** With these prices C-SCAN is faster by 51.5 ms (about 11.7 %, 440.0 / 388.5 = 1.13). SCAN's return sweep 99 -> 5 is 94 cylinders priced at the slow seek rate (2.5 ms), whereas C-SCAN replaces it by a fly-back priced at only 1.5 ms plus a short 14-cylinder climb. The result therefore depends on the fly-back being cheaper than a normal seek. Apart from total time, C-SCAN gives the more uniform waiting time (all requests wait for one sweep), SCAN serves requests in both directions but leaves the cylinders at the extremes waiting longest (§11.2.2-11.2.3). Both avoid starvation.

*Alternative reading (arm turns at the last request, 97):* LOOK = 172 cylinders = 430.0 ms; C-LOOK = 89 x 2.5 + 92 x 1.5 = 360.5 ms. C-type is still cheaper, so the comment holds.

Draw/refer: slides 16 (SCAN) and 18 (C-SCAN).

---

### 2021-Q6c  [6+4 marks]
> **Question (as printed):** "Disk requests come into the disk driver for cylinders 5, 29, 11, 91, 38, 14, 24, 19, 82, 41, 27, 78, 56, 97, 33 in that order. A seek takes 2 msec per cylinder move. What is the total seek time to access all blocks for the First Come First Served (FCFS) disk scheduling policy. Initially the disk arm is at cylinder 11. What are the disadvantages of the FCFS disk scheduling algorithm?"

**Total seek time (6 marks).** FCFS serves the requests in arrival order (Silberschatz 10e, §11.2.1); arm at 11:

| Move | Cylinders | Move | Cylinders |
|---|---|---|---|
| 11 -> 5 | 6 | 19 -> 82 | 63 |
| 5 -> 29 | 24 | 82 -> 41 | 41 |
| 29 -> 11 | 18 | 41 -> 27 | 14 |
| 11 -> 91 | 80 | 27 -> 78 | 51 |
| 91 -> 38 | 53 | 78 -> 56 | 22 |
| 38 -> 14 | 24 | 56 -> 97 | 41 |
| 14 -> 24 | 10 | 97 -> 33 | 64 |
| 24 -> 19 | 5 | | |

Total head movement = **516 cylinders**; seek time = 516 x 2 = **1032 ms** (code-checked; the head reverses direction 12 times).

**Disadvantages of FCFS (4 marks).**
- **Long total head movement and poor throughput**: requests are not reordered, so the arm swings wildly across the disk. Here it jumps 11 -> 91, 97 -> 33, 19 -> 82 although requests close to its position are waiting. The book's own example (queue 98, 183, 37, 122, 14, 124, 65, 67, head at 53) needs 640 cylinders under FCFS; the "wild swing from 122 to 14 and back to 124" shows the problem (§11.2.1).
- **Large average seek time and waiting time**, and high variance under heavy load, since a request's service time depends on what arrived before it.
- It makes no attempt to exploit locality or to bunch nearby requests; requests for nearby cylinders (such as 37 and 14 in the book's example) are not served together.
- It ignores rotational latency and priorities.
- Its only merit is fairness (no starvation) and simplicity; when the queue usually holds one request all algorithms behave like FCFS (§11.2.4).

Draw/refer: slide 13 (FCFS zig-zag).

![ch10 slide 13 - FCFS head movement, 640 cylinders for the book queue](../images/ch10-mass_storage_p13.png)

---

## 2019

### 2019-Q7b  [2 marks]
> **Question (as printed):** "What is *seek time*?"

**Seek time** is the time the disk arm takes to move the read-write heads to the cylinder that holds the desired sector (Silberschatz 10e, §11.1 and §11.2). It is one of the two parts of a disk's positioning (random-access) time; the other part is the rotational latency.
- It is a purely mechanical delay: the arm assembly must start, travel across the cylinders and settle. It grows with the *seek distance* (number of cylinders crossed), so "seek time is roughly proportional to seek distance" (slide p10). On a modern HDD it is a few milliseconds (about 3 to 12 ms; 9 ms is common on desktop drives, slide p7).
- Only the cylinder number matters: all heads sit on one arm assembly, so choosing another platter (head) of the same cylinder needs no arm movement.

Draw/refer: ch10-mass_storage slide 6 (moving-head disk mechanism: platter, track, sector, cylinder, arm assembly, read-write head).

---

### 2019-Q7c  [8+4 marks]
> **Question (as printed):** "Disk requests come into the disk driver for cylinders 151, 223, 128, 109, 238, 142, 243 in that order. A seek takes 2 msec per cylinder move. What is the total seek time to access all blocks for the following disk scheduling policies: (i) Shortest Seek Time First and (ii) C-SCAN (initially moving up from cylinder 0 towards cylinder 299). In all cases disk arm is initially at cylinder 117. Assume the disk arm flies back to cylinder 0 at a rate of 1.5 msec per cylinder. Compare the seek times and comment."

**Data.** Cylinder queue 151, 223, 128, 109, 238, 142, 243; arm at 117; disk 0..299; seek 2 ms/cylinder; fly-back 1.5 ms/cylinder.

**(i) SSTF (8 marks, with (ii)).** 117 -> 109 (8) -> 128 (19) -> 142 (14) -> 151 (9) -> 223 (72) -> 238 (15) -> 243 (5).
Total = **142 cylinders**; time = 142 x 2 = **284.0 ms**.

**(ii) C-SCAN, moving up.** 117 -> 128 (11) -> 142 (14) -> 151 (9) -> 223 (72) -> 238 (15) -> 243 (5) -> end 299 (56), **fly back 299 -> 0** (299 cylinders), climb 0 -> 109 (109).
- Seek cylinders = 11 + 14 + 9 + 72 + 15 + 5 + 56 + 109 = 291; seek time = 291 x 2 = 582.0 ms.
- Fly-back = 299 x 1.5 = 448.5 ms.
- **Total = 582.0 + 448.5 = 1030.5 ms.**

| Policy | Cylinders | Time |
|---|---|---|
| SSTF | 142 | **284.0 ms** |
| C-SCAN | 291 seek + 299 fly-back | **1030.5 ms** |

**Compare and comment (4 marks).** C-SCAN needs about 3.63 times the time of SSTF (1030.5 / 284.0; 746.5 ms more). All the requests are packed between cylinders 109 and 243, so SSTF only moves 142 cylinders inside this band. C-SCAN must run to cylinder 299 (56 useless cylinders), fly back all the way to cylinder 0 (299 cylinders) and climb 109 cylinders before it can serve the one request below the starting point. SSTF is the fastest for this fixed batch but is not fair: it favours requests close to the arm and may starve distant ones when new requests keep arriving. C-SCAN is slower here but gives a bounded and uniform waiting time and no starvation.

*Alternative reading (arm turns at 243, C-LOOK):* 126 x 2 + 134 x 1.5 = 453.0 ms; SSTF (284.0 ms) is still faster.

---

### 2019-Q8d  [4+2 marks]
> **Question (as printed):** "Disk requests come into the disk driver for cylinders 151, 223, 128, 109, 238, 142, 243 in that order. A seek takes 2 msec per cylinder move. What is the total seek time to access all blocks for the SCAN disk scheduling policy. Initially the disk arm is at cylinder 117. What are the disadvantages of the SCAN disk scheduling algorithm?"

**Assumptions (the question is silent).** Direction: up, as in the companion question 2019-Q7c; disk cylinders 0..299 (also from 2019-Q7c); SCAN goes to the end of the disk before reversing (§11.2.2); 2 ms per cylinder; no fly-back (SCAN serves on the way back).

**Total seek time (4 marks).** 117 -> 128 (11) -> 142 (14) -> 151 (9) -> 223 (72) -> 238 (15) -> 243 (5) -> end 299 (56) -> back down to 109 (190).
Total = 11 + 14 + 9 + 72 + 15 + 5 + 56 + 190 = **372 cylinders**; time = 372 x 2 = **744.0 ms** (1 reversal, at 299).

*Alternative readings (code-checked):* (a) if the arm is initially moving **down**: 117 -> 109 (8) -> 0 (109) -> 243 (243) = 360 cylinders = **720.0 ms**; (b) if the arm reverses at the last request instead of at 299 (LOOK-style): 117 -> 243 -> 109 = 260 cylinders = **520.0 ms**.

**Disadvantages of SCAN (2 marks).**
- **Wasted movement**: the arm always travels to the physical end of the disk, even when no request lies there (here 56 cylinders from 243 to 299 with no work); LOOK avoids this.
- **Non-uniform waiting time**: after the arm turns, the cylinders just served have few new requests, while the densest, longest-waiting requests lie at the other end (§11.2.2). A request that arrives just behind the head must wait for the arm to go to the end and come back, nearly two sweeps. C-SCAN was designed to give a more uniform wait.
- It needs to know the direction of head movement as well as the head position, and under a pattern of repeated requests near the arm it can still delay distant requests (§11.2.4); modern controllers also hide true cylinder positions.

Draw/refer: slide 16 (SCAN head movement).

---

### 2019-Q8c  [2 marks]
> **Question (as printed):** "What is *rotational latency*?"

**Rotational latency** is the additional time, after the arm has reached the right cylinder, that the disk must wait for the desired sector to rotate under the read-write head (Silberschatz 10e, §11.1 and §11.2). It is the second part of the positioning (random-access) time, after the seek time.
- Worst case it is one full rotation, best case zero, so on average it is **half a rotation**: average latency = 1/2 x (60 / RPM) seconds (slide p7).
- Code-checked values: 5,400 RPM: full rotation 11.111 ms, average latency 5.556 ms; 7,200 RPM: 8.333 ms and 4.167 ms; 10,000 RPM: 6.000 ms and 3.000 ms; 15,000 RPM: 4.000 ms and 2.000 ms.

Draw/refer: ch10-mass_storage slide 6 (moving-head disk mechanism: platter, track, sector, cylinder, arm assembly, read-write head).

---
