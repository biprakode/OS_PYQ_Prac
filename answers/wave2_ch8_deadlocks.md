# Wave 2 – Chapter 8: Deadlocks (14 questions, newest paper first)

Reference: Silberschatz 10th ed. §8.3 Deadlock characterization (necessary conditions, resource-allocation graph), §8.5 Prevention, §8.6 Avoidance (safe state, Banker's algorithm: safety and resource-request algorithms), §8.8 Recovery. Slide deck: ch7-deadlocks (9th-ed numbering). Every Banker's computation below was run in code (`scripts/wave2_verify.py`, output in `wave2_verify_output.txt`).

**Banker's algorithm toolkit used in all numericals (§8.6.3).**
- Need = Max − Allocation.
- *Safety algorithm:* Work = Available, Finish[i] = false. Find i with Finish[i] = false and Need_i ≤ Work; then Work = Work + Allocation_i, Finish[i] = true; repeat. If all Finish[i] = true, the state is safe and the order of selection is a safe sequence.
- *Resource-request algorithm* for Request_i: (1) if Request_i ≤ Need_i go on, else error (claim exceeded); (2) if Request_i ≤ Available go on, else Pi must wait; (3) pretend to allocate (Available −= Request_i, Allocation_i += Request_i, Need_i −= Request_i) and run the safety algorithm; if safe the request is granted, otherwise Pi waits and the old state is restored.

Order: 2025 → 2024 → 2023 → 2021 → 2019.

---

## 2025

### 2025-Q1a  [(4+4) marks; Q1 compulsory]
> **Question (as printed):** "What are the necessary conditions for deadlock to occur? Explain any one deadlock prevention technique and its disadvantages."

**Necessary conditions (§8.3.1).** A deadlock can arise only if all four hold simultaneously:
1. **Mutual exclusion** – at least one resource is held in a nonsharable mode; a requester must wait for release.
2. **Hold and wait** – a process holds at least one resource and waits to acquire additional resources held by others.
3. **No preemption** – a resource can be released only voluntarily by its holder after it has finished its task.
4. **Circular wait** – a set {P0, …, Pn} exists with P0 waiting for a resource held by P1, …, Pn waiting for one held by P0.
(Circular wait implies hold-and-wait, so the conditions are not completely independent.)

**Deadlock prevention (§8.5).** Prevention ensures that **at least one** of the four necessary conditions can never hold, so deadlock cannot occur. The book gives one technique per condition. *(The question asks for any one; all four are written out so you can pick whichever you recall best, and the summary table at the end is the quick revision version.)* The general side effects of prevention are **low device utilisation and reduced system throughput** (§8.6), because requests are restricted.

**1. Deny mutual exclusion (§8.5.1).**
- *How it works:* sharable resources need no exclusive access, so a thread never waits for them and they cannot be involved in a deadlock. Example: a **read-only file** can be opened by several threads at the same time.
- *Disadvantages:* it cannot be applied in general, because **some resources are intrinsically nonsharable**. A **mutex lock** cannot be shared by several threads, so deadlocks cannot in general be prevented by denying this condition.

**2. Deny hold and wait (§8.5.2).**
- *How it works:* guarantee that whenever a thread requests a resource it **holds no other resources**. Two protocols:
  - (a) Each thread requests and is allocated **all its resources before it begins execution**.
  - (b) A thread may request resources **only when it has none**; to request more it must first release everything it currently holds.
- *Disadvantages (both protocols):*
  - **Low resource utilisation**: resources may be allocated but unused for a long period (a thread may hold a mutex for its whole execution but need it only briefly).
  - **Starvation**: a thread needing several popular resources may wait indefinitely because at least one of them is always allocated to another thread.
  - Protocol (a) is also **impractical for most applications** because resource requests are dynamic (future needs are not known in advance).

**3. Deny no-preemption, i.e. allow preemption (§8.5.3).**
- *How it works:* two protocols:
  - (a) If a thread holds some resources and requests another that cannot be allocated immediately (it must wait), **all resources it currently holds are preempted** (implicitly released) and added to the list of resources it is waiting for. The thread restarts only when it can regain its old resources and the new ones.
  - (b) If the requested resources are not available, check whether they are held by another thread that is itself **waiting**; if so, **preempt them from the waiting thread** and give them to the requester. Otherwise the requester waits (while waiting, some of its resources may be preempted, but only if another thread requests them). It restarts when it gets its new resources and recovers those preempted meanwhile.
- *Disadvantages:* it works only for resources whose **state can easily be saved and restored later**, such as **CPU registers and database transactions**. It **cannot generally be applied to mutex locks and semaphores**, precisely the resources on which deadlock occurs most commonly. (Preempted threads also lose work and may be preempted repeatedly.)

**4. Deny circular wait by resource ordering (§8.5.4).**
- *How it works:* impose a **total ordering** on all resource types by a one-to-one function F: R → N (e.g. F(first_mutex) = 1, F(second_mutex) = 5). Each thread may request resources only in **increasing order** of F: after holding Ri it may request Rj only if F(Rj) > F(Ri). (Alternatively, a thread requesting Rj must first release every Ri with F(Ri) ≥ F(Rj).) If several instances of one type are needed, they are requested in a **single request**.
- *Why it works (proof by contradiction):* a circular wait T0 → T1 → … → Tn → T0 would need F(R0) < F(R1) < … < F(Rn) < F(R0), i.e. F(R0) < F(R0), which is impossible.
- *Disadvantages:*
  - The ordering **does not itself prevent deadlock**; it is up to application developers to follow it.
  - Establishing an ordering is **difficult with hundreds or thousands of locks**.
  - It **does not guarantee prevention if locks are acquired dynamically**. Example (Fig 8.7): `transaction(from, to, amount)` locks `from` then `to`; one thread calls `transaction(checking, savings, 25.0)` while another calls `transaction(savings, checking, 50.0)`; the lock order is reversed and they can deadlock.
- *Note:* the book calls the first three options "generally impractical"; circular-wait ordering is the **practical** one, which is why real systems use lock ordering.

**Summary table.**

| Condition denied | Technique | Main disadvantage |
|---|---|---|
| Mutual exclusion | Make resources sharable (read-only files) | Impossible for intrinsically nonsharable resources (mutex) |
| Hold and wait | Request all resources first, or request only when holding none | Low utilisation, starvation |
| No preemption | Preempt a waiting thread's resources | Only for save/restore-able resources; not mutexes/semaphores |
| Circular wait | Total ordering, request in increasing order | Developer discipline; hard with many locks; dynamic lock acquisition |

**Draw/refer:** no diagram needed (the summary table is enough); a resource-allocation graph showing the circular wait is under 2019-Q6c.

---

### 2025-Q4b  [2+1+1+5 marks; part of Q4]
> **Question (as printed):** "Consider the following system state with 3 instances each of R1, R2 and R3 are available at present. What are the total instances of each of R1, R2 and R3? What are the further requirements of each of the processes? Is the following system deadlocked? Find a safe sequence, if any, using Banker's Algorithm.
> Allocation matrix: P0 (1,0,1), P1 (1,1,2), P2 (1,0,3), P3 (2,0,0).
> Max: P0 (4,3,1), P1 (2,1,4), P2 (1,3,3), P3 (5,4,1)."

**1. Total instances** = column sums of Allocation + Available:
R1: 1+1+1+2 + 3 = 8; R2: 0+1+0+0 + 3 = 4; R3: 1+2+3+0 + 3 = 9.
**Total = (8, 4, 9).**

**2. Further requirement (Need = Max − Allocation):**

| | R1 | R2 | R3 |
|---|---|---|---|
| P0 | 3 | 3 | 0 |
| P1 | 1 | 0 | 2 |
| P2 | 0 | 3 | 0 |
| P3 | 3 | 4 | 1 |

**3. Is the system deadlocked? No.** A safe sequence exists (below), so every process can obtain its remaining needs and finish.

**4. Safety algorithm.** Work = Available = (3,3,3); Finish = [F,F,F,F].

| Step | Pick | Need ≤ Work? | Work after (Work + Allocation) |
|---|---|---|---|
| 1 | P0 | (3,3,0) ≤ (3,3,3) ✓ | (3,3,3)+(1,0,1) = (4,3,4) |
| 2 | P1 | (1,0,2) ≤ (4,3,4) ✓ | (4,3,4)+(1,1,2) = (5,4,6) |
| 3 | P2 | (0,3,0) ≤ (5,4,6) ✓ | (5,4,6)+(1,0,3) = (6,4,9) |
| 4 | P3 | (3,4,1) ≤ (6,4,9) ✓ | (6,4,9)+(2,0,0) = (8,4,9) |

All Finish = true, and the final Work (8,4,9) equals the total instances (a sanity check). **Safe sequence: ⟨P0, P1, P2, P3⟩.**
(A program enumerating all orders found 12 safe sequences, e.g. ⟨P1, P0, P2, P3⟩ also works. Any one is accepted.)

---

## 2024

### 2024-Q4B  [3 marks]
> **Question (as printed):** "How can *deadlock* be prevented by not allowing the *Hold and Wait* condition? What are the problems with that situation?"

**Idea (§8.5.2).** Make sure that whenever a process requests a resource it holds no other resource. Two protocols:
1. **Request everything up front.** Each process requests and is allocated all the resources it will need *before it begins execution*. It never waits while holding something.
2. **Request only when holding nothing.** A process may request resources only when it has none. To get more, it must first release all it currently holds, and then request the whole set again.

**Problems (both protocols).**
- **Low resource utilisation.** Resources may be allocated but unused for a long time. A thread may hold a mutex lock for its whole execution though it needs it only briefly.
- **Starvation.** A process needing several popular resources may wait indefinitely because at least one of them is always allocated to another process.
- Protocol 1 is also impractical for most applications because of the dynamic nature of resource requests (the future needs are not known in advance).

---

### 2024-Q5D  [8 marks; Q5 or Q6]
> **Question (as printed):** "Consider the current *Allocation matrix* for 4 processes with 2 types of resources: P1: (1, 3); P2: (4, 1); P3: (1, 2) and P4: (2, 0) and the pending *Request matrix*: P1: (1, 2); P2: (3, 3); P3: (1, 7) and P4: (5, 1) with *Availability Vector* as: R1(1), R2(4). Find out whether the request of P2 can be granted and show the steps of the Banker's and other resource allocation algorithms that you use to arrive at your answer."

**Interpretation.** The pending Request matrix is each process's outstanding demand, so Need = Request and Max = Allocation + Request: P1 (2,5), P2 (7,4), P3 (2,9), P4 (7,1).

**Resource-request algorithm for P2, Request₂ = (3,3):**
1. Request₂ ≤ Need₂? (3,3) ≤ (3,3) ✓ (not beyond its claim).
2. Request₂ ≤ Available? (3,3) ≤ (1,4)? R1: 3 > 1 ✗. **The resources are not available, so P2 must wait. The request cannot be granted now.**

**Can it be granted later? Is there a deadlock?** Run the safety/detection algorithm with Work = (1,4), treating Request as each process's outstanding need:

| Step | Pick | Request ≤ Work? | Work after |
|---|---|---|---|
| 1 | P1 | (1,2) ≤ (1,4) ✓ | (1,4)+(1,3) = (2,7) |
| 2 | P3 | (1,7) ≤ (2,7) ✓ | (2,7)+(1,2) = (3,9) |
| 3 | P2 | (3,3) ≤ (3,9) ✓ | (3,9)+(4,1) = (7,10) |
| 4 | P4 | (5,1) ≤ (7,10) ✓ | (7,10)+(2,0) = (9,10) |

Safe order ⟨P1, P3, P2, P4⟩ exists, so the system is **not deadlocked**.

**Conclusion.** P2's request (3,3) **cannot be granted at present** (R1 availability 1 < 3), but P2 only has to wait: once P1 and P3 have finished and released their resources, Available = (3,9) and the request can be granted safely. After granting, Available = (0,6), P2's need is 0, so P2 completes and the state is safe.

---

### 2024-Q6E  [8 marks; Q5 or Q6]
> **Question (as printed):** "Consider the current *Allocation matrix* for 4 processes with 2 types of resources: P1: (1, 3); P2: (4, 1); P3: (1, 2) and P4: (2, 0) and the pending *Request matrix*: P1: (1, 2); P2: (3, 3); P3: (1, 7) and P4: (5, 1) with *Availability Vector* as: R1(1), R2(4). Find out whether the request of P3 can be granted and show the steps of the Banker's and other resource allocation algorithms that you use to arrive at your answer."

**Interpretation.** Need = pending Request, Max = Allocation + Request (as in 2024-Q5D).

**Resource-request algorithm for P3, Request₃ = (1,7):**
1. Request₃ ≤ Need₃? (1,7) ≤ (1,7) ✓.
2. Request₃ ≤ Available? (1,7) ≤ (1,4)? R2: 7 > 4 ✗. **P3 must wait; the request cannot be granted now.**

**When can it be granted?** Run the safety algorithm from Work = (1,4): P1 (1,2) ≤ (1,4) finishes → Work = (2,7). Now Request₃ = (1,7) ≤ (2,7) ✓. Pretend to allocate: Available = (2,7) − (1,7) = (1,0); Allocation₃ = (1,2)+(1,7) = (2,9); Need₃ = (0,0). Safety check on this new state:
- P3: Need (0,0) ≤ (1,0) ✓ → Work = (1,0)+(2,9) = (3,9)
- P2: (3,3) ≤ (3,9) ✓ → Work = (7,10)
- P4: (5,1) ≤ (7,10) ✓ → Work = (9,10)
Safe order ⟨P3, P2, P4⟩ (after P1) → **safe**.

**Conclusion.** P3's request (1,7) cannot be granted immediately (only 4 units of R2 are available against 7 requested), but after P1 completes and releases (1,3) the request can be granted and the state remains safe. The system as a whole is not deadlocked (safe order ⟨P1, P3, P2, P4⟩).

---

## 2023

### 2023-Q2B  [5 marks; part of Q2]
> **Question (as printed):** "Consider the following system state with 3 instances of R1 and 3 instances of R2 available at present. Is the following system deadlocked? Find a safe sequence.
> Allocation matrix: P0 (1,0,1), P1 (1,1,2), P2 (1,0,3), P3 (2,0,0).
> Max (Maximum need): P0 (4,3,1), P1 (2,1,4), P2 (1,3,3), P3 (5,4,1)."
> *(The printed text mentions only R1 and R2, but the matrices have three columns. This is the same system as 2025-Q4b, where 3 instances of each of R1, R2, R3 are available, so Available = (3,3,3) is assumed.)*

**Need = Max − Allocation:** P0 (3,3,0), P1 (1,0,2), P2 (0,3,0), P3 (3,4,1).

**Safety algorithm**, Work = (3,3,3):
- P0: (3,3,0) ≤ (3,3,3) ✓ → Work = (4,3,4)
- P1: (1,0,2) ≤ (4,3,4) ✓ → Work = (5,4,6)
- P2: (0,3,0) ≤ (5,4,6) ✓ → Work = (6,4,9)
- P3: (3,4,1) ≤ (6,4,9) ✓ → Work = (8,4,9)

**Result: the system is not deadlocked** (it is in a safe state). **Safe sequence: ⟨P0, P1, P2, P3⟩.**
Why not deadlocked: a deadlock would need a set of processes, none of whose needs can be met even after the others finish; here P0 can run at once and the resources it returns let the rest finish.

---

### 2023-Q3d  [3 marks]
> **Question (as printed):** "How can you avoid deadlock by not allowing 'No pre-emption'?"

**Idea (§8.5.3).** Deadlock needs resources that cannot be taken away. If resources *can* be preempted, the no-preemption condition fails and deadlock cannot occur. Two protocols:
1. **Preempt the holder when the requester must wait.** If a process holds some resources and requests another that cannot be allocated immediately (it must wait), then **all resources it currently holds are preempted** (implicitly released). They are added to the list of resources the process is waiting for. The process restarts only when it can regain its old resources and the new ones.
2. **Take from a waiting process.** If a process requests resources: if available, allocate. If not, check whether they are held by another process that is itself waiting for more resources; if so, preempt them from the waiting process and give them to the requester. Otherwise the requester waits (during which some of its resources may be preempted, but only if another process asks for them). It restarts when it gets its new resources and recovers those preempted while it waited.

**Limitations.** The protocol works for resources whose state can be easily saved and restored, such as **CPU registers and database transactions**. It cannot generally be applied to **mutex locks and semaphores**, which are precisely the resources where deadlock occurs most commonly. Preempted processes also lose work and may starve.

---

## 2021

### 2021-Q3a  [(6+4+3) marks]
> **Question (as printed):** "Explain the necessary and sufficient conditions for deadlock. How can deadlock be prevented by not allowing the 'hold and wait' condition? What are the associated problems?"

**1. Necessary and sufficient conditions (6 marks).**

*Necessary conditions (all four must hold simultaneously, §8.3.1):* mutual exclusion, hold and wait, no preemption, circular wait (definitions as in 2025-Q1a). If any one is absent, no deadlock can occur.

*Sufficiency via the resource-allocation graph (§8.3.2).* Vertices are processes (circles) and resource types (rectangles with a dot per instance). A **request edge** Pi → Rj means Pi waits for Rj; an **assignment edge** Rj → Pi means an instance of Rj is allocated to Pi.
- No cycle in the graph → no deadlock.
- Cycle and **each resource type has exactly one instance** → deadlock has occurred. Here a cycle is **both necessary and sufficient**.
- Cycle but some types have **several instances** → deadlock *may* exist: a cycle is **necessary but not sufficient**. Example (Fig 8.6): cycle P1 → R1 → P3 → R2 → P1, but P4 (or P2) can release an instance, which is then allocated to P3 and breaks the cycle, so there is no deadlock.
So the four conditions are necessary for deadlock, and the conditions together with an unbreakable cycle of waits (single-instance resources) are sufficient.

**2. Prevention by denying hold and wait (4 marks).** Ensure that a process holds no resource when it requests another (§8.5.2):
- *Protocol 1:* request and be allocated **all** resources before starting execution.
- *Protocol 2:* request resources only when holding none; to ask for more, release everything held first.

**3. Associated problems (3 marks).** (i) **Low resource utilisation**: resources are allocated but unused for long periods (a lock held for the whole run but needed briefly). (ii) **Starvation**: a process needing several popular resources may wait indefinitely because at least one is always allocated elsewhere. (iii) Protocol 1 is impractical when requirements are dynamic.

**Slide images (graphical):**

![ch7-deadlocks p8 - cycle with deadlock](../images/ch7-deadlocks_p08.png)

![ch7-deadlocks p9 - cycle but no deadlock](../images/ch7-deadlocks_p09.png)

---

### 2021-Q4b-i  [4 marks]
> **Question (as printed):** "Consider the following snapshot of 4 resources (R1, R2, R3, R4) in a system with 5 processes; P0, P1, P2, P3, P4.
> Allocated (R1 R2 R3 R4): P0 2 1 0 2; P1 0 2 1 3; P2 1 1 2 1; P3 2 2 2 2; P4 3 0 2 2.
> Maximum Requirement: P0 3 2 0 4; P1 2 3 3 5; P2 4 3 5 2; P3 2 5 4 3; P4 4 0 4 5.
> No. of Maximum resources: 8 6 7 8.
> (i) What are the further requirements of each of the processes?"

**Further requirement = Need = Maximum − Allocated:**

| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| P0 | 3−2 = 1 | 2−1 = 1 | 0−0 = 0 | 4−2 = 2 |
| P1 | 2−0 = 2 | 3−2 = 1 | 3−1 = 2 | 5−3 = 2 |
| P2 | 4−1 = 3 | 3−1 = 2 | 5−2 = 3 | 2−1 = 1 |
| P3 | 2−2 = 0 | 5−2 = 3 | 4−2 = 2 | 3−2 = 1 |
| P4 | 4−3 = 1 | 0−0 = 0 | 4−2 = 2 | 5−2 = 3 |

**Check on the data:** column sums of Allocated are (8, 6, 7, **10**). The printed totals are (8, 6, 7, **8**). R1–R3 are fully allocated; R4 is **over-allocated by 2**, so the snapshot as printed is not physically consistent. This is dealt with in (ii).

---

### 2021-Q4b-ii  [12 marks]
> **Question (as printed):** "(ii) Find out whether the system is in safe state or not. Show the working of the algorithm/s. What is the safe sequence of processes, if any, in this case?"

**Step 1 – Available = Total − ΣAllocated.**
R1: 8 − 8 = 0; R2: 6 − 6 = 0; R3: 7 − 7 = 0; R4: 8 − 10 = −2.
Available cannot be negative: the printed R4 total (8) is inconsistent with the allocations (10). Whether the true total is 10 (so Available = (0,0,0,0)) or the figure is a misprint, **no instance of any resource is free**. We take **Available = (0,0,0,0)**.

**Step 2 – Safety algorithm.** Work = (0,0,0,0), Finish = [F,F,F,F,F]. Look for Finish[i] = false with Need_i ≤ Work:

| Process | Need | ≤ (0,0,0,0)? |
|---|---|---|
| P0 | (1,1,0,2) | ✗ |
| P1 | (2,1,2,2) | ✗ |
| P2 | (3,2,3,1) | ✗ |
| P3 | (0,3,2,1) | ✗ |
| P4 | (1,0,2,3) | ✗ |

Every process needs at least one unit of some resource that is not free, so no process can be chosen. The algorithm stops with all Finish[i] = false.

**Result: the system is NOT in a safe state, so there is no safe sequence.** (It is unsafe: if the processes now ask for their remaining needs, none can ever be satisfied. Unsafe states may lead to deadlock.)

*If the question intended otherwise:* if the last printed row (8, 6, 7, 8) were read as the **Available** vector instead of the totals, then every process can finish and ⟨P0, P1, P2, P3, P4⟩ is a safe sequence (verified by program). The printed heading "No. of Maximum resources" points to the totals reading above, which I take as primary.

---

### 2021-Q4b-iii  [6 marks]
> **Question (as printed):** "(iii) Suppose there is request from P3 for 2 more instances of R2 and 2 more instances of R3. Show whether this request could be granted."

**Resource-request algorithm** for P3, Request₃ = (0,2,2,0):
1. Request₃ ≤ Need₃? Need₃ = (0,3,2,1); (0,2,2,0) ≤ (0,3,2,1) ✓.
2. Request₃ ≤ Available? Available = (0,0,0,0) (from part ii); (0,2,2,0) ≤ (0,0,0,0)? R2: 2 > 0 ✗.

**Decision: the request cannot be granted; P3 must wait.** There are no free instances of R2 or R3 at all, and in any case granting would only deepen an already unsafe state. (Under the alternative reading from part ii, Available = (8,6,7,8), the request would be granted: the new state is safe with safe sequence ⟨P0, P1, P2, P3, P4⟩.)

---

## 2019

### 2019-Q4c  [3 marks]
> **Question (as printed, part c):** "What parameters of a process (to be aborted) may be considered during recovery from deadlock?"

**Context (§8.8.1).** To recover by process termination, either abort all deadlocked processes (certain but costly: long computations are lost) or abort one process at a time until the cycle is broken (more overhead: the detection algorithm must be re-run after each abort). With partial termination we must choose the victim, a policy decision like CPU scheduling, based on **minimum cost**. The factors considered are:
1. **Priority** of the process.
2. **How long the process has computed** and how much longer it needs to complete its task.
3. **How many and what types of resources** it has used (for example, whether the resources are simple to preempt).
4. **How many more resources** it needs to complete.
5. **How many processes will need to be terminated** (the number of victims).

Also note: aborting a process in the middle of updating a file or shared data can leave it inconsistent, and a held mutex must be restored to the available state.

---

### 2019-Q5c  [4 marks]
> **Question (as printed, part c):** "The following system with 4 processes and one type of resource is currently in *unsafe* state. Choose any one necessary condition for deadlock that can be prevented (at this point in time) to ensure smooth running of the system. Please provide appropriate reasons for your choice and mention the problems that this measure may come with. There are 18 nos of the resource in the system.
> Process: Maximum requirement / Currently holding: A 10/7, B 6/3, C 5/2, D 7/4."

**Why the state is unsafe (verified).** Holding = 7+3+2+4 = 16, so Free = 18 − 16 = **2**. Further need: A 3, B 3, C 3, D 3. Every process needs 3 but only 2 are free, so none can finish: no safe sequence.

**Choice: break "no preemption" (take resources away from a process).**
- *Reasons for this choice at this point in time:*
  - **Mutual exclusion** cannot be denied (units are nonsharable).
  - **Hold and wait** cannot be prevented *now*: the processes already hold resources; it can only be enforced on future requests.
  - **Circular wait** by resource ordering is meaningless with only **one** resource type.
  - **No preemption** can be applied immediately: preempt (roll back) a process that holds some units and give them to another process that can then finish.
- *Application:* preempt the cheapest victim, **C** (holds 2). Free = 2 + 2 = 4. A needs 3 ≤ 4, so A finishes and releases 10: Free = 4 − 3 + 10 = 11. Then B (3), D (3) and the restarted C (5) can all finish. (Even preempting 1 unit from C gives Free = 3 so A can finish.)
- *Problems:* the victim loses its work and must be rolled back (total rollback is simplest; partial rollback needs saved state); the same process may be chosen repeatedly → **starvation** (count rollbacks in the cost); it is feasible only for resources whose state can be saved and restored; it adds overhead and does not prevent the situation from recurring.

**Slide image (graphical, relation between safe, unsafe and deadlock states):**

![ch7-deadlocks p17 - safe, unsafe and deadlock states](../images/ch7-deadlocks_p17.png)

---

### 2019-Q6c  [4 marks; Q6: answer any three of a–f]
> **Question (as printed):** "Briefly explain the necessary conditions for deadlock to occur in a system."

A deadlock can arise only if the following four conditions hold **simultaneously** (§8.3.1):
1. **Mutual exclusion.** At least one resource is held in a nonsharable mode: only one process at a time can use it; others requesting it wait.
2. **Hold and wait.** A process holds at least one resource and waits to acquire additional resources held by other processes.
3. **No preemption.** A resource cannot be forcibly taken away; it is released only voluntarily by the process after it has completed its task.
4. **Circular wait.** There is a set {P0, P1, …, Pn} where P0 waits for a resource held by P1, P1 for one held by P2, …, Pn for one held by P0.

All four must hold for deadlock. Circular wait implies hold and wait, so the conditions are not completely independent. In a resource-allocation graph, circular wait appears as a cycle: with single-instance resources a cycle means deadlock; with multiple instances it is necessary but not sufficient.

**Slide image (graphical):**

![ch7-deadlocks p8 - resource allocation graph with a cycle](../images/ch7-deadlocks_p08.png)
