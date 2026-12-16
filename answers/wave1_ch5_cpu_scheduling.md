# Wave 1 – Chapter 5: CPU Scheduling (22 questions)

Reference: Silberschatz 10th ed. §5.1 Basic concepts, §5.2 Criteria, §5.3 Algorithms (FCFS, SJF, SRTF, priority, RR, multilevel queue, multilevel feedback queue). Slides: ch6-scheduling (23 pp.; the slide deck numbers this chapter "6").

**All numericals below were computed by a simulator (`scripts/sched.py`, output in `sched_output.txt`) and checked by hand.**

**Formulas.** Turnaround time (TAT) = completion − arrival. Waiting time (WT) = TAT − burst. Response time = first CPU − arrival.

**Assumptions to write at the top of every numerical in the exam** (the papers ask you to "mention any assumptions"):
1. Context-switch time is zero.
2. Each process has a single CPU burst and no I/O.
3. Ties are broken by earlier arrival (FCFS).
4. Round robin: a process that arrives at the same instant a quantum expires is queued *before* the pre-empted process.

---

### 2019-Q4b  [(8+3) marks]
> **Question (as printed):** "Consider the following system with 4 processes. Find the *waiting time* of each process using (i) Shortest Remaining Time Next strategy and (ii) First Come First Served strategy. Provide a comparative analysis of the above mentioned strategies based on the results."
>
> | Process | Arrival time | Execution Time |
> |---|---|---|
> | A | 0 | 7 |
> | B | 3 | 3 |
> | C | 5 | 4 |
> | D | 7 | 5 |

**(i) SRTN (pre-emptive shortest job first)**
- t=0: only A, runs. t=3: B arrives with 3 < A's remaining 4, so B pre-empts A.
- t=5: C (4) arrives but B has 1 left, so B continues. t=6: B finishes; A has 4 left, C has 4, tie → A (earlier arrival). t=7: D (5) arrives; A has 3 left, so A continues.
- t=10: A finishes; C (4) before D (5).

Gantt: `| A 0-3 | B 3-6 | A 6-10 | C 10-14 | D 14-19 |`

| Process | Finish | TAT | WT = TAT − burst |
|---|---|---|---|
| A | 10 | 10 | 10 − 7 = **3** |
| B | 6 | 3 | 3 − 3 = **0** |
| C | 14 | 9 | 9 − 4 = **5** |
| D | 19 | 12 | 12 − 5 = **7** |

Average WT = 15/4 = **3.75**.

**(ii) FCFS** Gantt: `| A 0-7 | B 7-10 | C 10-14 | D 14-19 |`

| Process | Finish | TAT | WT |
|---|---|---|---|
| A | 7 | 7 | **0** |
| B | 10 | 7 | **4** |
| C | 14 | 9 | **5** |
| D | 19 | 12 | **7** |

Average WT = 16/4 = **4.00**.

**Comparative analysis**
- SRTN gives the lower average WT (3.75 vs 4.00), as expected: SJF-type policies minimise average waiting time (§5.3.2).
- The gain comes from B, whose WT falls from 4 to 0 because it jumps ahead of A. The price is paid by A, whose WT rises from 0 to 3. C and D are unchanged.
- SRTN needs the remaining burst times (unknowable in a real system; must be predicted), pre-empts and context-switches (one extra switch here), and can starve long jobs. FCFS is simple and cannot starve any process, but its waiting time depends on arrival order and long jobs delay short ones (convoy effect).
- Total completion time is the same (19) because the CPU is never idle.

**Draw:** two Gantt charts as above. Slides ch6-scheduling p7–8 (FCFS), p13 (SRTF example).

**Slide images (from the project slides):**

![ch6-scheduling p7](../images/ch6-scheduling_p07.png)

![ch6-scheduling p8](../images/ch6-scheduling_p08.png)

![ch6-scheduling p13](../images/ch6-scheduling_p13.png)

---
### 2019-Q5a  [(3+2) marks]
> **Question (as printed):** "What is the concept of *Multilevel Feedback Queue* scheduling strategy? What is *aging*?"

**Multilevel feedback queue (MLFQ), §5.3.6.**
The ready queue is split into several queues of different priority, and a process can **move between queues** (unlike plain multilevel queues, where assignment is permanent). The idea is to separate processes by the behaviour of their CPU bursts:
- A process that uses too much CPU time is demoted to a lower-priority queue.
- I/O-bound and interactive processes (short bursts) stay in the high-priority queues.
- A process that waits too long in a low-priority queue is promoted (a form of aging, which prevents starvation).

**Example (Fig 5.9).** Three queues:
- Q0: round robin, quantum 8 ms.
- Q1: round robin, quantum 16 ms.
- Q2: FCFS.

