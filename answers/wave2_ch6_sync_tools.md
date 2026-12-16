# Wave 2 – Chapter 6: Synchronization Tools (16 questions, newest paper first)

Reference: Silberschatz 10th ed. §6.1 Background (race condition), §6.2 Critical-section problem, §6.3 Peterson, §6.5 Mutex locks, §6.6 Semaphores, §6.7 Monitors. Slide deck: ch5-synchronization (9th-ed numbering). Numericals checked by code in `scripts/wave2_verify.py` (output in `wave2_verify_output.txt`).

Order: 2025 → 2024 → 2023 → 2022 → 2021 → 2019.

---

## 2025

### 2025-Q5a  [5 marks; Group B, answer Q5 or Q6]
> **Question (as printed):** "Consider Lamport's bakery algorithm, in which each process waiting to enter its critical section gets a token number, and the process with the lowest number enters the critical section. If two processes have the same token number, the process with a lower process ID enters its critical section. After coming out of the critical section, the process sends a signal. Mention the conditions for the solution to *Critical-Section problem*. Do you think these are met by Lamport's Bakery algorithm? Why/why not?"

**Conditions for a solution to the critical-section problem (§6.2).**
1. **Mutual exclusion.** If Pi is executing in its critical section, no other process can be executing in its critical section.
2. **Progress.** If no process is in its critical section and some wish to enter, only the processes not in their remainder sections take part in choosing the next one, and this choice cannot be postponed indefinitely.
3. **Bounded waiting.** There is a bound on how many times other processes may enter their critical sections after a process has requested entry and before that request is granted.
Assumption: each process runs at nonzero speed; nothing is assumed about relative speeds.

**Bakery algorithm (shared: `choosing[n]` = false, `number[n]` = 0).**
```
choosing[i] = true;
number[i]   = 1 + max(number[0..n-1]);     // take a token
choosing[i] = false;
for (j = 0; j < n; j++) {
    while (choosing[j]) ;                                   // wait while Pj is taking a token
    while (number[j] != 0 && (number[j], j) < (number[i], i)) ;   // lower (token, id) goes first
}
/* critical section */
number[i] = 0;                                              // exit: "signal"
```
(token, id) pairs are compared lexicographically: lower token first, equal tokens broken by lower process ID.

**Are the conditions met? Yes, all three.** *(The bakery algorithm is Lamport's; it is not in Silberschatz's text, so the argument below is the standard one, judged against the three §6.2 requirements.)*
- **Mutual exclusion – met.** Pi enters only when every other Pj has either number[j] = 0 (not competing) or a larger (token, id) pair. The `choosing` flag makes Pi wait for any Pj that is in the middle of picking a token, so Pi cannot miss a token that is about to be smaller than its own. Any process that picks a token after Pi has finished picking sees number[i] and picks a larger one. Two processes with equal tokens are ordered by ID, so the pairs are totally ordered and exactly one process has the minimum.
- **Progress – met.** A process in its remainder section has number = 0 and never blocks anyone. Among the competing processes the smallest (token, id) pair always passes the loops, so the choice of who enters next depends only on the contenders and is never postponed.
- **Bounded waiting – met (in fact first-come-first-served).** Once Pi has its token, a process that picks later gets a larger token, so at most the n-1 other processes already holding smaller pairs can enter before Pi. The wait is bounded by n-1 entries.

**Limitations (not violations):** it busy-waits, and token values grow without bound as long as the critical section is never empty.

