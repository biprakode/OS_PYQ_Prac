#!/usr/bin/env python3
"""Deterministically regenerate progress.md from the atomic PYQ table below.

Chapter tags follow Silberschatz 10th ed. (the project .txt):
 C1 Intro | C2 OS Structures | C3 Processes | C4 Threads | C5 CPU Scheduling
 C6 Sync Tools | C7 Sync Examples | C8 Deadlocks | C9 Main Memory | C10 Virtual Memory
 C11 Mass Storage | C14 FS Implementation (alloc / free space) | C16 Security
 C17 Protection | U Unix case study (inode, FS layout, kernel)
Wave 1 = C1, C2, C3, C5.  Edit STATUS below as questions are solved.
"""
import collections, pathlib, sys

CH_NAME = {
    "C1": "Ch1 Introduction", "C2": "Ch2 OS Structures", "C3": "Ch3 Processes",
    "C4": "Ch4 Threads", "C5": "Ch5 CPU Scheduling", "C6": "Ch6 Sync Tools",
    "C7": "Ch7 Sync Examples", "C8": "Ch8 Deadlocks", "C9": "Ch9 Main Memory",
    "C10": "Ch10 Virtual Memory", "C11": "Ch11 Mass Storage",
    "C14": "Ch14 File-System Implementation", "C16": "Ch16 Security",
    "C17": "Ch17 Protection", "U": "Unix case study",
}
WAVE1 = {"C1", "C2", "C3", "C5"}
WAVE2 = {"C6", "C7", "C8"}
WAVE3 = {"C9", "C10"}
WAVE4 = {"C4", "C11", "C14", "C16", "C17", "U"}

