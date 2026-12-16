# Wave 1 – Chapter 3: Processes (6 questions)

Reference: Silberschatz 10th ed. §3.1 Process concept (state, PCB), §3.2 Process scheduling (queues, context switch), §3.3 Operations on processes (creation). Slides: ch3-processes (47 pp.).

---

### 2019-Q6b  [4 marks; Q6 "answer any three"]
> **Question (as printed):** "What does Process Control Block (PCB) contain?"

**Definition.** Each process is represented in the OS by a *process control block* (also called a task control block). It is the repository of all the data needed to start or restart the process, plus some accounting data (§3.1.3).

**Contents (Fig 3.3)**
1. **Process state:** new, ready, running, waiting, terminated.
2. **Process number (pid).**
3. **Program counter:** address of the next instruction to execute.
4. **CPU registers:** accumulators, index registers, stack pointers, general-purpose registers, condition codes; saved together with the PC on an interrupt so the process can resume correctly.
5. **CPU-scheduling information:** priority, pointers to scheduling queues, other scheduling parameters.
6. **Memory-management information:** base and limit registers, page tables or segment tables.
7. **Accounting information:** CPU time used, real time, time limits, account and job numbers.
8. **I/O status information:** I/O devices allocated, list of open files.

**Use.** The PCB is what the kernel saves and reloads in a context switch. With threads, the PCB is extended to hold per-thread information. In Linux the PCB is the C structure `task_struct`.

**Draw:** Fig 3.3 (a box listing the fields). Slide ch3-processes p7; p8 shows PCBs in a context switch.

**Slide images (from the project slides):**

![ch3-processes p7](../images/ch3-processes_p07.png)

![ch3-processes p8](../images/ch3-processes_p08.png)

---
### 2021-Q8c  [5 marks]
> **Question (as printed, part c):** "How is a process created and represented in Linux?"

**Representation.** A Linux process (the kernel prefers the word *task*) is represented by the C structure `task_struct` (in `<include/linux/sched.h>`), which acts as its PCB. Its fields include:
- `long state` (state of the process)
- `struct sched_entity se` (scheduling information)
- `struct task_struct *parent` and `struct list_head children` (process tree)
- `struct files_struct *files` (open files)
- `struct mm_struct *mm` (address space)

All active processes are kept in a doubly linked list of `task_struct`s, and the kernel keeps a pointer `current` to the process now executing (§3.1.3 box).

**Creation (§3.3.1).**
1. A process is identified by a unique integer **pid**. The first user process, `systemd` (pid 1; `init` on older systems), is the root of the process tree and creates the service processes (e.g. `sshd`, `logind`), which create login shells and so on. This forms a tree (Fig 3.7).
2. A parent creates a child with the **`fork()`** system call. The child gets a copy of the parent's address space. Both continue after the `fork()`; it returns **0 in the child**, the **child's pid in the parent**, and a negative value on failure.
3. Usually the child then calls **`exec()`** to replace its memory image with a new program.
4. The parent either continues concurrently or calls **`wait()`** until the child terminates. A child ends with `exit()`, and its resources are reclaimed.
5. The child may get resources directly from the OS or share a subset of the parent's, which stops a runaway parent from overloading the system.

```c
pid = fork();
if (pid < 0)  { /* error */ }
else if (pid == 0) execlp("/bin/ls","ls",NULL);   /* child */
else wait(NULL);                                   /* parent */
```

**Draw:** Fig 3.7 (tree of processes: systemd → logind/sshd → bash → ps, vim), and Fig 3.9 (fork then exec/wait). Slides ch3-processes p9 (task_struct), p17 (tree of processes), p18–19 (creation and forking program).

**Slide images (from the project slides):**

![ch3-processes p9](../images/ch3-processes_p09.png)

![ch3-processes p17](../images/ch3-processes_p17.png)

![ch3-processes p18](../images/ch3-processes_p18.png)

![ch3-processes p19](../images/ch3-processes_p19.png)

---
### 2022-Q5  [2 marks, MCQ]
> **Question (as printed):** "If all processes are I/O bound, there may be _____ jobs in ready queue, and the Short term Scheduler will have ______ to do.  a) less, less  b) many, less  c) many, much  d) less, much"

