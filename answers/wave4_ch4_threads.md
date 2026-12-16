# Wave 4 – Chapter 4: Threads & Concurrency (6 questions, newest paper first)

Reference: Silberschatz 10th ed. §4.1 Overview (motivation, benefits), §4.3 Multithreading Models (many-to-one, one-to-one, many-to-many, two-level; Figures 4.6–4.10), §4.6.4 Thread-Local Storage. Slide deck: ch4-threads (9th-ed. Ch4 numbering; slide 5 single vs multithreaded process, slide 12 many-to-many, slide 14 two-level). No numericals in this chapter, so no verification script is needed.

Order: 2024 → 2023 → 2019 (inside a paper, the order is the order in which the IDs were assigned: higher question number first, as in the earlier wave files).

---

## 2024

### 2024-Q6B  [3 marks]
> **Question (as printed):** "What are the similarities and/or differences between *Many to many* multithreading model and *Two-level* multithreading model?"

**Background (§4.3).** User threads (managed by a thread library) must be mapped to kernel threads (managed by the OS). Both models below multiplex user threads over kernel threads; the two-level model is a variation of many-to-many (§4.3.3).

![ch4-threads p12 - many-to-many model (Figure 4.9): four user threads multiplexed onto three kernel threads](../images/ch4-threads_p12.png)

![ch4-threads p14 - two-level model: the same many-to-many bundle plus one user thread bound to its own kernel thread](../images/ch4-threads_p14.png)

**Similarities.**
- Both multiplex many user-level threads onto a smaller or equal number of kernel threads.
- Both let the developer create as many user threads as needed, and the kernel threads can run in parallel on a multiprocessor.
- When one thread makes a blocking system call, the kernel can schedule another kernel thread, so the whole process does not block.
- The number of kernel threads can be set per application or per machine.

**Difference.**

| | Many-to-many | Two-level |
|---|---|---|
| Mapping | Every user thread is multiplexed over the pool of kernel threads; none has a private kernel thread | Same pooled multiplexing **plus** a user thread may be **bound** to a specific kernel thread (one-to-one for that thread) |
| Flexibility | Scheduling of all threads is decided by the library/kernel mapping | An important or latency-critical thread (for example real-time or I/O-heavy) can be given a dedicated kernel thread while the rest share the pool |
| Cost | Fewer kernel threads in total | Each bound thread consumes one kernel thread, like the one-to-one model |
| Examples (slide 14) | – | IRIX, HP-UX, Tru64 UNIX, Solaris 8 and earlier |

Both are hard to implement; modern systems (Linux, Windows) mostly use one-to-one instead (§4.3.3).

*Draw/refer:* ch4-threads slide 12 (many-to-many: four user threads, three kernel threads) and slide 14 (same, plus a fifth user thread joined by a straight line to its own kernel thread).

---

### 2024-Q3B  [2 marks]
> **Question (as printed):** "Why is *thread* referred to as lightweight process?"

A thread is the basic unit of CPU utilisation: it has only its own thread ID, program counter, register set and stack. Everything else (code, data, open files, signals, address space and other OS resources) is **shared** with the other threads of the same process (§4.1). Because a thread owns so little:
- **Creation** needs no new address space or resource allocation, so it takes less time and memory than creating a process (§4.1.2, "Economy").
- **Context switch** between threads of one process is faster than between processes (no change of address space, no flushing of memory-management state).
- Termination and communication (through shared memory) are also cheap.

So it does the work of a process (an independent flow of execution that can be scheduled) with a fraction of the overhead, hence "lightweight process"; a normal process, which carries a whole address space and resource table, is the "heavyweight" one.

![ch4-threads p5 - single-threaded process (one set of registers and stack) versus multithreaded process (code, data and files shared; each thread has its own registers and stack)](../images/ch4-threads_p05.png)

*Draw/refer:* ch4-threads slide 5 (Figure 4.1): left = single-threaded process, right = multithreaded process with shared code, data, files and per-thread registers and stack.

---

## 2023

### 2023-Q4d  [2 marks]
> **Question (as printed):** "What information is local to thread?"

Each thread of a process has its own private copy of (§4.1, §4.6.4):
1. **Thread ID.**
2. **Program counter** (the next instruction to execute).
3. **Register set** (saved and restored when the thread is switched).
4. **Stack** (its own function-call frames, parameters and local variables).
5. **Thread-local storage (TLS)**: data that each thread needs its own copy of, for example a transaction identifier, visible across function calls (unlike plain local variables) and declared like static data but unique per thread (§4.6.4).

Also held per thread in the thread control block (slide 15, standard knowledge, not detailed in the book): thread state (running, ready, blocked) and scheduling information such as priority. A signal mask is also usually per thread.

Everything else (code, data/heap, open files, signal handlers, address space) is shared by all threads of the process.