**Draw/refer:** no diagram needed. Slides: ch5-synchronization p10 (three requirements); p12–14 (Peterson's, for comparison).

---

### 2025-Q6c  [5 marks; Group B, answer Q5 or Q6]
> **Question (as printed):** "Show the implementation of *Wait* and *Signal* operations without busy waiting. Why is binary semaphore initialized to 1 in order to allow only one process to enter the Critical section?"
> *(Parts a and b of Q6 are Chapter 9/10 topics and are answered there.)*

**The problem.** The classical `wait(S) { while (S <= 0) ; S--; }` busy-waits, wasting CPU cycles (§6.6). To avoid this the waiting process suspends itself instead of spinning (§6.6.2).

**Implementation (semaphore with a waiting list).**
```
typedef struct {
    int value;
    struct process *list;        // queue of PCBs waiting on this semaphore
} semaphore;

wait(semaphore *S) {
    S->value--;
    if (S->value < 0) {
        add this process to S->list;
        sleep();                 // block(): running -> waiting, CPU scheduler picks another process
    }
}

signal(semaphore *S) {
    S->value++;
    if (S->value <= 0) {
        remove a process P from S->list;
        wakeup(P);               // P: waiting -> ready, placed in the ready queue
    }
}
```
- `sleep()` and `wakeup(P)` are system calls provided by the OS.
- The value may become negative; its magnitude is then the number of processes waiting on the semaphore.
- The list is normally a FIFO queue of PCBs (head and tail pointers) so that waiting is bounded.
- `wait()` and `signal()` must themselves be **atomic**: on a single CPU by disabling interrupts; on SMP by compare-and-swap or a spinlock. Busy waiting is therefore not eliminated completely but is moved into these very short sections (about ten instructions), instead of the application's possibly long critical sections.

**Why a binary semaphore for mutual exclusion starts at 1.**
```
semaphore mutex = 1;
wait(mutex);   /* critical section */   signal(mutex);
```
The initial value is the number of processes allowed to pass `wait()` before one is blocked.
- First process: `wait` makes the value 0 and it enters.
- Any later process: `wait` makes the value negative, so it is queued and blocked, and therefore cannot enter.
- On exit `signal` increments the value and wakes one waiting process (or restores 1 if none waits).
- If initialised to **0**, even the first process would block: nobody ever enters (deadlock). If initialised to **2** (or more), two processes would pass `wait()` and mutual exclusion would be violated. Hence 1 gives exactly one process inside at a time.

**Draw/refer:** no diagram needed. Slides: ch5-synchronization p17–18 (no-busy-waiting implementation).

---

## 2024

### 2024-Q1B-i  [5 marks, first half of B]
> **Question (as printed, part B):** "Why is *busy waiting* termed as *busy*? When does *page fault* occur?"
> *(This ID answers the first sentence; the page-fault sentence is 2024-Q1B-ii, answered in Chapter 10.)*

**Answer.** Busy waiting is called *busy* because the waiting process is not idle or blocked: it is **actively running on the CPU**, repeatedly executing a loop that tests a condition until it becomes false. The process is "busy" doing no useful work.

Example (mutex lock acquire, §6.5):
```
acquire() {
    while (!available)
        ;                    /* busy wait: loops, using CPU cycles */
    available = false;
}
```
- The process stays in the **running/ready** state and consumes its time slice testing the variable, instead of moving to the **waiting** state.
- This wastes CPU cycles that another process could have used productively, which is a real problem in multiprogramming where one core is shared among many processes.
- A lock that "spins" like this is called a **spinlock**. Its advantage: no context switch is needed when waiting, so it is a good choice on multicore systems when the lock will be held for a short time (shorter than two context switches).
- Remedy: block the process instead (semaphore with a waiting queue, `sleep()`/`wakeup()`, §6.6.2).

**Draw/refer:** none.

---

### 2024-Q2A  [4 marks; Group B, Q2 compulsory]
> **Question (as printed):** "What are the requirements for the solution of *critical-section problem*?"

**Setting (§6.2).** n processes share data. Each has a *critical section* where it accesses shared data. Its structure: entry section → critical section → exit section → remainder section. A protocol must be designed so that processes cooperate safely. A solution must satisfy three requirements:
1. **Mutual exclusion.** If Pi is executing in its critical section, no other process may execute in its critical section.
2. **Progress.** If no process is in its critical section and some wish to enter, then only processes that are *not in their remainder sections* take part in deciding who enters next, and this decision cannot be postponed indefinitely.
3. **Bounded waiting.** After a process has requested entry, there is a limit on how many times other processes may enter before its request is granted, so no process starves.

**Assumptions.** Each process runs at nonzero speed. No assumption is made about the relative speeds of the n processes.

**Draw/refer:** Fig 6.1 (general structure: entry / critical / exit / remainder section). Slides: ch5-synchronization p7–8, p10.

---

## 2023

### 2023-Q1B-i  [4 marks (incl. part ii), MCQ with reasoning]
> **Question (as printed):** "Consider the methods used by processes P1 and P2 for accessing their critical sections whenever needed, as given below. The initial values of shared Boolean variables S1 and S2 are randomly assigned.
> P1: while (S1 == S2); Critical Section; S1=S2
> P2: while (S1 != S2); Critical Section; S2 = !S1
> Which of the following is correct and why?
> a. Mutual exclusion but not progress  b. Progress but not mutual exclusion  c. Neither mutual exclusion nor progress  d. Both mutual exclusion and progress"
> *(Part (ii), Run-to-Ready transition, is 2023-Q1B-ii in Chapter 3.)*

**Answer: (a) Mutual exclusion but not progress.**

**Mutual exclusion holds.** P1 can leave its loop only when S1 ≠ S2; P2 can leave its loop only when S1 == S2. These two conditions can never be true together, so both cannot be in the critical section at once. Each process also flips the condition on exit so that only the *other* process can enter next:
- P1 exits with `S1 = S2` → now S1 == S2 → only P2 can enter.
- P2 exits with `S2 = !S1` → now S1 ≠ S2 → only P1 can enter.
(The random initial values only decide who goes first.)

**Progress fails.** The protocol forces **strict alternation** P1, P2, P1, P2, … Suppose P1 never wants to enter again (it is in its remainder section) while P2 wants the critical section. After P2's one turn S1 ≠ S2, so P2 spins forever although *no process is in the critical section* and P1 is not even interested. A process in its remainder section thus blocks another, which violates the progress requirement.

I also confirmed mutual exclusion by exhaustively enumerating all states for the four initial (S1, S2) values with a small model checker: zero states had both processes in the critical section.

**Draw/refer:** none (a two-column alternation timeline can be sketched: P1 | P2 | P1 | P2).

---

### 2023-Q3b  [2 marks]
> **Question (as printed):** "A counting semaphore was initialized to 10. Then 6 P (wait) operations and 4 V (signal) operations were completed on this semaphore. The resulting value of the semaphore is ____."

**Answer: 8.**
Each P (wait) decrements the value and each V (signal) increments it:
10 − 6 + 4 = **8**.
The order does not matter for the final value. The value never dropped below 4 (10 − 6), so none of the six P operations blocked.

---

### 2023-Q3c  [3 marks]
> **Question (as printed):** "What is race condition? Explain with a suitable example."

**Definition (§6.1).** A race condition is a situation where several processes access and manipulate the same shared data concurrently and the outcome of the execution depends on the particular order in which the accesses take place.

**Example – shared counter.** `count` = 5. The producer runs `count++` and the consumer runs `count--` concurrently. Each is really three machine steps:
```
count++ :  register1 = count; register1 = register1 + 1; count = register1
count-- :  register2 = count; register2 = register2 - 1; count = register2
```
One interleaving:

| Time | Step | Value |
|---|---|---|
| T0 | producer: register1 = count | register1 = 5 |
| T1 | producer: register1 = register1 + 1 | register1 = 6 |
| T2 | consumer: register2 = count | register2 = 5 |
| T3 | consumer: register2 = register2 − 1 | register2 = 4 |
| T4 | producer: count = register1 | count = 6 |
| T5 | consumer: count = register2 | **count = 4** |

The correct result is 5, but the final value can be 4, 5 or 6 depending on the interleaving.

**Cure.** Only one process at a time may manipulate the shared variable, i.e. put the update in a critical section protected by a mutex lock or semaphore.

**Draw/refer:** the table above. Slide: ch5-synchronization p6 (race condition).

---

### 2023-Q4a  [4 marks]
> **Question (as printed):** "What is implied if the value of counting semaphore is N? Give an example of a situation in which counting semaphore is utilized."

**Meaning of the value.** A counting semaphore's value ranges over an unrestricted domain (§6.6.1).
- **N > 0:** N instances of the resource are currently available. N more `wait()` calls will succeed immediately without blocking.
- **N = 0:** all instances are in use; the next `wait()` will block.
- **N < 0** (with the blocking implementation): |N| processes are waiting.
It is initialised to the number of resource instances; `wait()` takes one and `signal()` returns one.

**Example 1 – pool of identical resources.** A lab has 3 printers: `semaphore printers = 3;`. Each job does `wait(printers)`, prints, then `signal(printers)`. The first three jobs proceed, the fourth blocks until one finishes.

**Example 2 – bounded buffer (producer–consumer) with n slots:** `empty = n` (free slots), `full = 0` (filled slots), `mutex = 1`. Producer: `wait(empty); wait(mutex); add item; signal(mutex); signal(full)`. Consumer: `wait(full); wait(mutex); remove item; signal(mutex); signal(empty)`. `empty` and `full` are counting semaphores whose values are exactly the number of free and filled slots.

**Draw/refer:** none.

---

### 2023-Q4b  [3 marks]
> **Question (as printed):** "The following two functions P1 and P2 that share a variable B with an initial value of 2 execute concurrently.
> P1() { C = B - 1; B = 2 * C; }
> P2() { D = 2 * B; B = D - 1; }
> The number of distinct values that B can possibly take after the execution is ____."

**Answer: 3** (the values 2, 3 and 4).

Each function has two statements, and only the order within a function is fixed. There are C(4,2) = 6 interleavings. Writing P1's statements a1: `C = B−1`, a2: `B = 2C` and P2's b1: `D = 2B`, b2: `B = D−1`:

| Order | Final B | Working |
|---|---|---|
| a1 a2 b1 b2 | 3 | C=1, B=2; D=4, B=3 |
| a1 b1 a2 b2 | 3 | C=1; D=4; B=2; B=3 |
| a1 b1 b2 a2 | 2 | C=1; D=4; B=3; B=2·1=2 |
| b1 a1 a2 b2 | 3 | D=4; C=1; B=2; B=3 |
| b1 a1 b2 a2 | 2 | D=4; C=1; B=3; B=2 |
| b1 b2 a1 a2 | 4 | D=4, B=3; C=2, B=4 |

Distinct values {2, 3, 4} → **3**. (Enumerated by program and cross-checked by hand.)

---

### 2023-Q4c  [3 marks]
> **Question (as printed):** "What are the conditions for solution to critical-section problem?"

A solution to the critical-section problem must satisfy (§6.2):
1. **Mutual exclusion** – if one process is in its critical section, no other process may be in its critical section.
2. **Progress** – if no process is in its critical section and some want to enter, only those not in their remainder sections decide who enters next, and the decision cannot be postponed indefinitely.
3. **Bounded waiting** – a bound exists on how many times others can enter their critical sections after a process has made its request and before that request is granted (prevents starvation).

Processes are assumed to run at nonzero speed, with no assumption about relative speeds. Example: Peterson's solution (flag[] and turn) satisfies all three; a plain `turn` variable (strict alternation) gives mutual exclusion but violates progress.

---

## 2022

### 2022-Q13  [2 marks, MCQ]
> **Question (as printed):** "Processes share a semaphore variable semex, initialized to 1. Suppose a process executes in the following manner.
> signal(semex); ..... critical section ..... wait(semex);
> What may happen in this situation: a) A deadlock will definitely occur  b) Entering critical section will take infinite time  c) More than one processes maybe executing in their critical section  d) None of the above will happen."

