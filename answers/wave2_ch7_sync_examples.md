# Wave 2 – Chapter 7: Synchronization Examples (2 questions, newest paper first)

Reference: Silberschatz 10th ed. §6.6 Semaphores and §6.7 Monitors (the tool-level material these two questions test), §7.1 Classic problems (bounded buffer, readers–writers, dining philosophers). Slide deck: ch5-synchronization (9th-ed numbering). The semaphore trace in 2019-Q5d was checked by exhaustive search in `scripts/wave2_verify.py`.

---

### 2024-Q3D  [2 marks]
> **Question (as printed):** "Why do you think you need *monitors* to solve some synchronization problems while some others can be solved with *semaphores*?"

**Answer.**
- **Semaphores are a low-level tool, and correct use depends on the programmer.** Mutual exclusion needs `wait(mutex)` before and `signal(mutex)` after the critical section, in exactly that order, every time (§6.7). The book's three misuse cases: (i) `signal … critical section … wait` → several processes inside at once; (ii) `wait … critical section … wait` → permanent blocking; (iii) omitting a `wait`, a `signal` or both → mutual exclusion is violated or the process blocks forever. These timing errors occur only for particular interleavings, so they are hard to find. A single uncooperative process can break the scheme for all.
- **Semaphores are enough for simple problems:** mutual exclusion (binary semaphore = 1), ordering of two statements (`synch = 0`: `S1; signal(synch)` / `wait(synch); S2`), and counting a pool of identical resources (counting semaphore).
- **Monitors raise the level of abstraction.** A monitor is an abstract data type: shared data plus the procedures that operate on it. The monitor construct ensures **only one process at a time is active inside**, so mutual exclusion is built in and the programmer does not code it; the data can be reached only through the monitor's functions.
- **The condition construct** (`condition x; x.wait(); x.signal();`) lets a process wait *inside* the monitor for an arbitrary programmer-defined condition, which suits problems whose waiting conditions depend on shared state (e.g. dining philosophers: a philosopher may eat only if both neighbours are not eating).
- Hence: use semaphores where simple counting/signalling is enough; use a monitor where mutual exclusion plus condition-dependent waiting must be expressed safely and clearly.

**Slide image (graphical, schematic view of a monitor):**

![ch5-synchronization p29 - schematic view of a monitor](../images/ch5-synchronization_p29.png)

---

### 2019-Q5d  [3 marks]
> **Question (as printed, part d):** "The following program snippet consists of three concurrent processes and three binary semaphores initialized as: s0=1, s1=0, s2=0
> Process P0: while true { P(s0); print 'hi'; V(s1); V(s2);}
> Process P1: P(s1); V(s0);
> Process P0: P(s2); V(s0);
> How many times (at most) will P0 print 'hi'?"
> *(The scan prints the third process's name as "P0"; it is evidently P2, a typo. P1 and P2 are straight-line code that run once, not loops.)*

**Answer: 3 times (at most).**

**Reasoning.** P0 prints once per successful `P(s0)`. So the number of prints is limited by how many units of `s0` ever become available:
- Initially s0 = 1 → one unit.
- P1 runs once and does `V(s0)` (after it gets `s1`) → one more unit.
- P2 runs once and does `V(s0)` (after it gets `s2`) → one more unit.
- Total units of s0 over the whole run = 1 + 1 + 1 = **3**, so P0 can print at most 3 times.

**Trace achieving 3** (s0, s1, s2):
1. P0: P(s0) → (0,0,0); prints (#1); V(s1) → (0,1,0); V(s2) → (0,1,1).
2. P1: P(s1) → (0,0,1); V(s0) → (1,0,1).
3. P0: P(s0) → (0,0,1); prints (#2); V(s1) → s1 = 1; V(s2) leaves s2 at 1 (it was already 1, and a binary semaphore does not exceed 1) → (0,1,1).
4. P2: P(s2); V(s0) → (1, ·, ·).
5. P0: P(s0); prints (#3); V(s1), V(s2) (nobody is left to use them).
6. P0 loops and blocks on P(s0) forever: s0 = 0 and P1 and P2 have terminated.

(The question asks for the maximum. For interest, if P1 and P2 are scheduled eventually, P0 prints at least twice: after the first print, s1 = 1, so P1 will run and `V(s0)` lets P0 print again.)

**Check:** an exhaustive search of all interleavings gives a maximum of 3 prints (with binary or counting semantics).

**Draw/refer:** none; a small table of (s0, s1, s2) values as above is enough.
