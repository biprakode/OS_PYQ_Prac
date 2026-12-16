# Wave 3 – Chapter 10: Virtual Memory (24 questions, newest paper first)

Reference: Silberschatz 10th ed. §10.1 Background, §10.2 Demand paging (basic concepts, free-frame list, performance), §10.4 Page replacement (FIFO, optimal, LRU, Belady's anomaly), §10.6 Thrashing (cause, locality model, working-set model). Slide deck: ch9-virtual_memory (9th-ed numbering). Every page-replacement trace and every effective-access-time figure below was produced in code (`scripts/wave3_verify.py`, `scripts/fill_wave3_tables.py`; output in `wave3_verify_output.txt`).

**Conventions used in every page-replacement answer.**
- *Page fault* = reference to a page that is not in a frame; *page transfer* = a page brought in from the backing store. With no dirty-page write-back considered, number of page transfers = number of page faults. Hit ratio = hits / total references.
- Frames start empty, so the first references always fault (compulsory faults).
- Tables are slot-based: each column is one reference, each row one physical frame, **F** marks a fault. FIFO replaces the frame loaded earliest; LRU replaces the frame whose page was used longest ago.
- **Belady's anomaly** (§10.4.2): for FIFO, giving a process *more* frames can *increase* its faults. LRU and OPT are *stack algorithms*: the set of pages held with n frames is always a subset of the set held with n+1 frames, so they can never show the anomaly.

Order: 2025 → 2024 → 2023 → 2022 → 2021 → 2019.

---

## 2025

### 2025-Q6b  [2 marks]
> **Question (as printed):** "What do the following mean and in which table these occur: (i) valid/invalid bit, (ii) dirty bit"

**(i) Valid–invalid bit (§9.3.3, §10.2.1).** One extra bit in every **page-table entry** (the per-process page table; the same idea appears in segment-table entries).
- *Valid* – the page belongs to the process's logical address space **and**, in a demand-paged system, is currently in memory in the frame named by the entry.
- *Invalid* – the page is either **not in the logical address space** of the process (an illegal address) or is **legal but currently on the backing store**. Any access traps to the OS; the OS looks in a table kept with the PCB to decide whether it is an illegal reference (terminate the process) or a page fault (bring the page in).

![ch8-main_memory p45 - valid (v) / invalid (i) bit in a page table](../images/ch8-main_memory_p45.png)

**(ii) Dirty (modify) bit (§10.4.1).** A bit associated with each page/frame, kept in the **page-table entry** (and copied into the TLB entry). The hardware sets it whenever any byte of the page is written. When that page is chosen as a victim, the OS looks at the bit: if it is **set**, the page differs from its copy on disk and must be written out before the frame is reused; if it is **clear**, the page is identical to the disk copy and the write-out is skipped, so the fault costs one page transfer instead of two. Read-only pages (for example code) are never dirty.

---

### 2025-Q5c  [2 marks]
> **Question (as printed):** "what is the *Effective Access Time (EAT)* in *Demand paging*?"

**Definition.** The average time to complete one memory reference in a demand-paged system, weighted by the probability that the reference page-faults (§10.2.3). With p = page-fault rate (0 ≤ p ≤ 1) and ma = memory-access time:

**EAT = (1 − p) × ma + p × (page-fault service time)**

The page-fault service time has three major components: (1) service the page-fault interrupt, (2) read in the page (disk queueing + seek + latency + transfer), and (3) restart the process. If a free frame is not available and the victim is dirty, a page-out is added.

**Book example (code-checked).** ma = 200 ns, average page-fault service time = 8 ms = 8,000,000 ns:
EAT = (1 − p)(200) + p(8,000,000) = 200 + 7,999,800 p ns. For p = 1/1000, EAT = 8,199.8 ns ≈ 8.2 µs, a slowdown by a factor of about 40. To keep degradation below 10 % (EAT < 220 ns) we need p < 2.5 × 10⁻⁶, i.e. fewer than one fault per about 399,990 accesses. EAT is directly proportional to p, so the fault rate must be kept very low.

---

### 2025-Q4c  [3+3 marks; Q4 compulsory]
> **Question (as printed):** "A process refers to 5 pages A1, B2, C3, D4, E5 in the order : A1, B2, C3, D4, A1, B2, E5, A1, B2, C3, D4, E5. If the page replacement algorithm is Least Recently Used (LRU), what is the number of page transfers with an empty internal store of 4 frames? Show the successive memory contents. How can LRU be implemented?"

**Trace (LRU, 4 frames).**

| frame | A1 | B2 | C3 | D4 | A1 | B2 | E5 | A1 | B2 | C3 | D4 | E5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | A1 | A1 | A1 | A1 | A1 | A1 | A1 | A1 | A1 | A1 | A1 | E5 |
| F2 |  | B2 | B2 | B2 | B2 | B2 | B2 | B2 | B2 | B2 | B2 | B2 |
| F3 |  |  | C3 | C3 | C3 | C3 | E5 | E5 | E5 | E5 | D4 | D4 |
| F4 |  |  |  | D4 | D4 | D4 | D4 | D4 | D4 | C3 | C3 | C3 |
| result | **F** | **F** | **F** | **F** | hit | hit | **F** | hit | hit | **F** | **F** | **F** |

*(LRU, 4 frames: 8 faults / page transfers, 4 hits, hit ratio = 4/12 = 0.333)*

**Number of page transfers = 8.** The first four references are compulsory faults. A1 and B2 then hit; E5 evicts C3 (least recently used: order of last use was C3, D4, A1, B2); A1 and B2 hit again; C3 evicts D4; D4 evicts E5; E5 evicts A1. Final contents of memory: B2, C3, D4, E5.

**Implementing LRU (§10.4.4).** LRU needs the order of the frames by time of last use, which needs hardware help. Two feasible implementations:
1. **Counters.** Add a time-of-use field to each page-table entry and a logical clock or counter to the CPU, incremented on every memory reference. On each reference the clock value is copied into the page's time-of-use field. The victim is the page with the smallest value. Costs: a search of the page table at every replacement, a memory write at every access, time values must be maintained across context switches, and clock overflow must be handled.
2. **Stack.** Keep a stack of page numbers, as a doubly linked list with head and tail pointers. On each reference the page is removed from wherever it is and put on top. The top is always the most recently used page and the bottom is always the LRU page, so the victim is found with no search. Each update is a little more expensive (up to six pointers changed) but replacement is cheap. This is best suited to software or microcode implementations.

Few systems give the hardware support true LRU needs, so real systems use LRU-approximation (reference bit, second chance).

*Draw:* the stack in the slides (ch9-virtual_memory "use of a stack to record most recent page references"): reference string 4 7 0 7 1 0 1 2 1 2 7 1 2, stack before and after the reference to page 7.

---

## 2024

### 2024-Q6A  [3+3+2 marks]
> **Question (as printed):** "Consider the following page reference string: 1 2 3 4 2 1 5 6 2 1 2 3 7 6 3 2 1 2 3 6. For First in First Out (FIFO) page replacement algorithms with 3 frames, what is the number of page faults? What will be the number of page faults if number of page frames is increased to 4? Comment on your findings. Justify properly."

**FIFO, 3 frames.**

| frame | 1 | 2 | 3 | 4 | 2 | 1 | 5 | 6 | 2 | 1 | 2 | 3 | 7 | 6 | 3 | 2 | 1 | 2 | 3 | 6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 1 | 1 | 1 | 4 | 4 | 4 | 4 | 6 | 6 | 6 | 6 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 6 |
| F2 |  | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 7 | 7 | 7 | 7 | 1 | 1 | 1 | 1 |
| F3 |  |  | 3 | 3 | 3 | 3 | 5 | 5 | 5 | 1 | 1 | 1 | 1 | 6 | 6 | 6 | 6 | 6 | 3 | 3 |
| result | **F** | **F** | **F** | **F** | hit | **F** | **F** | **F** | **F** | **F** | hit | **F** | **F** | **F** | hit | **F** | **F** | hit | **F** | **F** |

*(FIFO, 3 frames: 16 faults / page transfers, 4 hits, hit ratio = 4/20 = 0.200)*

**FIFO, 4 frames.**

| frame | 1 | 2 | 3 | 4 | 2 | 1 | 5 | 6 | 2 | 1 | 2 | 3 | 7 | 6 | 3 | 2 | 1 | 2 | 3 | 6 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 1 | 1 | 1 | 1 | 1 | 1 | 5 | 5 | 5 | 5 | 5 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | 1 | 1 |
| F2 |  | 2 | 2 | 2 | 2 | 2 | 2 | 6 | 6 | 6 | 6 | 6 | 7 | 7 | 7 | 7 | 7 | 7 | 3 | 3 |
| F3 |  |  | 3 | 3 | 3 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 6 | 6 | 6 | 6 | 6 | 6 | 6 |
| F4 |  |  |  | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 |
| result | **F** | **F** | **F** | **F** | hit | hit | **F** | **F** | **F** | **F** | hit | **F** | **F** | **F** | hit | **F** | **F** | hit | **F** | hit |

*(FIFO, 4 frames: 14 faults / page transfers, 6 hits, hit ratio = 6/20 = 0.300)*

**Result:** 16 page faults with 3 frames, 14 page faults with 4 frames.

**Comment and justification.** More frames reduced the faults (16 → 14), which is the normal behaviour: more memory holds more of the process's pages. Belady's anomaly did **not** occur on this string. It is only a possibility with FIFO, because FIFO throws out the *oldest-loaded* page even if it is in heavy use, so the contents with n+1 frames need not contain the contents with n frames. The reduction is small because the string has 7 distinct pages (minimum 7 faults) and FIFO keeps evicting pages such as 1, 2 and 3 that are used again almost immediately. (FIFO is easy to implement but does not consider usage; it never gets better than the optimal algorithm, which is the lower bound.)

---

### 2024-Q5B  [2+3 marks]
> **Question (as printed):** "What are the causes of *thrashing*? How can you relate *locality of reference* and *working set model*?"

**Thrashing** (§10.6): a process is thrashing if it spends more time paging than executing.

**Causes (§10.6.1).**
1. **Too high a degree of multiprogramming.** The OS watches CPU utilization; when it is low it admits more processes.
2. **Global page replacement.** A process that enters a new phase faults and steals frames from other processes, which then also fault. All of them queue at the paging device, the ready queue empties, CPU utilization falls, and the scheduler, seeing low utilization, admits yet more processes. Throughput plunges and effective access time rises.
3. **A process not being given enough frames for its current locality**, so it keeps evicting pages it needs again at once.

Local (priority) replacement limits the damage, since a thrashing process cannot steal frames from others, but it does not solve it: the paging queue is still long, so even non-thrashing processes see a higher fault-service time. The cure is to decrease the degree of multiprogramming and to give each process as many frames as it actually needs.

![ch9-virtual_memory p32 - CPU utilization against degree of multiprogramming; thrashing](../images/ch9-virtual_memory_p32.png)

**Locality of reference and the working-set model.** The **locality model** says that as a process executes it moves from locality to locality, where a locality is a set of pages actively used together (a function's code, its local variables, some globals). Localities may overlap; they are defined by program and data structure.

![ch9-virtual_memory p34 - locality in a memory-reference pattern](../images/ch9-virtual_memory_p34.png)

The **working-set model** is based on exactly this assumption. It fixes a *working-set window* of Δ, the most recent Δ page references. The set of distinct pages in that window is the **working set** and is an approximation of the program's current locality. Example (Figure 10.22), Δ = 10: WS(t1) = {1, 2, 5, 6, 7}, later WS(t2) = {3, 4}. If WSSi is the working-set size of process i, then total demand D = ΣWSSi. If D > m (the number of available frames), thrashing will occur. So the OS gives each process WSSi frames, admits a new process only if spare frames exist, and suspends a process if D exceeds m. This prevents thrashing while keeping multiprogramming as high as possible. In short: locality is the behaviour, the working set is its measurable approximation, and the working set sets the frame allocation that prevents thrashing. If Δ is too small the window misses part of the locality; if Δ is too large it spans several localities.

*Draw:* the reference string of Figure 10.22 with two brackets of width Δ at t1 and t2 and the working sets below them.

---

### 2024-Q5A  [3+3+2 marks]
> **Question (as printed):** "For 3 page frames consider the following reference string: 7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1 [NOTE by main session: the first 7 digits (7 0 1 2 0 3 0) are overwritten by pen ink in the scan but are visible on the page image; the 20-entry string is the classic Silberschatz LRU/FIFO string.] How many page faults does the Least Recently Used (LRU) page replacement algorithm produce? What will be the number of page faults if number of page frames is increased to 4? Comment on your findings. Justify properly."

**LRU, 3 frames.**

| frame | 7 | 0 | 1 | 2 | 0 | 3 | 0 | 4 | 2 | 3 | 0 | 3 | 2 | 1 | 2 | 0 | 1 | 7 | 0 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 7 | 7 | 7 | 2 | 2 | 2 | 2 | 4 | 4 | 4 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| F2 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 3 | 3 | 3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 |
| F3 |  |  | 1 | 1 | 1 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 7 | 7 | 7 |
| result | **F** | **F** | **F** | **F** | hit | **F** | hit | **F** | **F** | **F** | **F** | hit | hit | **F** | hit | **F** | hit | **F** | hit | hit |

*(LRU, 3 frames: 12 faults / page transfers, 8 hits, hit ratio = 8/20 = 0.400)*

**LRU, 4 frames.**

| frame | 7 | 0 | 1 | 2 | 0 | 3 | 0 | 4 | 2 | 3 | 0 | 3 | 2 | 1 | 2 | 0 | 1 | 7 | 0 | 1 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 7 | 7 | 7 | 7 | 7 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 7 | 7 | 7 |
| F2 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F3 |  |  | 1 | 1 | 1 | 1 | 1 | 4 | 4 | 4 | 4 | 4 | 4 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| F4 |  |  |  | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 | 2 |
| result | **F** | **F** | **F** | **F** | hit | **F** | hit | **F** | hit | hit | hit | hit | hit | **F** | hit | hit | hit | **F** | hit | hit |

*(LRU, 4 frames: 8 faults / page transfers, 12 hits, hit ratio = 12/20 = 0.600)*

**Result:** 12 page faults with 3 frames (this agrees with Silberschatz's own LRU figure for this string, Figure 10.15) and 8 page faults with 4 frames.

**Comment and justification.** Faults fell from 12 to 8 when one more frame was added. LRU can never be hurt by extra frames: it is a **stack algorithm**, meaning the set of pages in memory with n frames is always a subset of the set with n+1 frames, so Belady's anomaly is impossible. With 4 frames the process can hold 4 of its 6 distinct pages {0,1,2,3,4,7}, which captures the recent locality. For comparison, the same string gives 15 faults under FIFO and 9 under the optimal algorithm with 3 frames (§10.4), so LRU (12) is close to optimal and clearly better than FIFO.

---

### 2024-Q1B-ii  [part of 5 marks]
> **Question (as printed):** "Why is *busy waiting* termed as *busy*? When does *page fault* occur?" (this entry answers the page-fault part; the busy-waiting part belongs to Chapter 6)

**When does a page fault occur?** When a process references a page that is **marked invalid in its page table** because the page is legal but **not currently in main memory** (it is on the backing store), or has not yet been brought in at all (pure demand paging). The paging hardware, translating the address, notices the invalid bit and traps to the OS. The trap is the result of the OS's failure to bring the desired page into memory.

**Handling (Figure 10.5).**
1. Check an internal table (kept with the PCB) to see whether the reference was valid or invalid.
2. If invalid, terminate the process. If valid but not in memory, page it in.
3. Find a free frame (from the free-frame list).
4. Schedule a disk operation to read the page into that frame.
5. On completion, update the process's internal table and the page table to show the page is in memory (valid).
6. Restart the instruction that was interrupted by the trap; it now runs as if the page had always been there.

If no free frame exists, a victim is chosen by a page-replacement algorithm (and written out if dirty) first.

![ch9-virtual_memory p14 - steps in handling a page fault](../images/ch9-virtual_memory_p14.png)

---

## 2023

### 2023-Q5B  [3 marks]
> **Question (as printed):** "Suppose Valid-Invalid bit = "I/i" in a page table. What does it signify? What actions are taken? How will you find out Effective Access Time in such cases?"

**What it signifies.** The page-table entry's page is either **(a) not in the process's logical address space** (illegal reference) or **(b) legal but not currently in memory** (it is on the backing store). The entry for a page that has not been brought in is simply marked invalid (§10.2.1).

**Actions taken.** The access traps to the OS (the hardware notices the invalid bit during translation). The OS consults the internal table with the PCB: for case (a) the process is terminated (invalid memory access); for case (b) a page fault is serviced: find a free frame (or select a victim using a replacement algorithm if none is free), schedule a disk read of the page into it, update the process table and page table (set the bit to valid with the frame number), and restart the interrupted instruction.

**Effective access time.** Let p = page-fault probability (the probability that a reference hits an invalid, not-in-memory page) and ma = memory-access time:

EAT = (1 − p) × ma + p × T_pf

where T_pf = page-fault service time = interrupt service + page read (queueing, seek, latency, transfer) + restart (+ write-back of a dirty victim if needed). With the book's figures, ma = 200 ns and T_pf = 8 ms, EAT = 200 + 7,999,800 p ns, so p = 0.001 gives 8,199.8 ns ≈ 8.2 µs, a slowdown by about 40; p must be below 2.5 × 10⁻⁶ for less than 10 % degradation (all code-verified).

---

### 2023-Q5A  [5 marks]
> **Question (as printed):** "A process refers to 5 pages, A1, B2, C3, D4, E5 in the order : A1, B2, C3, D4, A1, B2, E5, A1, B2, C3, D4, E5. If the page replacement algorithm is FIFO, the number of page transfers with an empty internal store of 3 frames is? What will be the number of page transfers if number of page frames is increased to 4? Comment on your findings. Justify properly."

**FIFO, 3 frames.**

| frame | A1 | B2 | C3 | D4 | A1 | B2 | E5 | A1 | B2 | C3 | D4 | E5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | A1 | A1 | A1 | D4 | D4 | D4 | E5 | E5 | E5 | E5 | E5 | E5 |
| F2 |  | B2 | B2 | B2 | A1 | A1 | A1 | A1 | A1 | C3 | C3 | C3 |
| F3 |  |  | C3 | C3 | C3 | B2 | B2 | B2 | B2 | B2 | D4 | D4 |
| result | **F** | **F** | **F** | **F** | **F** | **F** | **F** | hit | hit | **F** | **F** | hit |

*(FIFO, 3 frames: 9 faults / page transfers, 3 hits, hit ratio = 3/12 = 0.250)*

**FIFO, 4 frames.**

| frame | A1 | B2 | C3 | D4 | A1 | B2 | E5 | A1 | B2 | C3 | D4 | E5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | A1 | A1 | A1 | A1 | A1 | A1 | E5 | E5 | E5 | E5 | D4 | D4 |
| F2 |  | B2 | B2 | B2 | B2 | B2 | B2 | A1 | A1 | A1 | A1 | E5 |
| F3 |  |  | C3 | C3 | C3 | C3 | C3 | C3 | B2 | B2 | B2 | B2 |
| F4 |  |  |  | D4 | D4 | D4 | D4 | D4 | D4 | C3 | C3 | C3 |
| result | **F** | **F** | **F** | **F** | hit | hit | **F** | **F** | **F** | **F** | **F** | **F** |

*(FIFO, 4 frames: 10 faults / page transfers, 2 hits, hit ratio = 2/12 = 0.167)*

**Result:** 9 page transfers with 3 frames; **10 page transfers with 4 frames.**

**Comment and justification: Belady's anomaly.** Giving the process one *more* frame made FIFO *worse* (9 → 10). This is Belady's anomaly (§10.4.2): the pages FIFO holds with 4 frames are not a superset of those it holds with 3, because FIFO evicts by *age of loading*, not by *use*. With 4 frames the older, still-needed pages (A1, B2) are the ones evicted just before they are reused, so the longer queue ends up evicting exactly the pages about to be referenced. This is the string the book uses to show the anomaly (1,2,3,4,1,2,5,1,2,3,4,5: 9 faults for 3 frames and 10 for 4).

![Belady's anomaly - faults against number of frames for this string (FIFO rises from 9 to 10 between 3 and 4 frames; LRU never rises)](../images/belady_faults_vs_frames.png)

For comparison, LRU gives 10 faults with 3 frames and 8 with 4 (never rises), because LRU is a stack algorithm and cannot show the anomaly. With 5 or more frames every algorithm gives only the 5 compulsory faults.

---

### 2023-Q1C-iii  [2 marks]
> **Question (as printed):** "What are the probable causes of thrashing?"

(§10.6.1) Thrashing is a process spending more time paging than executing. Probable causes:
1. **A process does not have enough frames** for its current locality (the pages in its working set), so every fault replaces a page that is needed again at once.
2. **Too high a degree of multiprogramming**: Σ(working-set sizes) = D exceeds the available frames m (D > m).
3. **Global page replacement combined with a CPU-utilization-driven scheduler**: a faulting process steals frames from others, they fault too, the paging device queue grows, CPU utilization falls, and the scheduler admits even more processes, which makes it worse.
4. Result: page-fault rate and effective access time shoot up, CPU utilization collapses. (Remedies: decrease the degree of multiprogramming, use local/priority replacement, allocate frames by the working-set model.)

---

### 2023-Q1C-ii  [2 marks]
> **Question (as printed):** "On what parameters does page fault service time depend?"

Page-fault service time has three major components (§10.2.3), and it depends on:
1. **Time to service the page-fault interrupt**, i.e. trap, save the registers and process state, decide it is a page fault, check legality, locate the page on disk. This depends on the CPU speed and the code in the handler (about 1 to 100 µs).
2. **Time to read in the page**, which is the dominant term and depends on the **paging device** (for an HDD about 3 ms latency + 5 ms seek + 0.05 ms transfer ≈ 8 ms), on the **page size**, and on the **queueing delay** if other requests are waiting for the paging device. If a **victim frame is dirty**, a page-out is also needed, which roughly doubles the time.
3. **Time to restart the process**, i.e. update tables, wait to be given the CPU again, restore registers and state (about 1 to 100 µs).

It also depends on whether the page comes from swap space (faster, larger blocks) or from the file system.

---

### 2023-Q1C-i  [1 mark]
> **Question (as printed):** "Is virtual memory a larger secondary memory or an illusion of large main memory?"

**An illusion of a large main memory.** Virtual memory (§10.1) is the **separation of logical memory (as seen by the programmer) from physical memory**. The programmer is given an extremely large virtual address space even though physical memory is small, so the program is not constrained by the amount of physical memory. The secondary storage (backing store / swap space) is only the mechanism that holds the pages that are not currently resident; the OS keeps in main memory only the pages in use and brings the rest in on demand. The memory the program *sees* is the virtual one; it is neither a bigger disk nor more RAM.

![ch9-virtual_memory p6 - virtual memory larger than physical memory (virtual memory, memory map, physical memory, backing store)](../images/ch9-virtual_memory_p06.png)

---

## 2022

### 2022-Q22  [2 marks]
> **Question (as printed):** "Differentiate between temporal locality and spatial locality."

(Silberschatz §10.6.1 introduces *locality of reference*, a locality being a set of pages used together. The terms temporal and spatial locality are the standard way of splitting it; they are not defined by name in the book.)

| | **Temporal locality** | **Spatial locality** |
|---|---|---|
| Meaning | A location that has just been referenced is likely to be referenced **again soon** | If a location is referenced, locations **close to it** (adjacent addresses) are likely to be referenced soon |
| Dimension | Repetition over **time** | Closeness in **address space** |
| Typical sources | Loops, subroutines called repeatedly, counters and loop variables, stack top | Sequential instruction execution, array and structure traversal |
| What it justifies | Keeping recently used pages/blocks in memory/cache (LRU, working set) | Bringing in a whole page/block (prefetch, page size, block transfer) |

---

### 2022-Q21  [2 marks]
> **Question (as printed):** "Which one will be beneficial: demand paged segmentation or demand paging? Justify your answer."

(Demand segmentation is not covered in the 10th edition; the answer below is from the paging and segmentation material in Chapters 9 and 10. I read "demand paged segmentation" as a segmented address space whose segments are divided into pages that are loaded on demand, as in the IA-32 scheme of §9.6.1.)

**Demand paging is the more beneficial scheme** for implementing virtual memory:
- Pages are **fixed-size**, so any page fits any free frame: no external fragmentation, no compaction, and allocation is trivial (free-frame list).
- **Replacement is simple**: one victim page frees exactly one frame, and every transfer is the same size.
- Only **small units** (pages) are moved, so less I/O per fault; with demand segmentation a whole variable-sized segment must be brought in, which needs a contiguous hole of the right size and may force several segments to be swapped out.
- It needs only **one translation level** (page table + TLB).

Demand-paged segmentation keeps the logical advantages of segmentation, namely protection and sharing per logical unit (code, stack, library), but pays with an **extra table lookup** (segment table, then page table, one more memory reference on a TLB miss), more complex hardware and OS tables, and internal fragmentation in the last page of every segment. For this reason modern systems (for example x86-64 in §9.6.2) use paging and keep segmentation to a minimum. Segmentation with demand paging is chosen only when per-segment protection and sharing is the priority.

---

### 2022-Q20  [2 marks]
> **Question (as printed):** "Consider the following page references during a given time interval for a memory consisting of 4 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page hits using Least Recently Used (LRU) page replacement strategy? a) 10 b) 5 c) 3 d) 0"

**Answer: (d) 0.** With 4 frames LRU faults on every one of the 12 references. The four pages {25,46,17,38} fill memory; 39 evicts 25 (LRU); then 25 is needed and has just been evicted (evicting 46); 46 is needed and has just been evicted, and so on: each page is re-referenced only after four *other* distinct pages have been used, so it would need 5 frames to stay resident. (Code check: hits = 0, faults = 12.)

---

### 2022-Q19  [2 marks]
> **Question (as printed):** "Consider the following page references during a given time interval for a memory consisting of 4 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page hits using First In First Out (FIFO) page replacement strategy? a) 10 b) 5 c) 3 d) 0"

**Answer: (d) 0.** Same reasoning: FIFO with 4 frames evicts in the order 25, 46, 17, 38, 39, 25, … and each evicted page is the next one referenced, so there are 12 faults and 0 hits (code-verified).

---

### 2022-Q18  [2 marks]
> **Question (as printed):** "Consider the following page references during a given time interval for a memory consisting of 5 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page hits using Least Recently Used (LRU) page replacement strategy? a) 10 b) 5 c) 3 d) 0"

**Answer: (b) 5.** With 5 frames the first five references (25,46,17,38,39) fill memory. The next references 25, 46 and 17 hit (3 hits). 11 evicts the LRU page (38) and 22 evicts the LRU page (39): two faults. The references 25 and 46 hit (2 more). Hits = 5, faults = 7 (code-verified).

---

### 2022-Q17  [2 marks]
> **Question (as printed):** "Consider the following page references during a given time interval for a memory consisting of 5 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page hits using First In First Out (FIFO) page replacement strategy? a) 10 b) 5 c) 3 d) 0"

**Answer: (c) 3.** The first five references fill the 5 frames; 25, 46, 17 then hit (3 hits). 11 evicts 25 (oldest), 22 evicts 46; the next references to 25 and 46 are therefore faults (25 evicts 17, 46 evicts 38). Total: 9 faults, 3 hits (code-verified). Compare with Q18: with the same 5 frames LRU gets 5 hits because it keeps the recently reused 25 and 46.

---

## 2021

### 2021-Q2a  [15 marks, with Q2b, c]
> **Question (as printed):** "Consider the following page reference during a given time interval: 25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25. Find the hit ratio using First In First Out page replacement strategy for a memory consisting of (i) 5 and (ii) 6 frames. Show the final contents of memory in each case. Compare the results and comment and justify your comments."

**(i) FIFO, 5 frames.**

| frame | 25 | 36 | 17 | 78 | 89 | 25 | 36 | 17 | 11 | 22 | 25 | 36 | 17 | 1 | 2 | 78 | 89 | 11 | 22 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 11 | 11 | 11 | 11 | 11 | 1 | 1 | 1 | 1 | 1 | 22 | 22 |
| F2 |  | 36 | 36 | 36 | 36 | 36 | 36 | 36 | 36 | 22 | 22 | 22 | 22 | 22 | 2 | 2 | 2 | 2 | 2 | 25 |
| F3 |  |  | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 25 | 25 | 25 | 25 | 25 | 78 | 78 | 78 | 78 | 78 |
| F4 |  |  |  | 78 | 78 | 78 | 78 | 78 | 78 | 78 | 78 | 36 | 36 | 36 | 36 | 36 | 89 | 89 | 89 | 89 |
| F5 |  |  |  |  | 89 | 89 | 89 | 89 | 89 | 89 | 89 | 89 | 17 | 17 | 17 | 17 | 17 | 11 | 11 | 11 |
| result | **F** | **F** | **F** | **F** | **F** | hit | hit | hit | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** |

*(FIFO, 5 frames: 17 faults / page transfers, 3 hits, hit ratio = 3/20 = 0.150)*

Final contents of memory: 78, 89, 11, 22, 25.

**(ii) FIFO, 6 frames.**

| frame | 25 | 36 | 17 | 78 | 89 | 25 | 36 | 17 | 11 | 22 | 25 | 36 | 17 | 1 | 2 | 78 | 89 | 11 | 22 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 25 | 22 | 22 | 22 | 22 | 22 | 22 | 78 | 78 | 78 | 78 | 78 |
| F2 |  | 36 | 36 | 36 | 36 | 36 | 36 | 36 | 36 | 36 | 25 | 25 | 25 | 25 | 25 | 25 | 89 | 89 | 89 | 89 |
| F3 |  |  | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 17 | 36 | 36 | 36 | 36 | 36 | 36 | 11 | 11 | 11 |
| F4 |  |  |  | 78 | 78 | 78 | 78 | 78 | 78 | 78 | 78 | 78 | 17 | 17 | 17 | 17 | 17 | 17 | 22 | 22 |
| F5 |  |  |  |  | 89 | 89 | 89 | 89 | 89 | 89 | 89 | 89 | 89 | 1 | 1 | 1 | 1 | 1 | 1 | 25 |
| F6 |  |  |  |  |  |  |  |  | 11 | 11 | 11 | 11 | 11 | 11 | 2 | 2 | 2 | 2 | 2 | 2 |
| result | **F** | **F** | **F** | **F** | **F** | hit | hit | hit | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** |

*(FIFO, 6 frames: 17 faults / page transfers, 3 hits, hit ratio = 3/20 = 0.150)*

Final contents of memory: 2, 78, 89, 11, 22, 25.

**Comparison and comment.** Both give 17 faults, 3 hits, hit ratio 3/20 = 0.15: **adding a sixth frame did not improve anything**, though it did not hurt either (no Belady's anomaly on this string). Justification: the only hits are the first repeats of 25, 36 and 17 (references 6 to 8), which are re-referenced after only four other pages, so they are still resident. After that FIFO's age-based eviction defeats it: a hit does *not* refresh a page's position in the queue, so 25 is evicted (by the load of 11 with 5 frames, by the load of 22 with 6 frames) just *before* its next reference, and the same happens to 36 and 17. The sixth frame merely delays each eviction by one load, and not by enough to catch the next reuse; it ends up holding a page (1 or 2) that is not reused soon. The string has 9 distinct pages, so it needs far more than 6 frames to do well: even the optimal algorithm needs 11 faults with 5 frames and 10 with 6, and FIFO is a poor policy for it (code-verified).

---

### 2021-Q1a  [15 marks, with Q1b, c]
> **Question (as printed):** "Consider the following page reference during a given time interval for a memory consisting of 4 frames : 25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25. Find the hit ratio using both (i) First In First Out page replacement strategy and (ii) Least Recently Used page replacement strategy. Show the final contents of memory in each case. Compare the results and comment and justify your comments."

**(i) FIFO, 4 frames.**

| frame | 25 | 36 | 17 | 78 | 89 | 25 | 36 | 17 | 11 | 22 | 25 | 36 | 17 | 1 | 2 | 78 | 89 | 11 | 22 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 25 | 25 | 25 | 25 | 89 | 89 | 89 | 89 | 11 | 11 | 11 | 11 | 17 | 17 | 17 | 17 | 89 | 89 | 89 | 89 |
| F2 |  | 36 | 36 | 36 | 36 | 25 | 25 | 25 | 25 | 22 | 22 | 22 | 22 | 1 | 1 | 1 | 1 | 11 | 11 | 11 |
| F3 |  |  | 17 | 17 | 17 | 17 | 36 | 36 | 36 | 36 | 25 | 25 | 25 | 25 | 2 | 2 | 2 | 2 | 22 | 22 |
| F4 |  |  |  | 78 | 78 | 78 | 78 | 17 | 17 | 17 | 17 | 36 | 36 | 36 | 36 | 78 | 78 | 78 | 78 | 25 |
| result | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** |

*(FIFO, 4 frames: 20 faults / page transfers, 0 hits, hit ratio = 0/20 = 0.000)*

Final contents (oldest to newest): 89, 11, 22, 25.

**(ii) LRU, 4 frames.**

| frame | 25 | 36 | 17 | 78 | 89 | 25 | 36 | 17 | 11 | 22 | 25 | 36 | 17 | 1 | 2 | 78 | 89 | 11 | 22 | 25 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 25 | 25 | 25 | 25 | 89 | 89 | 89 | 89 | 11 | 11 | 11 | 11 | 17 | 17 | 17 | 17 | 89 | 89 | 89 | 89 |
| F2 |  | 36 | 36 | 36 | 36 | 25 | 25 | 25 | 25 | 22 | 22 | 22 | 22 | 1 | 1 | 1 | 1 | 11 | 11 | 11 |
| F3 |  |  | 17 | 17 | 17 | 17 | 36 | 36 | 36 | 36 | 25 | 25 | 25 | 25 | 2 | 2 | 2 | 2 | 22 | 22 |
| F4 |  |  |  | 78 | 78 | 78 | 78 | 17 | 17 | 17 | 17 | 36 | 36 | 36 | 36 | 78 | 78 | 78 | 78 | 25 |
| result | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** |

*(LRU, 4 frames: 20 faults / page transfers, 0 hits, hit ratio = 0/20 = 0.000)*

Final contents (LRU to MRU): 89, 11, 22, 25.

**Comparison and comment.** Both algorithms give **20 faults and 0 hits, hit ratio 0**, and the same final memory contents {89, 11, 22, 25}. LRU did not beat FIFO here because of the shape of the string. Every page is re-referenced only after **four or more other distinct pages** have been used (for example 25, then 36, 17, 78, 89, then 25 again), so with 4 frames the page needed is always the one just evicted, by FIFO (oldest) and by LRU (least recently used) alike. This is the classic case of a loop over more pages than there are frames, where recency or age is a bad predictor and both policies are at their worst. The optimal algorithm, which sees the future, would need only 12 faults (hit ratio 8/20 = 0.4), and 5 frames would be enough to capture the first reuses. Moral: LRU is usually better than FIFO and never shows Belady's anomaly, but it is not guaranteed to be better on every string (code-verified).

---

## 2019

### 2019-Q2b  [3+6 marks]
> **Question (as printed):** "What is *locality model*? Explain the *Working-Set Model*."

**Locality model (§10.6.1).** As a process executes it moves from **locality to locality**. A *locality* is a set of pages that are actively used together; it is defined by program structure and data structure (a function call defines a new locality: its code, local variables and some globals; leaving the function leaves the locality). Localities may overlap (Figure 10.21: pages 18, 19, 20 are in both of the book's two localities). The model states that all programs show this reference structure, and it is the unstated principle behind caching. If a process is given enough frames for its current locality it faults only while loading those pages and then not again until it changes locality; if it is given fewer, it thrashes.

*Draw/refer:* Figure 10.21 (page number against execution time, with the locality changing at (a) and (b)); embedded under 2024-Q5B.

**Working-set model (§10.6.2).** Based on the locality assumption, it uses a parameter **Δ**, the *working-set window*: the most recent Δ page references. The **working set** WS of a process is the set of distinct pages in its most recent Δ references: a page in active use is in the working set; a page no longer used leaves it Δ time units after its last reference. It approximates the program's locality.
- Example (book, Δ = 10): for the string …2 6 1 5 7 7 7 7 5 1 | 6 2 3 4 1 2 3 4 4 4 3 4 3 4 4 4 1 3 2 3 4 4 4 3 4 4 4…, WS(t1) = {1, 2, 5, 6, 7} and WS(t2) = {3, 4}.
- **Accuracy depends on Δ:** too small and it does not cover the locality; too large and it overlaps several localities; infinite means every page the process ever touched.
- **Use:** let WSSi be the working-set size of process i; total demand D = ΣWSSi. The OS allocates WSSi frames to each process. If D > m (frames available), thrashing will occur and the OS suspends a process (its pages are written out and its frames reallocated); if D < m and spare frames exist, another process can be started. This prevents thrashing while keeping the degree of multiprogramming as high as possible, so CPU utilization is optimized.
- **Difficulty:** the window is a moving window (at every reference a new one enters, the oldest drops off), so tracking the working set exactly is costly. It is approximated with a fixed-interval timer interrupt and reference bits: e.g. Δ = 10,000 references, timer every 5,000 references, keep two history bits per page, and treat a page as in the working set if any of its bits is 1.

---

### 2019-Q2a  [10+3 marks]
> **Question (as printed):** "Consider the following page reference during a given time interval: 3,2,1,0,3,2,4,3,2,1,0,4,2,3,2,1,0,4. Find the hit ratio using First In First Out page replacement strategy for a memory consisting of (i) 3 and (ii) 4 frames. Show the contents of memory. Comment on the results and justify your comments."

**(i) FIFO, 3 frames.**

| frame | 3 | 2 | 1 | 0 | 3 | 2 | 4 | 3 | 2 | 1 | 0 | 4 | 2 | 3 | 2 | 1 | 0 | 4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 3 | 3 | 3 | 0 | 0 | 0 | 4 | 4 | 4 | 4 | 4 | 4 | 2 | 2 | 2 | 2 | 0 | 0 |
| F2 |  | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 3 | 1 | 1 | 1 | 1 | 3 | 3 | 3 | 3 | 4 |
| F3 |  |  | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| result | **F** | **F** | **F** | **F** | **F** | **F** | **F** | hit | hit | **F** | **F** | hit | **F** | **F** | hit | **F** | **F** | **F** |

*(FIFO, 3 frames: 14 faults / page transfers, 4 hits, hit ratio = 4/18 = 0.222)*

**(ii) FIFO, 4 frames.**

| frame | 3 | 2 | 1 | 0 | 3 | 2 | 4 | 3 | 2 | 1 | 0 | 4 | 2 | 3 | 2 | 1 | 0 | 4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 3 | 3 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 |
| F2 |  | 2 | 2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 4 | 4 | 4 | 4 | 4 | 0 | 0 |
| F3 |  |  | 1 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 2 | 3 | 3 | 3 | 3 | 4 |
| F4 |  |  |  | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 2 | 2 | 2 | 2 |
| result | **F** | **F** | **F** | **F** | hit | hit | **F** | **F** | **F** | **F** | **F** | **F** | hit | **F** | **F** | **F** | **F** | **F** |

*(FIFO, 4 frames: 15 faults / page transfers, 3 hits, hit ratio = 3/18 = 0.167)*

**Result:** 3 frames: 14 faults, 4 hits, hit ratio 4/18 = 0.222. 4 frames: 15 faults, 3 hits, hit ratio 3/18 = 0.167.

**Comment and justification: Belady's anomaly.** With one more frame the hit ratio *fell* (0.222 → 0.167) and the faults *rose* (14 → 15), although FIFO has more memory. This is Belady's anomaly (§10.4.2), possible only for algorithms that are not stack algorithms. FIFO's contents with 4 frames are not a superset of its contents with 3, so the extra frame changes the eviction order so that pages are evicted just before they are reused. LRU and OPT are stack algorithms and cannot behave like this. For reference, the optimal algorithm needs 10 faults with 3 frames and 7 with 4 (code-verified).

---

### 2019-Q1b  [2+2+2 marks]
> **Question (as printed):** "What is *thrashing*? Which situation leads to thrashing? What is the effect of *thrashing*?"

**What it is (§10.6).** A process is **thrashing** if it is spending more time paging than executing: it has too few frames to hold the pages it is actively using, so it faults, replaces a page it will need again straight away, faults again, and so on.

**Situation that leads to it (§10.6.1).** The OS monitors CPU utilization; when it is low it increases the degree of multiprogramming, under a *global* replacement policy. A process entering a new phase takes frames from others, those fault and take frames from still others, they all queue at the paging device, the ready queue empties, utilization drops further, and the scheduler admits even more processes. In general it occurs when the total working-set demand D = ΣWSSi exceeds the available frames m, or when a process is not given enough frames for its locality.

**Effect.** The page-fault rate rises tremendously, effective memory-access time increases, CPU utilization drops sharply, and system throughput plunges because no useful work gets done; the processes spend nearly all their time waiting for the paging device. To stop it the degree of multiprogramming must be decreased (or the working-set strategy used).

*Draw:* CPU utilization against degree of multiprogramming (slide ch9-virtual_memory "Thrashing"): utilization rises to a maximum and then collapses at the thrashing region.

---

### 2019-Q1a  [10+3 marks]
> **Question (as printed):** "Consider the following page reference during a given time interval for a memory consisting of 4 frames : 5,6,7,8,9,5,6,7,1,2,5,6,7,1,2,8,9,1,2,5. Find the hit ratio using both (i) First In First Out page replacement strategy and (ii) Least Recently Used page replacement strategy. Show the contents of memory. Comment on the results and justify your comments."

**(i) FIFO, 4 frames.**

| frame | 5 | 6 | 7 | 8 | 9 | 5 | 6 | 7 | 1 | 2 | 5 | 6 | 7 | 1 | 2 | 8 | 9 | 1 | 2 | 5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 5 | 5 | 5 | 5 | 9 | 9 | 9 | 9 | 1 | 1 | 1 | 1 | 7 | 7 | 7 | 7 | 9 | 9 | 9 | 9 |
| F2 |  | 6 | 6 | 6 | 6 | 5 | 5 | 5 | 5 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 5 |
| F3 |  |  | 7 | 7 | 7 | 7 | 6 | 6 | 6 | 6 | 5 | 5 | 5 | 5 | 2 | 2 | 2 | 2 | 2 | 2 |
| F4 |  |  |  | 8 | 8 | 8 | 8 | 7 | 7 | 7 | 7 | 6 | 6 | 6 | 6 | 8 | 8 | 8 | 8 | 8 |
| result | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | hit | hit | **F** |

*(FIFO, 4 frames: 18 faults / page transfers, 2 hits, hit ratio = 2/20 = 0.100)*

**(ii) LRU, 4 frames.**

| frame | 5 | 6 | 7 | 8 | 9 | 5 | 6 | 7 | 1 | 2 | 5 | 6 | 7 | 1 | 2 | 8 | 9 | 1 | 2 | 5 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| F1 | 5 | 5 | 5 | 5 | 9 | 9 | 9 | 9 | 1 | 1 | 1 | 1 | 7 | 7 | 7 | 7 | 9 | 9 | 9 | 9 |
| F2 |  | 6 | 6 | 6 | 6 | 5 | 5 | 5 | 5 | 2 | 2 | 2 | 2 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| F3 |  |  | 7 | 7 | 7 | 7 | 6 | 6 | 6 | 6 | 5 | 5 | 5 | 5 | 2 | 2 | 2 | 2 | 2 | 2 |
| F4 |  |  |  | 8 | 8 | 8 | 8 | 7 | 7 | 7 | 7 | 6 | 6 | 6 | 6 | 8 | 8 | 8 | 8 | 5 |
| result | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | **F** | hit | hit | **F** |

*(LRU, 4 frames: 18 faults / page transfers, 2 hits, hit ratio = 2/20 = 0.100)*

**Result:** FIFO: 18 faults, 2 hits, hit ratio 2/20 = 0.10. LRU: 18 faults, 2 hits, hit ratio 0.10. Final contents: FIFO {2, 8, 9, 5}; LRU {9, 1, 2, 5} (LRU to MRU).

**Comment and justification.** The two policies give the **same hit ratio (0.10)**, though the final memory contents differ. Both do badly because the string cycles through 7 distinct pages (5, 6, 7, 8, 9, 1, 2) but only 4 frames are available, and most pages are re-referenced after four or more other pages (5, 6, 7 first repeat after four others), so the page needed next is almost always the one just evicted. This is the *loop over more pages than frames* case in which neither age (FIFO) nor recency (LRU) predicts the future. The only hits are the references to 1 and 2 near the end (18th and 19th references), which come within three other pages of their previous use. The optimal algorithm needs only 10 faults (hit ratio 0.5), the lower bound. In general LRU is a stack algorithm and is expected to be at least as good as FIFO, but on a cyclic reference pattern larger than memory the two can tie (code-verified).