**Answer: (c) More than one process may be executing in their critical section.**

The order of `wait` and `signal` is interchanged (§6.7). `signal(semex)` before the critical section increments the semaphore (1 → 2) instead of claiming it, so it never blocks. A second process can also execute `signal` and walk straight in, and the semaphore never forces anyone to wait. Several processes can be in the critical section simultaneously, violating mutual exclusion.
- (a) is wrong: no process blocks at the entry, so a deadlock is not forced.
- (b) is wrong: entry is immediate, not infinite.
- (d) is wrong because (c) can happen. This error may not always be reproducible, since it shows only when several processes are active in the critical section together.

---

### 2022-Q14  [2 marks, MCQ]
> **Question (as printed):** "Processes share a semaphore variable semex, initialized to 1. Suppose a process executes in the following manner.
> wait(semex); ..... critical section ..... wait(semex);
> What may happen in this situation: a) A deadlock may occur  b) No starvation happens for entering critical section  c) More than one processes maybe executing in their critical section  d) None of the above will happen."

**Answer: (a) A deadlock may occur.**

`signal(semex)` has been replaced by a second `wait(semex)` (§6.7). The first `wait` takes the semaphore from 1 to 0 and the process enters. The process then executes `wait(semex)` again on the exit side; the semaphore is now unavailable, so the process **blocks permanently** on this second `wait`, never reaching the point where it would release the semaphore. Every other process blocks at its first `wait`. Nobody ever signals, so processes wait forever: deadlock.
- (b) is wrong: starvation is the very result, since nobody enters again.
- (c) is wrong: mutual exclusion is not violated; the semaphore is held and never released.