# (id, short description, marks as printed or "-", chapter)
Q = [
# ---------------- 2019 ----------------
("2019-Q1a", "FIFO vs LRU, 4 frames, string 5,6,7,8,9,5,6,7,1,2,5,6,7,1,2,8,9,1,2,5; hit ratio, contents, comment", "10+3", "C10"),
("2019-Q1b", "Thrashing: what, which situation, effect", "2+2+2", "C10"),
("2019-Q1c", "Buddy System Allocator", "3", "C9"),
("2019-Q2a", "FIFO hit ratio, 3 vs 4 frames, string 3,2,1,0,3,2,4,3,2,1,0,4,2,3,2,1,0,4", "10+3", "C10"),
("2019-Q2b", "Locality model; Working-Set Model", "3+6", "C10"),
("2019-Q3a", "When are logical and physical addresses same / different", "4", "C9"),
("2019-Q3b", "External fragmentation: what, when", "4", "C9"),
("2019-Q3c", "Is degree of multiprogramming limited in partitioned allocation", "4", "C9"),
("2019-Q3d", "Example of two-level paging; when required", "4", "C9"),
("2019-Q4a", "Mutex code, 9 normal processes + P10 with V first: max in critical section", "4", "C6"),
("2019-Q4b", "SRTN vs FCFS waiting times (A0/7,B3/3,C5/4,D7/5); comparative analysis", "8+3", "C5"),
("2019-Q4c", "Process-abort parameters in deadlock recovery", "3", "C8"),
("2019-Q5a", "Multilevel Feedback Queue; aging", "3+2", "C5"),
("2019-Q5b", "SJN turnaround times (A0/5,B3/5,C5/4,D7/5); disadvantages", "4+2", "C5"),
("2019-Q5c", "Unsafe state, 18 units: which necessary condition to prevent; problems", "4", "C8"),
("2019-Q5d", "Three binary semaphores s0=1,s1=0,s2=0: how many times P0 prints 'hi'", "3", "C7"),
("2019-Q6a", "Race condition with example", "4", "C6"),
("2019-Q6b", "Contents of Process Control Block", "4", "C3"),
("2019-Q6c", "Necessary conditions for deadlock", "4", "C8"),
("2019-Q6d", "Requirements for critical-section solution", "4", "C6"),
("2019-Q6e", "One multithreading model", "4", "C4"),
("2019-Q6f", "Process vs thread", "4", "C4"),
("2019-Q7a", "Linked file allocation: merits and demerits", "6", "C14"),
("2019-Q7b", "Seek time", "2", "C11"),
("2019-Q7c", "SSTF and C-SCAN total seek time (151,223,128,109,238,142,243; arm 117); compare", "8+4", "C11"),
("2019-Q8a", "Contiguous allocation: working, pros, cons", "6", "C14"),
("2019-Q8b", "Grouping vs Counting free-space management", "6", "C14"),
("2019-Q8d", "SCAN total seek time (same requests); disadvantages of SCAN (printed as part d)", "4+2", "C11"),
("2019-Q8c", "Rotational latency (printed as part c, after d)", "2", "C11"),
("2019-Q9a", "Is user interface an essential component of OS", "5", "C1"),
("2019-Q9b-i", "Different threats", "3", "C16"),
("2019-Q9b-ii", "Public key encryption", "3", "C16"),
("2019-Q9b-iii", "Construct capability list from <Domain,Object,rights> triples", "4", "C17"),
("2019-Q9c", "Contents of disk inode in Unix", "5", "U"),
("2019-Q10a-i", "Resources of a computer system", "5", "C1"),
("2019-Q10a-ii", "System call", "5", "C2"),
("2019-Q10b-i", "Symmetric key encryption", "3", "C16"),
("2019-Q10b-ii", "Access Matrix contents; how implemented", "2+5", "C17"),
("2019-Q10c", "File system layout in Unix", "5", "U"),
# ---------------- 2021 ----------------
("2021-Q1a", "FIFO vs LRU, 4 frames, 25,36,17,78,89,...; hit ratio, final contents, comment", "15", "C10"),
("2021-Q1b", "Paging vs Segmentation", "4", "C9"),
("2021-Q1c", "Internal fragmentation", "3", "C9"),
("2021-Q2a", "FIFO hit ratio with 5 and 6 frames; comment", "15", "C10"),
("2021-Q2b", "TLB; EAT with 95% hit, 20 ns TLB, 125 ns memory", "5", "C9"),
("2021-Q2c", "External fragmentation", "3", "C9"),
("2021-Q3a", "Necessary and sufficient deadlock conditions; prevent hold-and-wait; problems", "6+4+3", "C8"),
("2021-Q3b", "SRTN and RR(q=4) waiting times (A0/12,B2/8,C6/18,D10/10); compare; shortcomings", "8+4", "C5"),
("2021-Q3c", "Race condition with example", "5", "C6"),
("2021-Q4a", "SJF/SJN turnaround, Gantt chart; disadvantages", "4+2+2", "C5"),
("2021-Q4b-i", "Further (remaining) requirement of each process, 4 resources/5 processes", "4", "C8"),
("2021-Q4b-ii", "Safe state? show algorithm; safe sequence", "12", "C8"),
("2021-Q4b-iii", "P3 requests 2 more R2 and 2 more R3: grantable?", "6", "C8"),
("2021-Q5a", "Indexed file allocation: working, demerits", "8", "C14"),
("2021-Q5b", "SCAN and C-SCAN seek times (2.5 ms/cyl, fly-back 1.5 ms/cyl, arm at 17); compare", "8+4", "C11"),
("2021-Q6a", "Linked file allocation: working", "6", "C14"),
("2021-Q6b", "Bit vector / bit map free-space management; disadvantages", "4", "C14"),
("2021-Q6c", "FCFS seek time (2 ms/cyl, arm at 11); disadvantages of FCFS", "6+4", "C11"),
("2021-Q7a", "Describe the working of an operating system", "5", "C1"),
("2021-Q7b-i", "Access-matrix implementation methods; describe one", "3+4", "C17"),
("2021-Q7b-ii", "Symmetric key encryption", "3", "C16"),
("2021-Q7c", "Segmentation with paging in Intel architecture", "5", "C9"),
("2021-Q8a", "Resources of a computer system", "5", "C1"),
("2021-Q8b-i", "What does Access Matrix contain", "3", "C17"),
("2021-Q8b-ii", "Asymmetric key encryption with example", "7", "C16"),
("2021-Q8c", "How a process is created and represented in Linux", "5", "C3"),
# ---------------- 2022 (MCQ paper) ----------------
("2022-Q1", "MCQ: important functions of OS (scheduling/deadlock detection/security)", "1", "C1"),
("2022-Q2", "MCQ: What is GUI", "1", "C1"),
("2022-Q3", "MCQ: Bootstrap program", "1", "C2"),
("2022-Q4", "MCQ: Kernel may be monolithic/micro/nano", "1", "C2"),
("2022-Q5", "MCQ: all processes I/O bound -> ready queue and short-term scheduler", "2", "C3"),
("2022-Q6", "MCQ: throughput is low when", "2", "C5"),
("2022-Q7", "MCQ: FCFS waiting time of P2 and P4", "2", "C5"),
("2022-Q8", "MCQ: FCFS waiting time of P3 and P4", "2", "C5"),
("2022-Q9", "MCQ: RR(q=4) which process has highest waiting time", "2", "C5"),
("2022-Q10", "MCQ: RR(q=4) which process has least waiting time", "2", "C5"),
("2022-Q11", "MCQ: RR(q=4) waiting time of P3 and P4", "2", "C5"),
("2022-Q12", "MCQ: RR(q=4) waiting time of P1 and P4", "2", "C5"),
("2022-Q13", "MCQ: signal(semex) before CS, wait after", "2", "C6"),
("2022-Q14", "MCQ: wait(semex) twice around CS", "2", "C6"),
("2022-Q15", "MCQ: solution to external fragmentation", "2", "C9"),
("2022-Q16", "MCQ: internal fragmentation occurs in", "2", "C9"),
("2022-Q17", "MCQ: FIFO hits, 5 frames", "2", "C10"),
("2022-Q18", "MCQ: LRU hits, 5 frames", "2", "C10"),
("2022-Q19", "MCQ: FIFO hits, 4 frames", "2", "C10"),
("2022-Q20", "MCQ: LRU hits, 4 frames", "2", "C10"),
("2022-Q21", "Demand paged segmentation vs demand paging: which is beneficial", "2", "C10"),
("2022-Q22", "Temporal vs spatial locality", "2", "C10"),
("2022-Q23", "Does inverted page table help", "2", "C9"),
("2022-Q24", "Fragmentation type in buddy allocation and how", "2", "C9"),
("2022-Q25", "MCQ: SSTF power dissipation (20 mW/100 cyl, 15 mW/reversal)", "2", "C11"),
("2022-Q26", "MCQ: SSTF service time, 10 requests, arm at cyl 50", "2", "C11"),
("2022-Q27", "MCQ: FCFS head moves and direction changes", "2", "C11"),
("2022-Q28", "MCQ: SCAN head moves and direction changes", "2", "C11"),
("2022-Q29", "Grouping vs counting free-space technique", "2", "C14"),
("2022-Q30", "Seek time; rotational latency", "2", "C11"),
("2022-Q31", "Linked disk space allocation", "2", "C14"),
("2022-Q32", "Disadvantages of indexed allocation", "2", "C14"),
("2022-Q33", "Characteristics of capability list", "2", "C17"),
("2022-Q34", "Combination of access list and capability list", "2", "C17"),
("2022-Q35", "How a switch between domains occurs", "2", "C17"),
("2022-Q36", "What is an inode", "2", "U"),
("2022-Q37", "Context switch vs mode switch", "2", "C3"),
# ---------------- 2023 ----------------
("2023-Q1A", "OS as resource allocator; is user interface integral part of OS", "3+2", "C1"),
("2023-Q1B-i", "MCQ: S1/S2 busy-wait protocol: mutual exclusion / progress", "4", "C6"),
("2023-Q1B-ii", "Which condition causes Run -> Ready transition", "1", "C3"),
("2023-Q1C-i", "Virtual memory: larger secondary memory or illusion", "1", "C10"),
("2023-Q1C-ii", "Parameters of page-fault service time", "2", "C10"),
("2023-Q1C-iii", "Probable causes of thrashing", "2", "C10"),
("2023-Q1D", "MCQ: FCFS number of direction changes", "4", "C11"),
("2023-Q1E", "Why private key can't be derived from public key and product of two primes", "3", "C16"),
("2023-Q1F", "In-core vs disk inode extra info; Superblock", "3", "U"),
("2023-Q2A-i", "SRTN waiting/turnaround, five processes P0..P4, Gantt, assumptions", "6", "C5"),
("2023-Q2A-ii", "Implementation difficulties of SRTN", "2", "C5"),
("2023-Q2B", "Deadlocked? safe sequence (Allocation/Max matrices)", "5", "C8"),
("2023-Q3a", "Many-to-Many multithreading model: advantages, disadvantages", "4", "C4"),
("2023-Q3b", "Counting semaphore init 10, 6 P and 4 V: value", "2", "C6"),
("2023-Q3c", "Race condition with suitable example", "3", "C6"),
("2023-Q3d", "Avoid deadlock by denying 'no pre-emption'", "3", "C8"),
("2023-Q4a", "Meaning of counting semaphore value N; example use", "4", "C6"),
("2023-Q4b", "Distinct values of shared B after P1/P2 concurrent", "3", "C6"),
("2023-Q4c", "Conditions for critical-section solution", "3", "C6"),
("2023-Q4d", "Information local to a thread", "2", "C4"),
("2023-Q5A", "FIFO page transfers 3 vs 4 frames (Belady); comment", "5", "C10"),
("2023-Q5B", "Valid-invalid bit = invalid: meaning, actions, EAT", "3", "C10"),
("2023-Q6a", "Best-fit over 6 partitions / 4 processes", "3", "C9"),
("2023-Q6b", "Segmentation combined with paging; virtual address components", "4", "C9"),
("2023-Q6c", "TLB; EAT at 97% hit, 15 ns, 100 ns", "3+2", "C9"),
("2023-Q7a", "First-fit over 6 partitions / 4 processes", "4", "C9"),
("2023-Q7b", "External vs internal fragmentation", "3", "C9"),
("2023-Q7c", "TLB; EAT at 90% hit, 18 ns, 115 ns", "3+2", "C9"),
("2023-Q8a", "Rotational latency and its effect on performance", "4", "C11"),
("2023-Q8b", "Seek time; does it affect performance", "4", "C11"),
("2023-Q8c", "Requests concentrated at one end: which scheduling", "4", "C11"),
("2023-Q8d", "Requests scattered: which scheduling", "4", "C11"),
("2023-Q8e", "Allocation technique causing external fragmentation", "4", "C14"),
("2023-Q8f", "Allocation technique alleviating external fragmentation", "4", "C14"),
("2023-Q8g", "Free-space management techniques; explain one", "4", "C14"),
("2023-Q9a", "Access Matrix contents; disadvantages of access list", "-", "C17"),
("2023-Q9b", "Characteristics of capability list", "-", "C17"),
("2023-Q9c", "Symmetric vs asymmetric cryptosystem", "-", "C16"),
("2023-Q10a-i", "Drawbacks of monolithic kernel", "-", "C2"),
("2023-Q10a-ii", "Maximum size of a file in Unix", "-", "U"),
("2023-Q10b-i", "How a microkernel works", "-", "C2"),
("2023-Q10b-ii", "File system organisation in Unix", "-", "U"),
# ---------------- 2024 ----------------
("2024-Q1A-i", "How to map the operating system onto a computer system", "5", "C1"),
("2024-Q1A-ii", "Microkernel vs monolithic kernel", "5", "C2"),
("2024-Q1B-i", "Why busy waiting is 'busy'", "5", "C6"),
("2024-Q1B-ii", "When does a page fault occur", "5", "C10"),
("2024-Q1C", "FCFS: number of direction changes (6 requests, cyl 32)", "5", "C11"),
("2024-Q1D", "Construct capability list from triples", "5", "C17"),
("2024-Q1E", "Unix file system organisation; inode and its contents", "10", "U"),
("2024-Q2A", "Requirements for critical-section solution", "4", "C6"),
("2024-Q2B", "Contents of PCB", "2", "C3"),
("2024-Q2C", "SCAN working; compare with C-SCAN", "4", "C11"),
("2024-Q2D", "Free-space technique suited to contiguous allocation", "5", "C14"),
("2024-Q3A-i", "SJF waiting/turnaround, Gantt (P0 0/6,P1 2/4,P2 5/7,P3 8/4)", "4", "C5"),
("2024-Q3A-ii", "Implementation difficulties with SJF", "2", "C5"),
("2024-Q3B", "Why thread is a lightweight process", "2", "C4"),
("2024-Q3C", "Compaction", "2", "C9"),
("2024-Q3D", "Why monitors when semaphores solve some problems", "2", "C7"),
("2024-Q3E", "Problems of contiguous allocation; how linked allocation handles", "1+2", "C14"),
("2024-Q4A-i", "FCFS waiting/turnaround, Gantt (same table)", "4", "C5"),
("2024-Q4A-ii", "Problems with FCFS scheduling", "2", "C5"),
("2024-Q4B", "Prevent deadlock by denying hold-and-wait; problems", "3", "C8"),
("2024-Q4C", "Blocks needed: linked vs indexed allocation", "2", "C14"),
("2024-Q4D", "Sharing in segmentation vs paging", "2+2", "C9"),
("2024-Q5A", "LRU page faults 3 vs 4 frames (string 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1)", "3+3+2", "C10"),
("2024-Q5B", "Thrashing causes; locality of reference and working-set model", "2+3", "C10"),
("2024-Q5C", "Inverted page table: implementation, advantage, disadvantage", "4", "C9"),
("2024-Q5D", "Banker's: can P2's request be granted", "8", "C8"),
("2024-Q5E", "SSTF and C-SCAN seek times (1.5 ms/cyl, fly-back 0.5 ms/cyl); compare", "5", "C11"),
("2024-Q6A", "FIFO page faults 3 vs 4 frames (1 2 3 4 2 1 5 6 2 1 2 3 7 6 3 2 1 2 3 6)", "3+3+2", "C10"),
("2024-Q6B", "Many-to-many vs two-level threading model", "3", "C4"),
("2024-Q6C", "Slab allocation of kernel memory", "3", "C9"),
("2024-Q6D", "Logical address in paged segmentation", "3", "C9"),
("2024-Q6E", "Banker's: can P3's request be granted", "8", "C8"),
("2024-Q6F", "FCFS and LOOK seek times (2 ms/cyl); compare", "5", "C11"),
("2024-Q7A", "Access Matrix; its implementations", "5", "C17"),
("2024-Q7B", "Domain; what a capability list specifies", "5", "C17"),
("2024-Q7C", "Symmetric vs asymmetric key cryptosystem", "5", "C16"),
("2024-Q7D", "Access control; Access Control List", "5", "C17"),
# ---------------- 2025 ----------------
("2025-Q1a", "Necessary conditions for deadlock; one prevention technique and its disadvantages", "4+4", "C8"),
("2025-Q1b", "Disk requests concentrated in the middle: which scheduling", "3", "C11"),
("2025-Q1c", "Advantages/disadvantages of very small RR time slice", "3", "C5"),
("2025-Q1d", "Two types of fragmentation: occurrence and management", "3", "C9"),
("2025-Q1e", "Fixed equal-size vs fixed variable-size partitions", "3", "C9"),
("2025-Q2a", "Challenges of SJF and of SRTN", "3*2", "C5"),
("2025-Q2b", "Segmentation vs paging (idea); logical address interpretation", "2*2", "C9"),
("2025-Q2c", "Free-space techniques; explain one", "5", "C14"),
("2025-Q3a", "Advantages/disadvantages of FCFS and of SRTN", "3*2", "C5"),
("2025-Q3b", "Two problems of contiguous allocation fixed by linked allocation", "2*2", "C14"),
("2025-Q3c", "Segmentation combined with paging; information kept; virtual address", "5", "C9"),
("2025-Q4a", "FCFS and SRTN waiting/turnaround + Gantt (P0..P4 0/5,2/4,4/6,7/3,8/4)", "3*2", "C5"),
("2025-Q4b", "Totals, further need, deadlocked?, safe sequence via Banker's", "2+1+1+5", "C8"),
("2025-Q4c", "LRU page transfers, 4 frames, string A1 B2 C3 D4 ...; implementing LRU", "3+3", "C10"),
("2025-Q4d", "SSTF service time, 10 requests, arm at cyl 50, 1 ms/cyl", "4", "C11"),
("2025-Q5a", "Lamport's bakery: CS conditions; are they met", "5", "C6"),
("2025-Q5b", "Buddy System memory allocator", "3", "C9"),
("2025-Q5c", "Effective Access Time in demand paging", "2", "C10"),
("2025-Q6a", "TLB and how it is used", "3", "C9"),
("2025-Q6b", "Valid/invalid bit and dirty bit: meaning and which table", "2", "C10"),
("2025-Q6c", "Wait/Signal without busy waiting; why binary semaphore init 1", "5", "C6"),
("2025-Q7a", "Access Matrix and its contents", "5", "C17"),
("2025-Q7b", "Why capability lists are so called; contents", "5", "C17"),
("2025-Q7c", "Public/asymmetric vs symmetric cryptography", "5", "C16"),
("2025-Q7d", "Contents of Access Control List", "5", "C17"),
("2025-Q7e", "Limitation of symmetric key; can private key be derived from public", "5", "C16"),
("2025-Q8a", "Problems with monolithic kernel", "5", "C2"),
("2025-Q8b", "Problems with microkernel", "5", "C2"),
("2025-Q9a", "Types of inodes in Unix and contents", "10", "U"),
("2025-Q9b", "Unix kernel block diagram and subsystems", "10", "U"),
("2026-Q1a", "Monolithic kernel vs microkernel; one example each", "5", "C2"),
("2026-Q1b", "Dual modes of OS operation; importance of the user interface", "5", "C1"),
("2026-Q2a", "Safety algorithm and justified allocation; can mutual exclusion always be eliminated", "5", "C8"),
("2026-Q2b", "Conditions for a solution to the critical section problem", "4", "C6"),
("2026-Q2c", "Seek time; cylinder vs track", "4", "C11"),
("2026-Q2d", "Segmentation combined with paging; why; virtual address components", "7", "C9"),
("2026-Q2e", "Drawbacks of Shortest Job Next", "2", "C5"),
("2026-Q2f", "Counting free-space management", "3", "C14"),
("2026-Q3a", "Disk scheduling performance vs spread of requests; example", "4", "C11"),
("2026-Q3b", "Priority inversion and how to handle it", "3", "C6"),
("2026-Q3c", "Why Belady's anomaly can occur in FIFO", "3", "C10"),
("2026-Q4a", "File allocation method vs disk scheduling performance; example", "4", "C14"),
("2026-Q4b", "Deadlock vs starvation", "3", "C8"),
("2026-Q4c", "Why Belady's anomaly does not occur in LRU", "3", "C10"),
("2026-Q5a", "Semaphore: 20 P and 12 V, largest initial value that still blocks", "5", "C6"),
("2026-Q5b", "Priority scheduling: WT, TAT, Gantt chart (6 processes)", "5", "C5"),
("2026-Q5c", "Worst fit on six holes with four processes", "5", "C9"),
("2026-Q5d", "Number of frames: 2^30 B memory, 4 KB pages, 32-bit PTE", "5", "C9"),
("2026-Q5e", "Peterson's algorithm: predicate C", "5", "C6"),
("2026-Q6a", "LRU with 4 frames on 1,2,3,4,1,2,5,1,2,3,4,5", "5", "C10"),
("2026-Q6b", "SSTF time, 12 requests, head at 42 moving to 43", "5", "C11"),
("2026-Q7a", "LRU with 3 frames on 1,2,3,4,1,2,5,1,2,3,4,5", "5", "C10"),
("2026-Q7b", "FCFS time, 12 requests, head at 42 moving to 43", "5", "C11"),
("2026-Q8a", "Access control list vs global table", "5", "C17"),
("2026-Q8b", "Why capability lists are more secure", "5", "C17"),
("2026-Q8c", "What information the access matrix stores and how", "5", "C17"),
("2026-Q8d", "Can the private key be derived from the public key", "5", "C16"),
("2026-Q8e", "Number of symmetric keys for N hosts", "5", "C16"),
("2026-Q8f", "Principle of least privilege; domain", "5", "C17"),
("2026-Q9a", "Context switch vs mode switch; what happens after fork", "5", "C3"),
("2026-Q9b", "Open file table contents; disk inode contents in Unix", "5", "U"),
("2026-Q9c", "Structure of the Unix file system and its contents", "5", "U"),
("2026-Q9d", "task_struct in Linux and its contents", "5", "C3"),
]