*Draw/refer:* ch4-threads slide 5 (shared code/data/files; separate registers and stack per thread).

---

### 2023-Q3a  [4 marks]
> **Question (as printed):** "How does Many to Many multithreading model work? What are its advantages and disadvantages?"

**Working (§4.3.3).** The many-to-many model **multiplexes many user-level threads onto a smaller or equal number of kernel threads**. The number of kernel threads can be specific to an application or to a machine (an application may get more kernel threads on an eight-core system than on a four-core one). The thread library schedules user threads onto the available kernel threads; the kernel schedules those kernel threads onto the processors. If a user thread blocks in a system call, its kernel thread blocks but the kernel can run another kernel thread, which then runs other user threads.

*Draw/refer:* ch4-threads slide 12 (Figure 4.9): four user threads above, three kernel threads below, all user threads converging into the kernel-thread pool.

**Advantages.**
- The developer can create **as many user threads as needed** (unlike one-to-one, where each user thread costs a kernel thread).
- The corresponding kernel threads can run **in parallel on a multiprocessor** (unlike many-to-one).
- When a thread makes a **blocking system call, the kernel can schedule another thread** for execution, so the process as a whole does not block.
- It is the most flexible of the models (the OS can create a sufficient number of kernel threads, slide 11).

**Disadvantages.**
- It is **difficult to implement in practice** (coordination between the user-level scheduler and the kernel scheduler).
- With many cores becoming standard, limiting the number of kernel threads has become less important, so **most operating systems now use the one-to-one model** (§4.3.3).

---

## 2019

### 2019-Q6f  [4 marks]
> **Question (as printed):** "Compare between *process* and *thread*."

A **process** is a program in execution with its own address space and resources; a **thread** is a basic unit of CPU utilisation inside a process (thread ID, program counter, registers, stack) that shares the process's code, data and resources (§4.1).

| Point | Process | Thread |
|---|---|---|
| Definition | Program in execution; unit of resource ownership | Unit of CPU scheduling within a process ("lightweight process") |
| Address space and resources | Own address space, open files, etc. | Shares code, data, files and address space with the other threads of its process; owns only registers, stack, PC, ID |
| Creation / termination | Costly in time and memory | Cheaper and faster (§4.1.2, Economy) |
| Context switch | Slower (memory map, resources and PCB are switched) | Faster, especially between threads of the same process |
| Communication | Needs IPC: shared memory or message passing, set up explicitly by the programmer | Communicate through shared data by default, with no kernel help (needs synchronisation) |
| Isolation | A fault in one process does not directly damage another | One faulty thread can corrupt or crash the whole process, since memory is shared |
| Control block | PCB | Thread control block (TCB), smaller |
| Parallelism | One process on one core at a time (if single-threaded) | Threads of one process can run in parallel on different cores (§4.1.2, Scalability) |

Typical example: a web server using one process with many threads, one per request, instead of one process per request (§4.1.1).

*Draw/refer:* ch4-threads slide 5 (single-threaded vs multithreaded process, Figure 4.1).

---

### 2019-Q6e  [4 marks]
> **Question (as printed):** "Discuss briefly any one multithreading model."

**Many-to-many model** (Silberschatz 10e, §4.3.3).

**Why models exist.** Threads can be user threads (managed by a thread library above the kernel) or kernel threads (managed by the OS). A model fixes the relationship between them (Figure 4.6). The three standard models are many-to-one, one-to-one and many-to-many.

**Definition.** The many-to-many model multiplexes many user-level threads onto a smaller or equal number of kernel threads. The number of kernel threads can depend on the application or the machine (more cores, more kernel threads).

**Working.** The thread library creates any number of user threads and maps them dynamically onto the kernel threads of the process. The kernel schedules the kernel threads onto processors. When a user thread blocks in a system call, only its kernel thread blocks; the kernel runs another kernel thread, so the other user threads continue.

*Draw/refer:* ch4-threads slide 12 (Figure 4.9): several user threads (wavy lines) above, converging on fewer kernel threads (circles marked k) below.

**Advantages.**
- Unlimited number of user threads can be created.
- Kernel threads run in parallel on a multiprocessor.
- A blocking system call does not block the whole process.

**Disadvantages.**
- Hard to implement (two levels of scheduling must cooperate).
- Since more cores have made the limit on kernel threads less important, most modern operating systems (Linux, Windows) use the simpler one-to-one model.

**Variation.** The two-level model additionally lets a user thread be bound to one kernel thread (slide 13/14).

**Comparison with the other two models (for context).** Many-to-one: all user threads on one kernel thread; efficient, but one blocking call blocks the whole process and there is no multicore parallelism. One-to-one: each user thread has its own kernel thread; more concurrency and parallelism, but creating a thread costs a kernel thread, so the number is limited (§4.3.1, §4.3.2).