---

## 2021

### 2021-Q3c  [5 marks]
> **Question (as printed):** "Explain race condition with the help of an example."

**Definition (§6.1).** A race condition occurs when several processes (or threads) access and update the same shared data concurrently and the result depends on the order in which their accesses are interleaved, not on the program logic alone.

**Why it happens.** A high-level statement such as `count++` is several machine instructions (load, add, store). The scheduler may switch processes between those instructions, so the instructions of two processes can interleave in any order (the order inside each statement is preserved).

**Example 1 – shared `count` (bounded buffer).** Initially count = 5; the producer executes `count++`, the consumer `count--`.
```
T0 producer: register1 = count        {register1 = 5}
T1 producer: register1 = register1 + 1 {register1 = 6}
T2 consumer: register2 = count        {register2 = 5}
T3 consumer: register2 = register2 - 1 {register2 = 4}
T4 producer: count = register1        {count = 6}
T5 consumer: count = register2        {count = 4}   <- wrong
```
Swapping T4 and T5 gives count = 6. The only correct value is 5; it is obtained only if the two statements run one after the other.

**Example 2 – kernel `fork()`.** Two processes call `fork()` at the same time; both read `next_available_pid = 2615` before either increments it, so both children get PID 2615 (Fig 6.2). Other kernel structures prone to this: the list of open files, memory-allocation structures, process lists, interrupt handling.