A new process enters Q0. If it does not finish within 8 ms it moves to the tail of Q1; if it does not finish within a further 16 ms it moves to Q2. A lower queue runs only when all higher queues are empty, and an arrival in a higher queue pre-empts a lower one. So any process with a burst of 8 ms or less gets the CPU quickly.

**An MLFQ scheduler is defined by:** the number of queues; the scheduling algorithm of each queue; the rule to promote a process; the rule to demote a process; and the rule to choose the queue a new process enters.

**Aging.** A technique against starvation (indefinite blocking) in priority scheduling: the priority of a process that waits a long time in the system is gradually increased (§5.3.4). Example from the book: with priorities from 127 (low) to 0 (high), raise a waiting process's priority by 1 every second; a process at 127 reaches 0 in a little over 2 minutes and then runs.

**Draw:** Fig 5.9 (three queues with quantum 8, 16 and FCFS, with demotion arrows). Slides ch6-scheduling p21–22 (MLFQ parameters and example), p14 (priority scheduling).

**Slide images (from the project slides):**

![ch6-scheduling p21](../images/ch6-scheduling_p21.png)

![ch6-scheduling p22](../images/ch6-scheduling_p22.png)

![ch6-scheduling p14](../images/ch6-scheduling_p14.png)

---
### 2019-Q5b  [(4+2) marks]
> **Question (as printed):** "Consider the following system with 4 processes. Find the *turnaround time* of each process using Shortest Job Next strategy. Mention its disadvantages."
>
> | Process | Arrival time | Execution Time |
> |---|---|---|
> | A | 0 | 5 |
> | B | 3 | 5 |
> | C | 5 | 4 |
> | D | 7 | 5 |

**Working (non-pre-emptive SJN).**
- t=0: only A is present; it runs 0–5 to completion.
- t=5: B (arrived 3, burst 5) and C (arrived 5, burst 4) are ready; the shortest is C, runs 5–9.
- t=9: B (5) and D (arrived 7, burst 5) are tied; FCFS tie-break → B 9–14, then D 14–19.

Gantt: `| A 0-5 | C 5-9 | B 9-14 | D 14-19 |`

| Process | Completion | Turnaround = completion − arrival |
|---|---|---|
| A | 5 | 5 − 0 = **5** |
| B | 14 | 14 − 3 = **11** |
| C | 9 | 9 − 5 = **4** |
| D | 19 | 19 − 7 = **12** |

Average TAT = 32/4 = **8.0** (average WT = 3.25).

**Disadvantages of SJN/SJF**
1. **Starvation:** a long job can wait indefinitely while shorter jobs keep arriving.
2. **Burst length is unknown:** it can only be predicted, e.g. by the exponential average τ(n+1) = α·t(n) + (1 − α)·τ(n), so the algorithm cannot be implemented exactly at the short-term level (§5.3.2).
3. **Non-pre-emptive:** a short job arriving just after a long one starts must wait for it, so it is unsuitable for interactive/time-sharing systems.
4. Overhead of estimating and keeping the ready queue ordered by burst length.

**Draw:** Gantt chart. Slides ch6-scheduling p9–12 (SJF, exponential averaging).

**Slide images (from the project slides):**

![ch6-scheduling p9](../images/ch6-scheduling_p09.png)

![ch6-scheduling p10](../images/ch6-scheduling_p10.png)

![ch6-scheduling p11](../images/ch6-scheduling_p11.png)

![ch6-scheduling p12](../images/ch6-scheduling_p12.png)

---
### 2021-Q3b  [(8+4) marks]
> **Question (as printed, part b):** "Consider the following system with 4 processes. Find the waiting time of each process using (i) Shortest Remaining Time Next strategy and (ii) Round Robin with 4 time units as time quantum. Provide a comparative analysis of the above mentioned strategies based on the results. Mention the shortcomings of both strategies."
>
> | Process | Arrival time | Execution Time |
> |---|---|---|
> | A | 0 | 12 |
> | B | 2 | 8 |
> | C | 6 | 18 |
> | D | 10 | 10 |

**(i) SRTN**
- t=2: B arrives (8) < A's remaining 10 → B pre-empts. t=6: C (18) arrives, B continues. t=10: B finishes; A has 10 left and D arrives with 10 → tie → A (earlier arrival), then D, then C.

Gantt: `| A 0-2 | B 2-10 | A 10-20 | D 20-30 | C 30-48 |`

| Process | Finish | TAT | WT |
|---|---|---|---|
| A | 20 | 20 | **8** |
| B | 10 | 8 | **0** |
| C | 48 | 42 | **24** |
| D | 30 | 20 | **10** |

