# Wave 3 – Chapter 9: Main Memory (31 questions, newest paper first)

Reference: Silberschatz 10th ed. §9.1 Background (address binding, logical vs physical address space, MMU), §9.2 Contiguous memory allocation (protection, first/best/worst fit, fragmentation, compaction), §9.3 Paging (basic method, TLB, protection, shared pages), §9.4 Structure of the page table (hierarchical, hashed, inverted), §9.5 Swapping, §9.6 Intel IA-32 / x86-64. Slide deck: ch8-main_memory (9th-ed numbering). The 10th edition dropped the stand-alone segmentation section, so segmentation answers use the slide deck (slides 25–29) plus the IA-32 material of §9.6.1. The buddy system and slab allocator (asked here under Ch 9 in the tracker) are in the book at §10.8. All numerical work (best/first fit, effective access times, two-level paging arithmetic) was run in code: `scripts/wave3_verify.py`, output in `wave3_verify_output.txt`.

Order: 2025 → 2024 → 2023 → 2022 → 2021 → 2019.

---

## 2025

### 2025-Q6a  [3 marks]
> **Question (as printed):** "What is *Translation Lookaside Buffer (TLB)* and how is it used?"

**What it is (§9.3.2.1).** When the page table is kept in main memory (located through the page-table base register, PTBR), every data access needs two memory accesses: one for the page-table entry and one for the data, a slowdown by a factor of 2. The standard solution is a small, fast-lookup hardware cache called the **translation look-aside buffer**. It is **associative, high-speed memory**: each entry has a *key* (page number) and a *value* (frame number), and the key presented is compared with all entries simultaneously. It is small (typically 32 to 1,024 entries); some CPUs have separate instruction and data TLBs and several levels of TLB.

**How it is used (Figure 9.12).**
1. The CPU generates a logical address (p, d). The MMU first presents p to the TLB.
2. **TLB hit:** the frame number f is returned immediately and the physical address (f, d) is formed. The search is part of the instruction pipeline, so it adds essentially no time.
3. **TLB miss:** the page table in memory is consulted using p (one extra memory reference) to obtain f; the (p, f) pair is then **added to the TLB** for the next reference. If the TLB is full an entry is replaced (LRU, round-robin or random); some entries (key kernel code) can be *wired down* and never removed.
4. Each process has its own page table, so the TLB must be **flushed on a context switch**, or entries must carry an **address-space identifier (ASID)** identifying which process owns them; otherwise a process could use another's translations.

**Effect (book example).** With an 80 % hit ratio and a 10 ns memory access, effective access time = 0.80 × 10 + 0.20 × 20 = 12 ns; with 99 % it is 10.1 ns.

![ch8-main_memory p42 - paging hardware with TLB](../images/ch8-main_memory_p42.png)

---

### 2025-Q5b  [3 marks]
> **Question (as printed):** "How does *Buddy System memory allocator* work?"

(Book §10.8.1.) The buddy system allocates memory from a fixed-size segment of **physically contiguous pages** using a **power-of-2 allocator**: requests are satisfied in units that are a power of 2 (4 KB, 8 KB, 16 KB, …), and a request of any other size is **rounded up to the next power of 2** (an 11 KB request gets a 16 KB block).

**Allocation by splitting.** Start with the whole segment, e.g. 256 KB. For a 21 KB request the next power of 2 is 32 KB. The segment is split into two 128 KB buddies (A_L, A_R); one of these is split into two 64 KB buddies (B_L, B_R); one of those is split into two 32 KB buddies (C_L, C_R); C_L is allocated to the request. Splitting always produces two equal "buddies".

**Freeing by coalescing.** When C_L is released and its buddy C_R is free, they are merged into the 64 KB block B_L; if B_R is also free they merge into the 128 KB block A_L, and so on, up to the original 256 KB. Finding the buddy is quick (its address differs only in one bit of the block address), so coalescing is fast. This is the main advantage.

**Drawback.** Rounding up to a power of 2 causes **internal fragmentation**: a 33 KB request needs a 64 KB block, and in the worst case just under 50 % of the block is wasted. (21 KB in a 32 KB block wastes 11 KB; code-checked.)

![ch9-virtual_memory p38 - buddy system allocation, 256 KB segment split into buddies](../images/ch9-virtual_memory_p38.png)

---

### 2025-Q3c  [5 marks]
> **Question (as printed):** "How can *Segmentation memory allocation technique* be combined with *Paging memory allocation technique*? How will the information be kept? What will be the components of the virtual address?"