**Prevention.** Allow only one process at a time to manipulate the shared variable: put the update in a critical section guarded by a mutex lock, semaphore or monitor (or atomic hardware instruction).

**Draw/refer:** Fig 6.2 (race condition when assigning a pid); the T0–T5 table above. Slide: ch5-synchronization p6.

---

## 2019

### 2019-Q4a  [4 marks]
> **Question (as printed, part a):** "Each process Pi, i = 1,2,3,......,9 is coded as follows with mutex initialized to 1:
> while true { P(mutex); [critical section]; V(mutex);}
> Code for P10: while true { V(mutex); [critical section]; V(mutex);}
> How many number of processes (at most) can be in critical section at any moment? Give reasons for your answer."

**Answer: 10, i.e. all ten processes can be in the critical section at once.**

**Reasoning.** P1…P9 follow the correct protocol (`P` before, `V` after). P10 has `V` where `P` should be, so it **never waits** and, worse, adds a unit to `mutex` every time it runs. With `V` executed before entering, P10 can pump the semaphore up as often as it likes while other processes are in the critical section.

Construction of a state with all 10 inside:
1. P10 executes `V` (mutex 1 → 2) and enters its critical section (it never blocks).
2. P1 executes `P` (mutex 2 → 1) and enters; P2 executes `P` (1 → 0) and enters. Now 3 are inside.
3. mutex = 0, so P3 would block. P10 leaves (`V`: 0 → 1), loops, executes `V` again (1 → 2) and re-enters. The extra units let P3 and P4 enter, and so on.
4. Repeating, P10 supplies the units needed for P3…P9. In the end P1…P9 are each in the critical section and P10 is inside as well → **10**.