Average WT = 42/4 = **10.5**, average TAT = 22.5.

**(ii) Round robin, q = 4** (ready-queue evolution: [A] → A runs 0–4; B joined at 2, so [B, A] → B 4–8 …)

Gantt: `| A 0-4 | B 4-8 | A 8-12 | C 12-16 | B 16-20 | D 20-24 | A 24-28 | C 28-32 | D 32-36 | C 36-40 | D 40-42 | C 42-48 |`

| Process | Finish | TAT | WT |
|---|---|---|---|
| A | 28 | 28 | 28 − 12 = **16** |
| B | 20 | 18 | 18 − 8 = **10** |
| C | 48 | 42 | 42 − 18 = **24** |
| D | 42 | 32 | 32 − 10 = **22** |

Average WT = 72/4 = **18**, average TAT = 30. (If a pre-empted process is queued before a simultaneous arrival, the figures change to A 4, B 14, C 24, D 22, average 16; state your convention.)

**Comparative analysis**

| Measure | SRTN | RR (q=4) |
|---|---|---|
| Average WT | **10.5** | 18 |
| Average TAT | **22.5** | 30 |
| Response times (A, B, C, D) | 0, 0, 24, 10 | 0, 2, 6, 10 |
| Context switches | 4 | 11 |

SRTN is clearly better on waiting and turnaround time and uses far fewer switches, but its worst response time (C: 24) is poor; RR gives every process the CPU within a bounded wait (no process waits more than (n−1)q, slide p16), so its response is better but its averages are worse and it pays more switch overhead.

**Shortcomings**
- *SRTN:* needs the remaining burst times (must be predicted); starves long processes (C runs last in both cases); pre-emption adds overhead and bookkeeping; poor response for long jobs.
- *RR:* high average WT and TAT; context-switch overhead; performance depends on the quantum (too large → degenerates to FCFS, too small → overhead dominates); treats short and long jobs alike.

**Draw:** both Gantt charts. Slides ch6-scheduling p13 (SRTF), p16–18 (RR and quantum vs context switch). Book Fig 5.5, 5.6.

**Slide images (from the project slides):**

![ch6-scheduling p13](../images/ch6-scheduling_p13.png)

![ch6-scheduling p16](../images/ch6-scheduling_p16.png)

![ch6-scheduling p17](../images/ch6-scheduling_p17.png)

![ch6-scheduling p18](../images/ch6-scheduling_p18.png)

---
### 2021-Q4a  [(4+2+2) marks]
> **Question (as printed, part a):** "Consider the following system with 4 processes. Find the turnaround time of each process using Shortest Job First/Next strategy (SJF/SJN). Show the corresponding Gantt Chart. Mention the disadvantages of SJF/SJN."
>
> | Process | Arrival time | Execution Time |
> |---|---|---|
> | A | 0 | 12 |
> | B | 2 | 8 |
> | C | 6 | 18 |
> | D | 10 | 10 |

**Working (non-pre-emptive).** At t=0 only A has arrived, so A runs 0–12. At t=12 B (8), C (18) and D (10) are ready: B first (12–20), then D (20–30), then C (30–48).

Gantt: `| A 0-12 | B 12-20 | D 20-30 | C 30-48 |`

| Process | Completion | Turnaround | (WT) |
|---|---|---|---|
| A | 12 | 12 − 0 = **12** | 0 |
| B | 20 | 20 − 2 = **18** | 10 |
| C | 48 | 48 − 6 = **42** | 24 |
| D | 30 | 30 − 10 = **20** | 10 |

Average TAT = 92/4 = **23**; average WT = 11.

**Disadvantages**
1. **Starvation of long jobs:** C finished last, and a steady stream of short jobs could postpone it forever.
2. **Next burst is unknown:** it must be estimated (exponential averaging), so the algorithm is only an approximation in a real CPU scheduler.
3. **Non-pre-emptive:** B (8 units) had to wait until the long job A finished although it arrived at t=2; the pre-emptive version (SRTN) would let B run at once.
4. Unsuitable for interactive systems, and the ordered ready queue adds overhead.

**Draw:** Gantt chart. Slides ch6-scheduling p9–10.

**Slide images (from the project slides):**

![ch6-scheduling p9](../images/ch6-scheduling_p09.png)

![ch6-scheduling p10](../images/ch6-scheduling_p10.png)

---
### 2022-Q6  [2 marks, MCQ]
> **Question (as printed):** "Throughput is low when  a) processes are large  b) processes are small  c) processes have short execution times  d) processes have long execution times"