**How they are combined.** Segmentation gives the user's logical view (code, data, stack, libraries as separate segments, with per-segment protection and sharing) but needs contiguous memory per segment, so it suffers from external fragmentation. Paging removes external fragmentation. Combining them, **each segment is itself divided into fixed-size pages** and the pages are placed in any free frames. Translation runs in two steps (the IA-32 scheme, §9.6.1, Figure 9.21):
1. The CPU generates a **logical address** which goes to the **segmentation unit**; it uses the segment descriptor to check the limit and produces a **linear address** (segment base + offset).
2. The linear address goes to the **paging unit**, which maps it through the page tables to the **physical address**. The two units together form the MMU.

**How the information is kept (IA-32).**
- **Segment descriptors** (8 bytes each, with the base and limit of the segment and its protection information) are held in two tables: the **local descriptor table (LDT)**, for up to 8 K segments private to the process, and the **global descriptor table (GDT)**, for up to 8 K segments shared by all processes. A segment may be up to 4 GB and a process may have up to 16 K segments. Six segment registers (with six 8-byte cached descriptors) allow six segments to be addressed at any time without reading memory for every reference.
- **Page directory and page tables** (two levels), located through register **CR3**, which points to the page directory of the current process; a page directory entry points to an inner page table whose entries give the frame numbers. Page size 4 KB (or 4 MB if the page-size flag is set).

**Components of the virtual (logical) address.**
- Logical address = **(selector, offset)**: a **16-bit selector** = s (13 bits, segment number) + g (1 bit, GDT or LDT) + p (2 bits, protection), and a **32-bit offset** within the segment.
- Linear address (32 bits) = **p1 (10 bits, page-directory index) | p2 (10 bits, page-table index) | d (12 bits, offset in 4 KB page)**.
- In generic paged-segmentation terms the virtual address is thus **(segment number s, page number p, offset d)**: s selects the segment, p selects a page of that segment, d is the offset in the page.

![ch8-main_memory p62 - logical to physical address translation in IA-32 (segmentation unit then paging unit)](../images/ch8-main_memory_p62.png)

![ch8-main_memory p63 - IA-32 segmentation: selector and offset, descriptor table, 32-bit linear address](../images/ch8-main_memory_p63.png)

---

### 2025-Q2b  [2×2 marks]
> **Question (as printed):** "What is the ideological difference between *Segmentation memory allocation technique* and *Paging memory allocation technique*? How are the logical addresses interpreted in both the above cases?"

**Ideological difference.**
- **Segmentation** follows the **user's view of memory**: a program is a collection of *logical units* (main program, procedures, functions, objects, local and global variables, stack, symbol table, arrays), each a **segment of variable length**. Segments are allocated contiguously, so allocation is the dynamic storage-allocation problem and **external fragmentation** results. Protection and sharing are per logical unit.
- **Paging** is purely a **system-level (physical) division**, invisible to the user: logical memory is split into fixed-size **pages** and physical memory into **frames** of the same size; the process's address space is non-contiguous, so there is **no external fragmentation** (only internal fragmentation in the last page).

**Interpretation of the logical address.**
- **Segmentation:** a two-tuple **<segment-number s, offset d>**. s indexes the **segment table**, each entry holding a **base** (starting physical address) and a **limit** (length). If d < limit the physical address is **base + d**, otherwise a trap (addressing error). (STBR points to the table, STLR gives the number of segments; s is legal if s < STLR.)
- **Paging:** the address is split into **page number p and page offset d**. For a logical address space 2^m and page size 2^n, the high-order m − n bits are p and the low n bits are d. p indexes the **page table** to get the frame number f; the physical address is f concatenated with d (the offset is unchanged).

![ch8-main_memory p30 - segmentation hardware](../images/ch8-main_memory_p30.png)

![ch8-main_memory p33 - paging hardware](../images/ch8-main_memory_p33.png)

---

### 2025-Q1e  [3 marks]
> **Question (as printed):** "What are fixed equal size partitioned memory and fixed variable size partitioned memory?"

(Fixed partitioning is not described in the 10th edition, which starts with the variable-partition scheme of §9.2.2. The definitions below are the standard ones.)

In **fixed partitioning** memory is divided into a number of partitions at **system-generation time** and the partition boundaries do not change; each partition holds exactly one process.
- **Fixed equal-size partitions:** all partitions have the same size. A process whose size is ≤ the partition size can be loaded into any free partition (simple: no choice of placement); a process larger than the partition cannot be run at all (unless overlays are used). Every process wastes the unused part of its partition: **internal fragmentation**, which is large for small processes.
- **Fixed variable (unequal)-size partitions:** the partitions have different sizes. A process is placed in a partition that is large enough, ideally the **smallest** that fits (one queue per partition, or one queue with a best-fit choice). Internal fragmentation is reduced and bigger processes can be run, but a small number of large partitions may stay idle while small partitions have a queue.
- In both cases the **number of partitions bounds the degree of multiprogramming**, and neither gives any external-fragmentation trouble inside the partitions. The variable-partition scheme in the book (§9.2.2) differs because partition sizes are chosen dynamically from the process sizes.

---