The upper bound is 10 because there are only 10 processes.

**Check:** I verified this by exhaustive state-space search of the model (mutex as a counting semaphore): the maximum number simultaneously in the critical section is 10. It is also 10 if the semaphore were strictly binary (a `V` on a value of 1 is lost), because P10 can issue its `V` whenever mutex has dropped to 0.

**Lesson:** one badly-written process destroys mutual exclusion for everybody; semaphores do not "know" who may enter.

---

### 2019-Q6a  [4 marks; Q6: answer any three of a–f]
> **Question (as printed):** "Explain *race condition* with the help of an example."

**Definition.** A race condition is a situation where several processes access and manipulate the same data concurrently and the outcome depends on the particular order in which the accesses take place (§6.1).

**Example (shared counter).** A shared variable `count = 5`. Process A runs `count++` and process B runs `count--` simultaneously. Each statement compiles into load → modify → store:

| Step | Process | Operation | register | count |
|---|---|---|---|---|
| 1 | A | r1 = count | r1 = 5 | 5 |
| 2 | A | r1 = r1 + 1 | r1 = 6 | 5 |
| 3 | B | r2 = count | r2 = 5 | 5 |
| 4 | B | r2 = r2 − 1 | r2 = 4 | 5 |
| 5 | A | count = r1 | | 6 |
| 6 | B | count = r2 | | **4** |

The correct final value is 5. Depending on the order of steps 5 and 6, we get 4, 5 or 6; the result is unpredictable and not reproducible.

**Solution.** Ensure mutual exclusion on the shared data: enclose the update in a critical section using a mutex lock or a semaphore initialised to 1.

---

### 2019-Q6d  [4 marks; Q6: answer any three of a–f]
> **Question (as printed):** "Give a brief overview of the requirements for solution to Critical-Section problem."

**The critical-section problem.** Each of n processes has a critical-section segment in which it updates data shared with another process. When one process is in its critical section, no other may be in theirs. The task is to design an entry-section/exit-section protocol that makes this work (Fig 6.1: entry section, critical section, exit section, remainder section).

**Three requirements (§6.2):**
1. **Mutual exclusion:** at most one process in its critical section at any instant.
2. **Progress:** when the critical section is free and some processes want to enter, only those outside their remainder sections take part in selecting the next one, and the selection cannot be delayed indefinitely. (A process in its remainder section must not block others.)
3. **Bounded waiting:** a finite bound on the number of times other processes can enter before a waiting process gets its turn; no starvation.

No assumption may be made on the relative speeds of the processes, only that each runs at nonzero speed. Solutions: software (Peterson's), hardware (test-and-set, compare-and-swap), mutex locks, semaphores, monitors.

**Draw/refer:** Fig 6.1 (general structure of a typical process). Slides: ch5-synchronization p8, p10.