**Answer: (d) processes have long execution times.**
Throughput is the number of processes completed per unit time (§5.2). If processes need long CPU time, few of them finish in a given interval, so throughput is low; short processes complete quickly and give high throughput. "Large" or "small" refers to size, not execution time, so (a) and (b) are not the cause.

---

### 2022-Q7  [2 marks, MCQ]
> **Question (as printed):** "Consider the following set of processes, the length of the CPU burst time is given in milliseconds (ms). Assume that all processes arrive sequentially as shown.
>
> | Process | Burst time | Arrival time |
> |---|---|---|
> | P1 | 6 | 0 |
> | P2 | 8 | 4 |
> | P3 | 7 | 5 |
> | P4 | 3 | 8 |
>
> Assuming the above processes being scheduled with the First Come First Served (FCFS) scheduling algorithm.
> a) The waiting time of process P2 is 2ms and that of P4 is 13ms.
> b) The waiting time of process P2 is 4ms and that of P4 is 21ms.
> c) The waiting time of process P2 is 6ms and that of P4 is 13ms.
> d) None of the above is correct with respect to waiting times of P2 and P4."

**Answer: (a).**
FCFS Gantt: `| P1 0-6 | P2 6-14 | P3 14-21 | P4 21-24 |`
WT = start − arrival: P2 = 6 − 4 = **2**; P4 = 21 − 8 = **13**. (P1 = 0, P3 = 14 − 5 = 9.)

**Slide images (from the project slides):**

![ch6-scheduling p7](../images/ch6-scheduling_p07.png)

---
### 2022-Q8  [2 marks, MCQ]
> **Question (as printed):** "Consider the following set of processes, the length of the CPU burst time is given in milliseconds (ms). Assume that all processes arrive sequentially as shown.
>
> | Process | Burst time | Arrival time |
> |---|---|---|
> | P1 | 6 | 0 |
> | P2 | 8 | 4 |
> | P3 | 7 | 5 |
> | P4 | 3 | 8 |
>
> Assuming the above processes being scheduled with the First Come First Served (FCFS) scheduling algorithm.
> a) The waiting time of process P3 is 9ms and that of P4 is 13ms.
> b) The waiting time of process P3 is 7ms and that of P4 is 21ms.
> c) The waiting time of process P3 is 5ms and that of P4 is 13ms.
> d) None of the above is correct with respect to waiting times of P3 and P4."

**Answer: (a).**
FCFS Gantt: `| P1 0-6 | P2 6-14 | P3 14-21 | P4 21-24 |`
P3 starts at 14 and arrived at 5 → WT = **9**; P4 starts at 21 and arrived at 8 → WT = **13**.

**Slide images (from the project slides):**

![ch6-scheduling p7](../images/ch6-scheduling_p07.png)

---
### 2022-Q9  [2 marks, MCQ]
> **Question (as printed):** "Consider the following set of processes, the length of the CPU burst time is given in milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time quantum: 4ms
>
> | Process | Burst time | Arrival time |
> |---|---|---|
> | P1 | 6 | 0 |
> | P2 | 8 | 4 |
> | P3 | 7 | 5 |
> | P4 | 3 | 8 |
>
> Assuming the above processes being scheduled with Round Robin (RR) scheduling algorithm.
> a) Process P4 has the highest waiting time.
> b) Process P3 has the highest waiting time.
> c) Process P2 has the highest waiting time.
> d) None of the above is correct with respect to waiting times of processes."

**Answer: (b) P3 has the highest waiting time.**
RR (q=4) Gantt: `| P1 0-4 | P2 4-8 | P1 8-10 | P3 10-14 | P4 14-17 | P2 17-21 | P3 21-24 |`
(At t=4 P2 arrives and joins before the pre-empted P1; at t=8 P4 arrives and joins before the pre-empted P2.)
Finish times: P1 10, P2 21, P3 24, P4 17. WT = TAT − burst: P1 = 10 − 6 = 4; P2 = 17 − 8 = 9; **P3 = 19 − 7 = 12**; P4 = 9 − 3 = 6. The highest is P3 (12).

**Slide images (from the project slides):**

![ch6-scheduling p17](../images/ch6-scheduling_p17.png)

---
### 2022-Q10  [2 marks, MCQ]
> **Question (as printed):** "Consider the following set of processes, the length of the CPU burst time given in milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time quantum: 4ms
>
> | Process | Burst time | Arrival time |
> |---|---|---|
> | P1 | 6 | 0 |
> | P2 | 8 | 4 |
> | P3 | 7 | 5 |
> | P4 | 3 | 8 |
>
> Assuming the above process being scheduled with the Round Robin (RR) scheduling algorithm.
> a) Process P3 has the least waiting time.
> b) Process P2 has the least waiting time.
> c) Process P1 has the least waiting time.
> d) None of the above is correct with respect to waiting times of processes."