### 2025-Q1d  [3 marks]
> **Question (as printed):** "Distinguish between the two types of memory fragmentation with respect to their occurrences and management."

(§9.2.3.)

| | **Internal fragmentation** | **External fragmentation** |
|---|---|---|
| **What it is** | Memory allocated to a process is slightly larger than requested; the unused part is **inside** the allocated partition/block | Enough total free memory exists to satisfy a request, but it is broken into many small **non-contiguous** holes |
| **Occurs in** | Fixed-size units: fixed partitions, paging (the last page of a process), buddy system rounding to a power of 2, a hole left by exact-fit allocation of a few bytes | Contiguous variable-size allocation: variable partitions with first-fit/best-fit, segmentation. First fit analysis: given N allocated blocks about 0.5 N blocks are lost (**50-percent rule**: one-third of memory unusable) |
| **Management** | Choose smaller allocation units (smaller pages/partitions), partitions matched to request sizes, break memory into fixed blocks and accept the loss; cannot be reclaimed by moving data | **Compaction** (shuffle memory to make one large hole; possible only with dynamic execution-time relocation, and expensive), or allow **non-contiguous allocation (paging, or segmentation with paging)**, which removes external fragmentation |

---

## 2024

### 2024-Q6D  [3 marks]
> **Question (as printed):** "How is the logical address interpreted in *Paged Segmentation* scheme?"

In paged segmentation each segment is divided into fixed-size pages, so the logical (virtual) address has **three components: <segment number s, page number p, offset d>**:
1. **s** indexes the segment table (STBR gives its base); the entry gives the base of that segment's **page table** and its length (limit). If the segment number or page number is out of range (s ≥ STLR, or p beyond the limit) the hardware traps.
2. **p** indexes the page table of that segment to get the **frame number f** (protection and valid bits are checked).
3. **d** is the offset within the page; it is **not changed**: the physical address is **f × page size + d**.

In the IA-32 realization (§9.6.1) the logical address is a **(selector, offset)** pair: the 16-bit selector = s (13 bits) + g (1 bit: GDT or LDT) + p (2 bits: protection); the 32-bit offset is added to the segment base from the descriptor to give a **32-bit linear address**, which the paging unit then reads as **p1 (10) | p2 (10) | d (12)**, a two-level page-table lookup through the page directory (register CR3).

*Draw/refer:* Figure 9.21 and 9.22 (selector + offset → descriptor table → 32-bit linear address); embedded under 2025-Q3c.

---

### 2024-Q6C  [3 marks]
> **Question (as printed):** "How is kernel memory allocated using *slab allocation technique*?"

(§10.8.2.) A **slab** is made of one or more physically contiguous pages. A **cache** consists of one or more slabs. There is **one cache for each unique kernel data structure** (process descriptors, file objects, semaphores, …), and each cache is populated with **objects**, instantiations of that data structure.

**Allocation.** When a cache is created, a number of objects are allocated in it and all are initially marked **free** (for example a 12 KB slab of three contiguous 4 KB pages holds six 2 KB objects). When the kernel needs an object of that type it takes any free object from the cache and marks it **used**. A slab (in Linux) is in one of three states: **full** (all used), **empty** (all free), **partial** (mixed). The allocator first tries a free object in a **partial** slab; if none, a free object from an **empty** slab; if there are no empty slabs, a **new slab** is allocated from contiguous physical pages and assigned to the cache. When the kernel releases an object, it is marked free again and returned to its cache.

Example: for a new process Linux needs a `struct task_struct` (about 1.7 KB); the cache supplies an already-allocated, free object.

**Benefits.** (1) **No memory is wasted due to fragmentation**, since each cache is carved into chunks exactly the size of its object; (2) **requests are satisfied quickly**, because objects are created in advance and simply handed out from the cache, and creating and destroying objects (frequent for kernel structures) costs almost nothing.

![ch9-virtual_memory p40 - slab allocation: kernel objects, caches, slabs, contiguous pages](../images/ch9-virtual_memory_p40.png)

---

### 2024-Q5C  [4 marks]
> **Question (as printed):** "How is *inverted page table* implemented? What is the advantage? What may be the disadvantage?"

(§9.4.3.) A normal page table is per process and has one entry per *page* of the virtual address space, which can be millions of entries (a 32-bit space with 4 KB pages needs 2^20 entries = 4 MB per process). An **inverted page table** has **one entry for each real page (frame) of physical memory**, so there is **only one page table in the system**.

**Implementation.** Each entry holds the **virtual page number of the page stored in that frame together with information identifying the process that owns it** (process-id or address-space identifier). A virtual address is the triple **<process-id, page-number, offset>**. On a reference the pair <process-id, page-number> is presented to the table and searched for a match; if the match is at entry **i**, the physical address is **<i, offset>** (frame number = index of the entry). If there is no match, an illegal address access (or a page fault) is signalled. Because the table is sorted by physical address while lookups are by virtual address, a **hash table** (hashed on the virtual page number) is used to limit the search to one or a few entries; the TLB is searched first. Used by the 64-bit UltraSPARC and PowerPC, and by IBM from System/38 onward.