# Fill in as questions get solved: id -> ("W1", "answers/wave1.md")
STATUS = {}
status_file = pathlib.Path(__file__).with_name("status.txt")
if status_file.exists():
    for line in status_file.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            qid, where = line.split(None, 1)
            STATUS[qid] = where

ids = [q[0] for q in Q]
assert len(ids) == len(set(ids)), "duplicate IDs"
unknown = set(STATUS) - set(ids)
assert not unknown, f"status refers to unknown ids: {unknown}"

by_ch = collections.defaultdict(list)
for q in Q:
    by_ch[q[3]].append(q)

order = ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "C8", "C9", "C10", "C11", "C14", "C16", "C17", "U"]
out = []
done = len(STATUS)
out.append("# OS Revision Progress\n")
out.append("Paper: CSE/T/313A Operating Systems, 3rd yr 1st sem (Jadavpur). Source papers: 2019, 2021, 2022, 2023, 2024, 2025, 2026 (saved verbatim in `pyqs/`).\n")
out.append(f"**Solved: {done} / {len(Q)} atomic questions.** Tick = reference answer written. Wave 1 = Ch 1, 2, 3, 5. Wave 2 = Ch 6, 7, 8. Wave 3 = Ch 9, 10. Wave 4 = Ch 4, 11, 14, 16, 17 and the Unix case study. The 2026 paper (33 parts) is answered separately in one file, answers/2026.md, and tagged here by chapter.\n")
out.append("## Dashboard\n")
out.append("| Chapter | Wave | Questions | Solved |")
out.append("|---|---|---|---|")
for c in order:
    n = len(by_ch[c]); s = sum(1 for q in by_ch[c] if q[0] in STATUS)
    out.append(f"| {CH_NAME[c]} | {'W1' if c in WAVE1 else ('W2' if c in WAVE2 else ('W3' if c in WAVE3 else ('W4' if c in WAVE4 else '-')))} | {n} | {s} |")