**Answer: (c) P1 has the least waiting time.**
RR (q=4) Gantt: `| P1 0-4 | P2 4-8 | P1 8-10 | P3 10-14 | P4 14-17 | P2 17-21 | P3 21-24 |`
WTs: P1 = **4**, P2 = 9, P3 = 12, P4 = 6. The smallest is P1 (4), because it started first and only 2 ms of it remained after the first quantum.

**Slide images (from the project slides):**

![ch6-scheduling p17](../images/ch6-scheduling_p17.png)

---
### 2022-Q11  [2 marks, MCQ]
> **Question (as printed):** "Consider the following set of processes, the length of the CPU burst time is given in milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time quantum: 4ms
>
> | Process | Burst time | Arrival time |
> |---|---|---|
> | P1 | 6 | 0 |
> | P2 | 8 | 4 |
> | P3 | 7 | 5 |
> | P4 | 3 | 8 |
>
> Assuming the above processes being scheduled with Round Robin (RR) scheduling algorithm.
> a) The waiting time of process P3 is 10ms and that of P4 is 4ms.
> b) The waiting time of process P3 is 9ms and that of P4 is 9ms.
> c) The waiting time of process P3 is 5ms and that of P4 is 13ms.
> d) None of the above is correct with respect to waiting times of P3 and P4."

**Answer: (d) None of the above.**
RR Gantt: `| P1 0-4 | P2 4-8 | P1 8-10 | P3 10-14 | P4 14-17 | P2 17-21 | P3 21-24 |`
P3: completes at 24, TAT = 19, WT = 19 − 7 = **12**. P4: completes at 17, TAT = 9, WT = 9 − 3 = **6**. The pair (12, 6) matches none of (10, 4), (9, 9), (5, 13).
(The other queue convention gives P3 = 12, P4 = 10, which still matches none of the options.)

**Slide images (from the project slides):**

![ch6-scheduling p17](../images/ch6-scheduling_p17.png)

---
### 2022-Q12  [2 marks, MCQ]
> **Question (as printed):** "Consider the following set of processes, the length of the CPU burst time is given in milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time quantum: 4ms
>
> | Process | Burst time | Arrival time |
> |---|---|---|
> | P1 | 6 | 0 |
> | P2 | 8 | 4 |
> | P3 | 7 | 5 |
> | P4 | 3 | 8 |
>
> Assuming the above processes being scheduled with Round Robin (RR) scheduling algorithm.
> a) The waiting time of process P1 is 0ms and that of P4 is 4ms.
> b) The waiting time of process P1 is 8ms and that of P4 is 9ms.
> c) The waiting time of process P1 is 5ms and that of P4 is 0ms.
> d) None of the above is correct with respect to waiting times of P1 and P4."

**Answer: (d) None of the above.**
RR Gantt: `| P1 0-4 | P2 4-8 | P1 8-10 | P3 10-14 | P4 14-17 | P2 17-21 | P3 21-24 |`
P1: finishes at 10, WT = 10 − 6 = **4** (it waited 4–8). P4: arrives 8, finishes 17, WT = 9 − 3 = **6** (it waited 8–14). The pair (4, 6) is not among the options.
(With the other queue convention P1 = 0 and P4 = 10, which also matches none.)

*Check on Q9–Q12.* Both tie conventions give the same option letters: Q9 (b), Q10 (c), Q11 (d), Q12 (d).

**Slide images (from the project slides):**

![ch6-scheduling p17](../images/ch6-scheduling_p17.png)

---
### 2023-Q2A-i  [part of (6+2) marks]
> **Question (as printed):** "(i) Consider a system with five processes as shown below with corresponding arrival time and execution time:
>
> | Process | Arrival time | Execution time |
> |---|---|---|
> | P0 | 0 | 7 |
> | P1 | 2 | 4 |
> | P2 | 5 | 5 |
> | P3 | 8 | 6 |
> | P4 | 10 | 3 |
>
> Calculate waiting time and turnaround time of each process using Shortest Remaining Time Next (SRTN) scheduling policy. Show the scheduling decisions using Gantt chart. Mention any assumption/s that you take."

**Assumptions:** context-switch time 0; ties by earlier arrival; remaining time compared at every arrival.

**Decisions**
- t=0–2: P0 runs (remaining 5 at t=2).
- t=2: P1 (4) arrives, 4 < 5 → pre-empts P0. P1 runs 2–6 (at t=5, P2 (5) arrives but P1 has 1 left).
- t=6: P0 has 5 left and P2 has 5: tie → P0 (earlier arrival). At t=8, P3 (6) arrives (P0 has 3 left); at t=10, P4 (3) arrives (P0 has 1 left); neither pre-empts. P0 finishes at 11.
- t=11: P4 (3) < P2 (5) < P3 (6).