**Advantage.** It **decreases the memory needed to store page tables**: the size is proportional to physical memory, not to the (huge) virtual address space times the number of processes.

**Disadvantages.** (1) It **increases the time to search** the table at each reference; with a hash table, one virtual reference needs at least **two real memory reads** (hash-table entry plus page-table entry) on a TLB miss. (2) **Shared memory is hard**: there is only one virtual-page entry for each physical frame, so a frame cannot have two shared virtual addresses; only one mapping can exist at a time and a reference by another sharer causes a page fault that replaces the mapping.

![ch8-main_memory p58 - inverted page table architecture (pid, p, d searched to find i)](../images/ch8-main_memory_p58.png)

---

### 2024-Q4D  [2+2 marks]
> **Question (as printed):** "How can sharing be achieved in *Segmentation* memory management scheme? How is the sharing different from *Paging* memory management?"

**Sharing in segmentation.** Sharing is done **at segment level**: the segment-table entries of two (or more) processes point to the **same physical segment** (same base and limit). A shared segment is a logical unit such as a library, an editor's code or a data area, and the protection bits (read/write/execute) are stored per segment entry, so one process can have read-write access and another read-only. A subtle point: if the shared segment contains pointers to itself (jumps within the segment), it must have the **same segment number in every process**.

**Sharing in paging.** Sharing is at **page level**: the page tables of the processes map their pages onto the **same physical frames**. The shared code must be **reentrant (non-self-modifying)**, and the shared pages appear in the same logical position in each process so that internal references stay valid; the OS should enforce the read-only nature of shared code. Example: the C library `libc` shared by 40 processes needs 2 MB, not 80 MB. Private code and data stay on separate frames per process.

**Difference.** Segmentation shares **logical, variable-length units** with natural **protection per unit** (a whole procedure or table, sharing is visible to the programmer); paging shares **fixed-size, arbitrary slices** of the address space, where the unit has no logical meaning, so one logical object may span several pages that must all be mapped consistently; protection is on each page.

![ch8-main_memory p47 - shared pages: process P1, P2, P3 page tables pointing to common code frames](../images/ch8-main_memory_p47.png)

---

### 2024-Q3C  [2 marks]
> **Question (as printed):** "What is *compaction*?"

**Compaction** (§9.2.3) is a solution to **external fragmentation**: the contents of memory are **shuffled so that all the free memory is placed together in one large block**. The simplest algorithm moves all processes toward one end of memory and all holes go to the other end, creating one large hole that can satisfy larger requests.
- It is possible **only if relocation is dynamic and done at execution time**: moving a process then needs only a copy of its program and data and an update of its base (relocation) register. If relocation is static (assembly/load time) compaction cannot be done.
- It **can be expensive** (copying much memory), so the cost must be weighed; the alternative is non-contiguous allocation (paging).

---

## 2023

### 2023-Q7c  [3+2 marks]
> **Question (as printed):** "What is Translation Lookaside Buffer (TLB)? What is the Effective Access time for the situation with 90% hit ratio, TLB search time 18 ns and memory access time 115 ns?"

**TLB:** a small, fast **associative hardware cache of page-table entries** (key = page number, value = frame number) used so that most address translations avoid the extra memory access to the page table; on a miss the entry is fetched from the page table and loaded into the TLB (full definition under 2025-Q6a).

**Effective access time (single-level page table in memory; TLB searched on every reference).**
- TLB hit (probability 0.90): TLB search + one memory access = 18 + 115 = **133 ns**.
- TLB miss (probability 0.10): TLB search + page-table access + data access = 18 + 115 + 115 = **248 ns**.

EAT = 0.90 × 133 + 0.10 × 248 = 119.7 + 24.8 = **144.5 ns** (code-verified).