out.append(f"| **Total** | | **{len(Q)}** | **{done}** |\n")
out.append("Per paper: " + ", ".join(f"{y}: {sum(1 for q in Q if q[0].startswith(y))}" for y in ["2019","2021","2022","2023","2024","2025","2026"]) + "\n")
out.append("Every ID gets its own complete answer, even when the same topic repeats across years (repeats are a strong signal of exam importance). IDs follow the paper's own part labels.\n")
for c in order:
    out.append(f"## {CH_NAME[c]}" + ("  (WAVE 1)" if c in WAVE1 else ("  (WAVE 2)" if c in WAVE2 else ("  (WAVE 3)" if c in WAVE3 else ("  (WAVE 4)" if c in WAVE4 else "")))))
    out.append("| Done | ID | Question | Marks | Answer in |")
    out.append("|---|---|---|---|---|")
    for qid, desc, marks, _ in by_ch[c]:
        tick = "[x]" if qid in STATUS else "[ ]"
        out.append(f"| {tick} | {qid} | {desc} | {marks} | {STATUS.get(qid, '')} |")
    out.append("")
pathlib.Path(__file__).resolve().parent.parent.joinpath("progress.md").write_text("\n".join(out))
print(f"progress.md written: {len(Q)} questions, {done} solved")
for c in order:
    print(c, len(by_ch[c]))