Gantt: `| P0 0-2 | P1 2-6 | P0 6-11 | P4 11-14 | P2 14-19 | P3 19-25 |`

| Process | Finish | TAT = finish − arrival | WT = TAT − burst |
|---|---|---|---|
| P0 | 11 | 11 | 11 − 7 = **4** |
| P1 | 6 | 4 | 4 − 4 = **0** |
| P2 | 19 | 14 | 14 − 5 = **9** |
| P3 | 25 | 17 | 17 − 6 = **11** |
| P4 | 14 | 4 | 4 − 3 = **1** |

Average WT = 25/5 = **5.0**; average TAT = 50/5 = **10.0**.

**Draw:** the Gantt chart. Slide ch6-scheduling p13 (SRTF example).

**Slide images (from the project slides):**

![ch6-scheduling p13](../images/ch6-scheduling_p13.png)

---
### 2023-Q2A-ii  [part of (6+2) marks]
> **Question (as printed):** "(ii) What are the implementation difficulties of SRTN policy?"

**Answer.**
1. **Next CPU-burst length is unknown.** SRTN needs the remaining time of every ready process, but the length of the next burst cannot be known; it has to be predicted, for example by the exponential average τ(n+1) = α·t(n) + (1 − α)·τ(n), and wrong predictions give wrong decisions (§5.3.2).
2. **Bookkeeping at every arrival.** The scheduler must track each process's remaining time and compare the new arrival's burst with the running process's remaining time, so the ready queue must be kept ordered (priority queue).
3. **Frequent pre-emption** leads to many context switches, which are pure overhead (§3.2.3), and a timer or arrival interrupt is needed for the check.
4. **Starvation** of long processes while shorter ones keep arriving.
5. **Possible abuse:** in batch systems users may understate burst times.
6. Because of these, SRTN cannot be implemented exactly at the CPU-scheduling level; it is mainly used as a benchmark or approximated.

**Slide images (from the project slides):**

![ch6-scheduling p11](../images/ch6-scheduling_p11.png)

![ch6-scheduling p12](../images/ch6-scheduling_p12.png)

---
### 2024-Q3A-i  [4 marks]
> **Question (as printed):** "(i) Consider a system with four processes as shown below with corresponding arrival time and execution time:
>
> | Process | Arrival time | Execution time |
> |---|---|---|
> | P0 | 0 | 6 |
> | P1 | 2 | 4 |
> | P2 | 5 | 7 |
> | P3 | 8 | 4 |
>
> Calculate waiting time and turnaround time of each process using Shortest Job First (SJF) scheduling policy. Show the scheduling decisions using Gantt chart. Mention any assumption/s that you take."

**Assumptions:** non-pre-emptive SJF; context-switch time 0; ties by arrival.

**Decisions.** t=0: only P0 → runs 0–6. t=6: P1 (4) and P2 (7) are ready (P3 arrives at 8) → P1 6–10. t=10: P2 (7, arrived 5) and P3 (4, arrived 8) are both ready; P3 is shorter, so P3 runs 10–14 and then P2 runs 14–21.

Gantt: `| P0 0-6 | P1 6-10 | P3 10-14 | P2 14-21 |`

| Process | Completion | TAT | WT |
|---|---|---|---|
| P0 | 6 | 6 | **0** |
| P1 | 10 | 8 | **4** |
| P2 | 21 | 16 | **9** |
| P3 | 14 | 6 | **2** |

Average WT = 15/4 = **3.75**; average TAT = 36/4 = **9.0**.

**Draw:** Gantt chart. Slides ch6-scheduling p9–10.

**Slide images (from the project slides):**

![ch6-scheduling p9](../images/ch6-scheduling_p09.png)

![ch6-scheduling p10](../images/ch6-scheduling_p10.png)

---
### 2024-Q3A-ii  [2 marks]
> **Question (as printed):** "(ii) What are the implementation difficulties with SJF scheduling?"

**Answer.**
1. **Length of the next CPU burst cannot be known.** SJF is provably optimal for average waiting time, but real schedulers can only predict the next burst, typically with the exponential average τ(n+1) = α·t(n) + (1 − α)·τ(n) (§5.3.2). So it cannot be implemented exactly at the short-term CPU-scheduling level.
2. **Starvation:** long processes may wait indefinitely if short ones keep arriving.
3. **Non-pre-emptive:** a short job arriving behind a running long job must wait, so it is poor for interactive systems.
4. **Overhead** of recording burst history and keeping the ready queue sorted by predicted burst.
5. Users may cheat by declaring short burst lengths in batch systems.