(If the TLB search time were ignored, as in the book's own example, §9.3.2.1: EAT = 0.9 × 115 + 0.1 × 230 = 126.5 ns. The question gives the search time, so it is included.)

---

### 2023-Q7b  [3 marks]
> **Question (as printed):** "Compare external fragmentation and internal fragmentation."

| | **External fragmentation** | **Internal fragmentation** |
|---|---|---|
| Meaning | Free memory is split into many small, non-contiguous holes; the total is enough for a request but no single hole is | Part of an allocated block/partition/page is unused; the waste is **inside** the allocated unit |
| Where | **Outside** the allocated blocks, between processes | **Inside** the allocated block |
| Occurs in | Variable-size partitions, contiguous allocation, segmentation (first fit, best fit) | Fixed partitions, paging (last page), buddy system |
| Cause | Processes of different sizes loaded and removed leave scattered holes | Allocation in fixed-size units larger than the request |
| Remedy | Compaction (needs dynamic relocation); non-contiguous allocation (paging) | Smaller units/pages/partitions; cannot be recovered |
| Extent | 50-percent rule: about 0.5 N blocks lost per N allocated (first fit) | On average about half a page per process; worst case just under one page |

---

### 2023-Q7a  [4 marks]
> **Question (as printed):** "Consider six memory partitions of sizes 200 KB, 400 KB, 600 KB, 500 KB, 300 KB and 250 KB, where KB refers to kilobyte. These partitions need to be allotted to four processes of sizes 357 KB, 210 KB, 468 KB and 491 KB in that order. If the first fit algorithm is used, which partitions are NOT allotted to any process? Can all the processes be accommodated? Why or why not?"

**First fit (§9.2.2): allocate the first partition, scanning in the given order, that is big enough.** Partition order: 200, 400, 600, 500, 300, 250.

| Process | Partition chosen | Reason | Internal fragment |
|---|---|---|---|
| 357 KB | 400 KB | 200 is too small; 400 is the first that fits | 43 KB |
| 210 KB | 600 KB | 200 too small, 400 taken, **600 is the first free one that fits** | 390 KB |
| 468 KB | 500 KB | 200 too small, 400 and 600 taken, 500 fits | 32 KB |
| 491 KB | **none** | free partitions are 200, 300, 250 KB, all smaller than 491 KB | |

**Partitions NOT allotted: 200 KB, 300 KB and 250 KB.**
**No, not all processes can be accommodated: the 491 KB process cannot be placed.** The free partitions total 750 KB, which is more than 491 KB, but each is separately smaller, so this is a case of (external) fragmentation caused by first fit having placed the 210 KB process in the large 600 KB partition. (Best fit, in 2023-Q6a, does accommodate all four.) Code-verified.

---

### 2023-Q6c  [3+2 marks]
> **Question (as printed):** "What is Translation Lookaside Buffer (TLB)? What is the Effective Access time for the situation with 97% hit ratio, TLB search time 15 ns and memory access time 100 ns?"

**TLB:** a small, fast associative cache of (page number → frame number) entries kept in hardware, used to avoid the extra memory access for the page-table lookup (full description under 2025-Q6a).

**Effective access time (single-level page table in memory).**
- Hit (0.97): 15 + 100 = **115 ns**.
- Miss (0.03): 15 + 100 (page table) + 100 (data) = **215 ns**.

EAT = 0.97 × 115 + 0.03 × 215 = 111.55 + 6.45 = **118.0 ns** (code-verified), i.e. an 18 % slowdown over the 100 ns raw memory time. (Ignoring the TLB search time, as the book's example does: 0.97 × 100 + 0.03 × 200 = 103 ns.)

---

### 2023-Q6b  [4 marks]
> **Question (as printed):** "How can segmentation be combined with paging? What will be the components of the virtual address?"

**Combination.** Each segment is divided into fixed-size pages. A logical address goes first to the **segmentation unit**, which uses the **segment descriptor** (base, limit, protection from the LDT/GDT) to check the offset against the limit and produce a **linear address**; this goes to the **paging unit**, which translates it through the page tables (page directory then page table, located through CR3) into the **physical address**. Segmentation provides the user's logical view, sharing and protection; paging removes the external fragmentation and the need for contiguous segments (§9.6.1, Figure 9.21).

**Components of the virtual (logical) address.**
- **(selector, offset):** a 16-bit selector (s: 13 bits segment number, g: 1 bit GDT/LDT, p: 2 bits protection) plus a 32-bit offset.
- After segmentation, the 32-bit linear address is **p1 (10 bits) | p2 (10 bits) | d (12 bits)**: page-directory index, page-table index, and offset in the 4 KB page.
- Generically: **<segment number, page number, page offset>**.

*Draw/refer:* CPU → segmentation unit → linear address → paging unit → physical address (embedded under 2025-Q3c), then the p1 | p2 | d split of the linear address.

---

### 2023-Q6a  [3 marks]
> **Question (as printed):** "Consider six memory partitions of sizes 200 KB, 400 KB, 600 KB, 500 KB, 300 KB and 250 KB, where KB refers to kilobyte. These partitions need to be allotted to four processes of sizes 357 KB, 210 KB, 468 KB and 491 KB in that order. If the best fit algorithm is used, which partitions are NOT allotted to any process? Can all the processes be accommodated?"

**Best fit (§9.2.2): allocate the smallest partition that is big enough.**

| Process | Candidates that fit | Chosen (smallest) | Internal fragment |
|---|---|---|---|
| 357 KB | 400, 600, 500 | **400 KB** | 43 KB |
| 210 KB | 400 (taken), 600, 500, 300, 250 | **250 KB** | 40 KB |
| 468 KB | 600, 500 | **500 KB** | 32 KB |
| 491 KB | 600 only (500 taken) | **600 KB** | 109 KB |

**Partitions NOT allotted: 200 KB and 300 KB.** **Yes, all four processes can be accommodated.** Best fit keeps the large partitions free for the large processes (the 491 KB process gets the 600 KB partition), whereas first fit (2023-Q7a) wasted the 600 KB partition on a 210 KB process and could not place the 491 KB one. Total internal fragmentation here is 43 + 40 + 32 + 109 = 224 KB. Code-verified.

---

## 2022

### 2022-Q24  [2 marks]
> **Question (as printed):** "What type of fragmentation does buddy memory allocation lead to and how?"

**Internal fragmentation** (§10.8.1). The buddy system satisfies requests only in blocks that are powers of 2, so every request is **rounded up to the next power of 2**. The block is larger than the request and the difference is wasted inside the allocated block: a 33 KB request is given a 64 KB block (31 KB wasted), a 21 KB request gets 32 KB (11 KB wasted). It cannot be guaranteed that less than 50 % of the allocated unit will be wasted. (The free blocks are kept in power-of-2 lists and coalesced with their buddies, so the scheme largely avoids the external-fragmentation problem.)

---

### 2022-Q23  [2 marks]
> **Question (as printed):** "Does implementation of Inverted page table help? Justify your answer."

**It helps in space, but costs time and complicates sharing (§9.4.3).**
- **Helps:** it removes the per-process page tables and keeps one table with one entry per physical frame. For a 32-bit address space with 4 KB pages, a normal table has 2^20 entries (4 MB per process at 4 bytes each, code-checked), multiplied by the number of processes; the inverted table size depends only on the physical memory, and for 64-bit address spaces multilevel page tables become impractical, so hashed and inverted tables are the practical choice (UltraSPARC, PowerPC).
- **Costs:** the table is sorted by frame number but searched by virtual page, so a hash table is needed and a TLB miss costs at least two memory reads; **shared memory is difficult** because one frame can have only one virtual address entry.
- **Verdict:** yes, it helps when memory for page tables is the bottleneck and a good TLB hides the search cost; it is not helpful when much sharing is needed.

---

### 2022-Q16  [2 marks]
> **Question (as printed):** "Internal fragmentation occurs in ________________ a) Segmentation b) Paging c) OS kernel d) None of the above"

**Answer: (b) Paging.** A process rarely fills its last page, so the unused remainder of the last page is internal fragmentation (on average about half a page; for example a process of 72,766 bytes with 2,048-byte pages needs 36 pages and wastes 962 bytes). Segmentation allocates exactly sized segments, so its problem is external fragmentation.

---

### 2022-Q15  [2 marks]
> **Question (as printed):** "A solution to the problem of external fragmentation is ____________ a) compaction b) smaller memory space c) both (a) and (b) d) none of the mentioned"

**Answer: (a) compaction.** Compaction shuffles the memory contents to place all free memory together in one large block (possible only with dynamic, execution-time relocation). Smaller memory space is not a remedy. (Non-contiguous allocation by paging also eliminates it.)

---

## 2021

### 2021-Q7c  [5 marks]
> **Question (as printed):** "What is the concept of segmentation with paging in Intel architecture?"

(§9.6.1 IA-32.) Memory management in IA-32 has two components, **segmentation and paging**. The CPU generates a logical address that goes to the **segmentation unit**, which produces a **linear address**; the linear address goes to the **paging unit**, which produces the **physical address**. The two together are the equivalent of the MMU.

**Segmentation (Figure 9.22).** A segment can be up to 4 GB; up to 16 K segments per process, divided into a private partition (8 K segments in the **LDT**, local descriptor table) and a shared partition (8 K segments in the **GDT**, global descriptor table). Each table entry is an 8-byte **segment descriptor** with the base and limit. The logical address is **(selector, offset)**: selector = s (13 bits) + g (1 bit: LDT/GDT) + p (2 bits: protection); the offset is 32 bits. Six segment registers (with six cached descriptors) hold six segments at a time. The limit is used to check validity; if invalid a trap occurs; otherwise offset + base = the **32-bit linear address**.

**Paging (Figure 9.23).** Two-level paging: the linear address is **p1 (10 bits) | p2 (10 bits) | d (12 bits)**. The 10 high-order bits index the **page directory** (the outer page table; CR3 points to it), the next 10 bits index the inner **page table**, and d is the offset in a 4 KB page. If the **Page Size flag** is set, the page directory entry points directly to a **4 MB** page and the 22 low-order bits are the offset. Page tables can be swapped to disk (an invalid bit in the page-directory entry shows it, and the remaining 31 bits give the disk location). **PAE** (page address extension) makes paging three-level and the entries 64-bit so that 32-bit CPUs can address more than 4 GB of physical memory.

![ch8-main_memory p62 - IA-32 logical to physical address translation](../images/ch8-main_memory_p62.png)

![ch8-main_memory p63 - IA-32 segmentation](../images/ch8-main_memory_p63.png)

![ch8-main_memory p64 - IA-32 paging: page directory, page table, 4 KB or 4 MB page](../images/ch8-main_memory_p64.png)

---

### 2021-Q2c  [3 marks]
> **Question (as printed):** "What is external fragmentation?"

**External fragmentation** (§9.2.3) exists when there is **enough total free memory to satisfy a request, but the available spaces are not contiguous**: memory is fragmented into a large number of small holes. It arises with variable-size contiguous allocation (first-fit, best-fit, segmentation) as processes are loaded and removed. In the worst case there could be a free block between every two processes. By the **50-percent rule**, for N allocated blocks about 0.5 N blocks are lost to fragmentation (one-third of memory unusable). **Remedies:** compaction (only with dynamic relocation), or non-contiguous allocation such as paging.

---

### 2021-Q2b  [5 marks]
> **Question (as printed):** "What is Translation Lookaside Buffer (TLB)? What is the Effective Access time for the situation with 95% hit ratio, TLB search time 20 ns and memory access time 125ns?"

**TLB:** a small, high-speed associative memory holding (page number → frame number) pairs, used to avoid the extra page-table access in memory; entries are loaded on a miss (see 2025-Q6a).

**Effective access time (single-level page table in memory).**
- Hit (0.95): 20 + 125 = **145 ns**.
- Miss (0.05): 20 + 125 (page table) + 125 (data) = **270 ns**.

EAT = 0.95 × 145 + 0.05 × 270 = 137.75 + 13.5 = **151.25 ns** (code-verified): a 21 % slowdown over 125 ns. (Ignoring the TLB search time as in the book's own simplified example: 0.95 × 125 + 0.05 × 250 = 131.25 ns.)

---

### 2021-Q1c  [3 marks]
> **Question (as printed):** "What is internal fragmentation?"

**Internal fragmentation** (§9.2.3) is **unused memory that is internal to an allocated partition or block**: the memory allocated to a process is slightly larger than what it requested, and the difference is wasted. Book example: a hole of 18,464 bytes and a process that requests 18,462 bytes; if allocated exactly, a 2-byte hole remains whose tracking overhead is larger than the hole, so the whole block is allocated and 2 bytes are wasted inside it. It occurs whenever memory is allocated in fixed-size units: fixed partitions, the last page of a process in paging (on average half a page), and the buddy system (rounding up to a power of 2).

---

### 2021-Q1b  [4 marks]
> **Question (as printed):** "What are the differences between Paging and Segmentation?"

| | **Paging** | **Segmentation** |
|---|---|---|
| View | Physical, invisible to the user | Logical (user's view): code, data, stack, library, array |
| Unit size | Fixed (power of 2, 4 KB to 1 GB) | Variable, set by the program structure |
| Logical address | (page number p, offset d); p = high m−n bits | (segment number s, offset d), a two-tuple |
| Mapping table | Page table: frame number per page | Segment table: base and limit per segment |
| Hardware check | Valid bit, protection bits per page | d < limit; valid bit; read/write/execute per segment; s < STLR |
| Fragmentation | No external; internal in the last page | No internal; **external fragmentation** (dynamic storage allocation) |
| Contiguity | Process physically non-contiguous | Each segment contiguous in memory |
| Sharing/protection | Per page, no logical meaning | Per segment, natural at logical-unit level |
| Who decides | OS/hardware | Programmer/compiler |

*Draw/refer:* segmentation hardware (segment table with limit/base, compare d < limit) and paging hardware (page table, frame f combined with d); both figures are embedded under 2025-Q2b.

---

## 2019

### 2019-Q3d  [4 marks]
> **Question (as printed):** "Give an example of Two-level paging. In what situation will it be required?"

**Example (§9.4.1).** A system with a **32-bit logical address space** and **4 KB pages** (2^12). The page number has 20 bits and the offset 12 bits. A flat page table would have 2^20 = 1,048,576 entries; with 4-byte entries that is **4 MB per process**, needing 1,024 contiguous pages: too big to allocate contiguously. So the **page table is itself paged**: the 20-bit page number is split into **p1 (10 bits)**, an index into the **outer page table**, and **p2 (10 bits)**, an index into a **page of the page table** (inner page table); **d (12 bits)** is the offset.

Logical address = | p1 (10) | p2 (10) | d (12) |. Each inner page table has 2^10 entries × 4 bytes = 4 KB = exactly one page, and so does the outer table. Worked address 0x00403ABC: p1 = 1, p2 = 3, d = 2,748. Translation: outer[p1] gives the frame of the inner table; inner[p2] gives the frame of the data page; the physical address is that frame with offset d (a forward-mapped page table; IA-32 uses this scheme with its page directory).

**When it is required.** When the page table is too large to be kept (contiguously) in memory: **large logical address spaces (2^32 up to 2^64)**, so that the page table can be scattered in page-sized pieces, and the inner tables for unused regions need not be allocated or can be swapped out. Most address spaces are sparsely used, so only the few inner tables actually used are present. Cost: more memory accesses for a TLB miss (one per level).

![ch8-main_memory p52 - two-level paging scheme: outer page table, page of page table, d](../images/ch8-main_memory_p52.png)

---

### 2019-Q3c  [4 marks]
> **Question (as printed):** "Do you think *degree of multiprogramming* is limited in Partitioned memory allocation (fixed sized partition and variable sized partition) strategy? Justify your answer."

**Yes, it is limited in both** (the book notes in §9.5 that memory limits the number of processes that can be in memory, and swapping is used to raise the degree of multiprogramming).
- **Fixed-size partitions:** each partition holds exactly one process, so the **number of partitions is a hard upper bound** on the degree of multiprogramming, however small the processes are; a small process still occupies a whole partition (internal fragmentation).
- **Variable-size partitions:** the number of processes is bounded by **physical memory size divided by the average process size**, since each process needs its *whole* image in a **contiguous** block. Holes also accumulate as **external fragmentation**: free memory that is sufficient in total but not contiguous cannot take another process (compaction needed).
- Contrast: paging and virtual memory remove both limits: non-contiguous frames, and only the working set of each process needs to be in memory, so many more processes can be resident (up to the point where thrashing starts). Standard swapping of whole processes is the only way partitioned systems can exceed memory capacity.

---

### 2019-Q3b  [4 marks]
> **Question (as printed):** "What is *external fragmentation*? When does it occur?"

**What:** the situation in which the **total free memory is enough to satisfy a request, but it is split into many small non-contiguous holes**, so no single hole is big enough (§9.2.3). Memory fragmentation of this kind can be so severe that a free block may sit between every two processes.

**When it occurs:** in **contiguous variable-size allocation**, i.e. variable partitions with **first-fit or best-fit** placement, and in segmentation: as processes are loaded and terminate, they leave holes of various sizes that are not adjacent and cannot be merged; the leftover pieces of split holes also become too small to use. The first-fit analysis gives the **50-percent rule**: about 0.5 N blocks are lost for N allocated blocks, i.e. one-third of memory may be unusable. It does **not** occur in paging. **Remedies:** compaction (needs dynamic relocation) or paging/non-contiguous allocation.

---

### 2019-Q3a  [4 marks]
> **Question (as printed):** "When are logical addresses and physical addresses same? When are they different?"

(§9.1.2 and §9.1.3.) A **logical address** is generated by the CPU; a **physical address** is the one loaded into the memory-address register and seen by the memory unit.
- **Same:** when addresses are bound at **compile time or load time**. At compile time absolute code is generated if the final location is known; at load time the loader binds relocatable addresses to absolute ones. Either way the address in the program *is* the physical address.
- **Different:** when binding is done at **execution (run) time**. The process can then be moved during execution and the logical (virtual) addresses differ from the physical addresses. The mapping is done by the hardware **memory-management unit (MMU)**. In the simplest scheme the base register is a **relocation register** whose value is added to every address the process generates: with the relocation register = 14000, logical address 346 maps to physical address 14346. The user program only ever sees logical addresses 0..max, and the logical address space is bound to a separate physical address space.

![ch8-main_memory p11 - dynamic relocation using a relocation register (logical 346 to physical 14346)](../images/ch8-main_memory_p11.png)

---

### 2019-Q1c  [3 marks]
> **Question (as printed):** "How does *Buddy System Allocator* work?"

(Same concept as 2025-Q5b; Silberschatz §10.8.1.) Memory is managed as one fixed-size segment of **physically contiguous pages** by a **power-of-2 allocator**. A request is rounded up to the next power of 2 (11 KB gets 16 KB). The allocator repeatedly **splits** a free block into two equal **buddies** until a block of the required size exists, then allocates it: for a 21 KB request on a 256 KB segment, 256 → two 128 KB (A_L, A_R) → A_L into two 64 KB (B_L, B_R) → B_L into two 32 KB (C_L, C_R); C_L is allocated. On release, a block whose **buddy is also free** is **coalesced** with it into the next larger block, repeatedly (C_L + C_R → B_L, B_L + B_R → A_L, …, up to the full 256 KB). Coalescing is fast, which is the advantage; the drawback is **internal fragmentation** from rounding (a 33 KB request takes 64 KB; up to nearly 50 % of a block can be wasted).

*Draw/refer:* the 256 KB → 128 → 64 → 32 KB splitting tree (embedded under 2025-Q5b), marking C_L as allocated.