**Answer: (a) less, less.**
An I/O-bound process spends more time doing I/O than computing and has many short CPU bursts. After each short burst it blocks and goes to an I/O wait queue. So if all processes are I/O bound, most sit in device queues, the ready queue is almost always empty, and the short-term (CPU) scheduler has little to do.
Contrast: with all CPU-bound processes the ready queue is full and the I/O devices sit idle; a good mix is the long-term scheduler's job.
**Slides:** ch3-processes p13 (schedulers; I/O-bound vs CPU-bound), p11–12 (queues and queueing diagram). **Fig 3.5.**

**Slide images (from the project slides):**

![ch3-processes p13](../images/ch3-processes_p13.png)

![ch3-processes p11](../images/ch3-processes_p11.png)

![ch3-processes p12](../images/ch3-processes_p12.png)

---
### 2022-Q37  [2 marks]
> **Question (as printed):** "What is the difference between context switch and mode switch?"

**Answer.**

| Point | Context switch | Mode switch |
|---|---|---|
| Meaning | CPU core is switched from one *process* to another | CPU changes between user mode and kernel mode (mode bit 1 ↔ 0) |
| Trigger | Timer interrupt, I/O wait, higher-priority arrival, process exit | System call, interrupt, trap/exception; return from them |
| What is saved | Full process context (registers, PC, state, memory-management info) saved into the old PCB and loaded from the new PCB | Very little (PC, flags, stack pointer) |
| Process changes? | Yes | No, the same process continues |
| Cost | Higher; pure overhead (no useful work), with cache/TLB effects | Lower |
| Relation | Always involves kernel mode, hence at least one mode switch | A mode switch need not lead to a context switch (e.g. `getpid()`) |

**Draw:** Fig 3.6 (P0 and P1 swapped through the OS: save state into PCB0, reload from PCB1). Slides ch3-processes p8, p15.

**Slide images (from the project slides):**

![ch3-processes p8](../images/ch3-processes_p08.png)

![ch3-processes p15](../images/ch3-processes_p15.png)

---
### 2023-Q1B-ii  [1 mark]
> **Question (as printed, part B(ii)):** "Which condition prompts the transition of a process from Run state to Ready state?"

**Answer.** The process is *pre-empted*: it is forcibly removed from the CPU although it could still run. Typical conditions:
1. **Time-slice (quantum) expiry**: the timer interrupts and the scheduler puts the process at the tail of the ready queue (round-robin).
2. **Arrival of a higher-priority process** (or a shorter remaining time) under a pre-emptive algorithm.
3. Any interrupt that makes the scheduler choose another process.

In Fig 3.2 this is the arrow labelled **"interrupt"** from *running* to *ready*. Compare: running → waiting is caused by an I/O or event wait; running → terminated by exit; ready → running by scheduler dispatch.
**Draw:** Fig 3.2 (five-state diagram). Slide ch3-processes p6.

**Slide images (from the project slides):**

![ch3-processes p6](../images/ch3-processes_p06.png)

![ch3-processes p5](../images/ch3-processes_p05.png)

---
### 2024-Q2B  [2 marks; Q2 compulsory]
> **Question (as printed):** "What are the contents of Process Control Block (PCB)?"

**Answer.**
The PCB (task control block) holds everything the OS needs to manage and restart a process (§3.1.3, Fig 3.3):
1. Process state (new, ready, running, waiting, terminated)
2. Process number / pid
3. Program counter (address of the next instruction)
4. CPU registers (accumulators, index registers, stack pointer, general registers, condition codes)
5. CPU-scheduling information (priority, queue pointers, scheduling parameters)
6. Memory-management information (base/limit registers, page or segment tables)
7. Accounting information (CPU and real time used, time limits, job/account numbers)
8. I/O status information (allocated devices, list of open files)

**Role.** On a context switch the OS saves the running process's state into its PCB and loads the next process's saved state from its own PCB, so the PCB is what lets a process be suspended and resumed correctly. In Linux it is `task_struct`.
**Draw:** Fig 3.3. Slide ch3-processes p7.

**Slide images (from the project slides):**

![ch3-processes p7](../images/ch3-processes_p07.png)