**Slide images (from the project slides):**

![ch6-scheduling p11](../images/ch6-scheduling_p11.png)

---
### 2024-Q4A-i  [4 marks]
> **Question (as printed):** "(i) Consider a system with four processes as shown below with corresponding arrival time and execution time:
>
> | Process | Arrival time | Execution time |
> |---|---|---|
> | P0 | 0 | 6 |
> | P1 | 2 | 4 |
> | P2 | 5 | 7 |
> | P3 | 8 | 4 |
>
> Calculate waiting time and turnaround time of each process using First Come First Served (FCFS) scheduling policy. Show the scheduling decisions using Gantt chart. Mention any assumption/s that you take."

**Assumptions:** context-switch time 0; processes served strictly in arrival order, non-pre-emptive.

Gantt: `| P0 0-6 | P1 6-10 | P2 10-17 | P3 17-21 |`

| Process | Completion | TAT | WT |
|---|---|---|---|
| P0 | 6 | 6 | **0** |
| P1 | 10 | 8 | **4** |
| P2 | 17 | 12 | **5** |
| P3 | 21 | 13 | **9** |

Average WT = 18/4 = **4.5**; average TAT = 39/4 = **9.75**.

**Draw:** Gantt chart. Slides ch6-scheduling p7.

**Slide images (from the project slides):**

![ch6-scheduling p7](../images/ch6-scheduling_p07.png)

---
### 2024-Q4A-ii  [2 marks]
> **Question (as printed):** "(ii) What are the problems with FCFS scheduling?"

**Answer.**
1. **Convoy effect:** all short processes wait behind one long CPU-bound process, giving low CPU and device utilisation (§5.3.1).
2. **Average waiting time is long and depends on arrival order.** Book example: bursts 24, 3, 3 in that order give an average WT of 17 ms; in the order 3, 3, 24 the average falls to 3 ms.
3. **Non-pre-emptive:** a process keeps the CPU until it terminates or does I/O, so it is troublesome for interactive/time-sharing systems.
4. **Poor response time** and no priority for urgent or short jobs.
(Benefits: simple to implement; no starvation.)

**Draw:** Gantt chart of the 24/3/3 example. Slides ch6-scheduling p7–8.

**Slide images (from the project slides):**

![ch6-scheduling p7](../images/ch6-scheduling_p07.png)

![ch6-scheduling p8](../images/ch6-scheduling_p08.png)

---
### 2025-Q1c  [3 marks]
> **Question (as printed, part c):** "What will be the advantage/s and disadvantage/s if the CPU time slice is very small in Round Robin process scheduling technique?"

**Answer.**
**Advantages of a very small quantum**
1. **Very good response time:** every process gets the CPU quickly. With n ready processes and quantum q, no process waits more than (n − 1)q (slide p16).
2. **Fairness:** in theory, as q → 0, round robin approaches processor sharing, where each of n processes appears to run on its own processor at 1/n speed (general OS knowledge; the book only notes that each process gets 1/n of the CPU in chunks of at most q).
3. Short interactive jobs complete without waiting behind long ones.

**Disadvantages**
1. **Excessive context-switch overhead:** each switch is pure overhead (§3.2.3). If q is comparable to the switch time, a large fraction of CPU time is wasted switching, so throughput and CPU utilisation fall (Fig 5.5).
2. **Higher average turnaround time:** a process is cut into many slices, so it finishes later. Book example: three processes of 10 units each give an average turnaround of 29 with q = 1 but 20 with q = 10 (Fig 5.6, before even adding switch time). Turnaround improves when most processes finish within one quantum; rule of thumb: about 80% of CPU bursts should be shorter than q.
3. Cache and TLB contents are disturbed more often.
4. Conversely, a very large q makes RR behave like FCFS.

**Draw:** Fig 5.5 (a smaller quantum increases context switches: a 10-unit process with q = 12 has 0 switches, q = 6 has 1, q = 1 has 9). Slide ch6-scheduling p18 (time quantum and context-switch time).

**Slide images (from the project slides):**

![ch6-scheduling p18](../images/ch6-scheduling_p18.png)

![ch6-scheduling p16](../images/ch6-scheduling_p16.png)

---
### 2025-Q2a  [(3×2) marks]
> **Question (as printed):** "What are the challenges and/or disadvantages of implementing (i) *Shortest Job First (SJF)* scheduling policy, and (ii) *Shortest Remaining time Next (SRTN)* scheduling policy?"

**(i) SJF (non-pre-emptive)**
1. The length of the next CPU burst is unknown and must be predicted (exponential averaging, §5.3.2), so exact SJF is not implementable at the CPU-scheduling level.
2. Starvation of long processes.
3. Not suited to interactive systems: a short job that arrives behind a running long job must wait for it.
4. Overhead of keeping the ready queue ordered by predicted burst; users may understate burst times.

**(ii) SRTN (pre-emptive SJF)**
1. All the difficulties above (burst prediction, starvation, possible cheating).
2. Must keep track of the *remaining* time of the running and every ready process and compare it at each arrival.
3. **Pre-emption overhead:** many context switches and timer/arrival interrupts.
4. Starvation is worse than in SJF because a running long job can be pre-empted by every shorter arrival.
5. Poor response time for long processes.

**Slide images (from the project slides):**

![ch6-scheduling p11](../images/ch6-scheduling_p11.png)

![ch6-scheduling p13](../images/ch6-scheduling_p13.png)

---
### 2025-Q3a  [(3×2) marks]
> **Question (as printed, part a):** "What are the advantages and disadvantages of implementing (i) *First Come First Served (FCFS)* scheduling policy, and (ii) *Shortest Remaining time Next (SRTN)* scheduling policy?"

| | FCFS | SRTN |
|---|---|---|
| **Advantages** | Simple to understand and implement (a FIFO queue); no starvation, as every process eventually runs in arrival order; no pre-emption, so minimum switching overhead | Gives the minimum average waiting and turnaround time (SJF-type policies are optimal, §5.3.2); short processes are served quickly even when they arrive during a long run; high throughput |
| **Disadvantages** | Convoy effect (short jobs wait behind a long one); average WT can be long and depends on arrival order; non-pre-emptive, so poor for interactive systems; poor response time | Needs the next burst length (must be predicted); starvation of long processes; pre-emption means frequent context switches and bookkeeping of remaining time; poor response for long jobs |

Add one line of evidence if time permits: for 2019-Q4b data, FCFS average WT is 4.00 and SRTN 3.75.

---

### 2025-Q4a  [(3×2) marks]
> **Question (as printed, part a):** "Consider a system with four processes as shown below with corresponding arrival time and execution time:
>
> | Process | Arrival time | Execution time |
> |---|---|---|
> | P0 | 0 | 5 |
> | P1 | 2 | 4 |
> | P2 | 4 | 6 |
> | P3 | 7 | 3 |
> | P4 | 8 | 4 |
>
> Calculate waiting time and turnaround time of each process using (i) First Come First Served (FCFS) scheduling policy, and (ii) Shortest Remaining time Next (SRTN) scheduling policy. Show the scheduling decisions using Gantt chart for both cases. Mention any assumption/s that you take."

*Note:* the paper says "four processes" but the table lists five (P0–P4); solve with all five and state this in the answer.

**(i) FCFS** Gantt: `| P0 0-5 | P1 5-9 | P2 9-15 | P3 15-18 | P4 18-22 |`

| Process | Completion | TAT | WT |
|---|---|---|---|
| P0 | 5 | 5 | **0** |
| P1 | 9 | 7 | **3** |
| P2 | 15 | 11 | **5** |
| P3 | 18 | 11 | **8** |
| P4 | 22 | 14 | **10** |

Average WT = 26/5 = **5.2**; average TAT = 48/5 = **9.6**.

**(ii) SRTN**
- t=2: P1 (4) arrives, P0 has 3 left → P0 continues. t=4: P2 (6) arrives → no change. P0 ends at 5.
- t=5: P1 (4) < P2 (6) → P1 runs. t=7: P3 (3) arrives but P1 has 2 left; t=8: P4 (4) arrives, P1 has 1 left → no pre-emption. P1 ends at 9.
- t=9: P3 (3) < P4 (4) < P2 (6).

Gantt: `| P0 0-5 | P1 5-9 | P3 9-12 | P4 12-16 | P2 16-22 |`

| Process | Completion | TAT | WT |
|---|---|---|---|
| P0 | 5 | 5 | **0** |
| P1 | 9 | 7 | **3** |
| P2 | 22 | 18 | **12** |
| P3 | 12 | 5 | **2** |
| P4 | 16 | 8 | **4** |

Average WT = 21/5 = **4.2**; average TAT = 43/5 = **8.6**.

**Observation.** SRTN improves average WT (5.2 → 4.2) but P2, the longest, waits 12 instead of 5, showing starvation tendency. No pre-emption happened for this data, so SRTN coincides with non-pre-emptive SJF here.

**Draw:** the two Gantt charts. Slides ch6-scheduling p7 (FCFS), p13 (SRTF).

**Slide images (from the project slides):**

![ch6-scheduling p7](../images/ch6-scheduling_p07.png)

![ch6-scheduling p13](../images/ch6-scheduling_p13.png)

