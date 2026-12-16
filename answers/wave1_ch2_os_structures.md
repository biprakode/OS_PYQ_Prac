# Wave 1 – Chapter 2: Operating-System Structures (8 questions)

Reference: Silberschatz 10th ed. §2.3 System calls, §2.8 OS structure (monolithic, layered, microkernel, modules, hybrid), §2.9 Booting. Slides: ch2-sys_calls (15 pp.), 16-microkernel (21 pp.).

---

### 2019-Q10a-ii  [5 marks]
> **Question (as printed, part a):** "What are meant by *resources* of a computer system? What is *system call*?"
> *(This ID answers the second sentence: system call. Resources are answered under 2019-Q10a-i in Chapter 1.)*

**Definition.** A system call is the interface through which a running program requests a service from the operating system. It is the only legal way for user code to enter the kernel and perform work reserved for it (file access, process creation, I/O, communication).

**How it works (Fig 2.6, open() example).**
1. The application calls an API function (Windows API, POSIX API, Java API); in C on UNIX/Linux this is a library function in `libc`.
2. The library routine places the system-call number in a register and executes a trap instruction.
3. The hardware switches to kernel mode (mode bit 0) and jumps through the interrupt vector to the system-call handler. The kernel indexes a table by the call number to find the service routine.
4. The kernel validates the parameters, performs the service, and returns the result/status.
5. Control returns to the instruction after the call and the mode returns to user mode.

**Parameter passing (Fig 2.7).** Three ways: in registers (simplest; Linux uses registers for up to five parameters); in a block or table in memory whose address is placed in a register (used when there are more parameters than registers); or pushed on the stack by the program and popped by the OS. The block and stack methods do not limit the number of parameters.

**Types of system calls (Fig 2.8).** Process control (fork, exec, exit, wait); file management (open, read, write, close); device management; information maintenance (get time/date); communication (pipes, message passing, shared memory); protection (permissions).

**Example.** `cp in.txt out.txt` needs a chain of calls: open input, create output, loop of read/write, close both, terminate (Fig 2.5). A call to `printf()` ends in the `write()` system call.

**Draw:** Fig 2.6 (user process → API → system-call interface → kernel). Slides: ch2-sys_calls p4–5 (implementation and API–system call–OS relationship), p6–9 (types), p11 (printf → write).

**Slide images (from the project slides):**

![ch2-sys_calls p4](../images/ch2-sys_calls_p04.png)

![ch2-sys_calls p5](../images/ch2-sys_calls_p05.png)

![ch2-sys_calls p6](../images/ch2-sys_calls_p06.png)

![ch2-sys_calls p7](../images/ch2-sys_calls_p07.png)

![ch2-sys_calls p8](../images/ch2-sys_calls_p08.png)

![ch2-sys_calls p9](../images/ch2-sys_calls_p09.png)

![ch2-sys_calls p11](../images/ch2-sys_calls_p11.png)

---
### 2022-Q3  [1 mark, MCQ]
> **Question (as printed):** "Bootstrap program  a) is a type of user interface  b) initializes OS  c) is an interface between OS processes  d) None of the above"

**Answer: (b) initializes OS.**
The bootstrap program is the first code that runs on power-up or reboot. It lives in firmware (ROM/EEPROM), initialises CPU registers, device controllers and memory contents, then locates the OS kernel, loads it into memory and starts it (§1.4, §2.9). On Linux the first program the kernel starts is `systemd`.
Why not the others: it is not a user interface (a), and inter-process interfaces are IPC mechanisms (c). Strictly it *loads and starts* the OS; (b) is the closest option.
**Slide:** ch2-sys_calls p14 (system boot).

**Slide images (from the project slides):**

![ch2-sys_calls p14](../images/ch2-sys_calls_p14.png)

---
### 2022-Q4  [1 mark, MCQ]
> **Question (as printed):** "Kernel may be  a) Monolithic  b) Micro  c) Nano  d) all of the above"

**Answer: (d) all of the above.**
- **Monolithic:** the entire kernel is one static binary in a single address space (original UNIX, Linux).
- **Micro:** only minimal functions (process/memory management, IPC) stay in the kernel; everything else runs as user-level servers (Mach, QNX).
- **Nano:** an even smaller kernel that offers little beyond hardware abstraction and interrupt handling, with other services outside it (general OS knowledge; not covered in the book).
Kernel structures in the book are monolithic, layered, microkernel, modular and hybrid (§2.8).

---

### 2023-Q10a-i  [part of Group F, answer any one question]
> **Question (as printed, part a):** "What are the possible drawbacks of monolithic kernel? Give an idea about the maximum size of a file in Unix."
> *(This ID answers the drawbacks. The maximum file size in Unix is answered under 2023-Q10a-ii in the Unix wave.)*

**Monolithic kernel.** All kernel functionality (scheduler, memory manager, file systems, device drivers, networking) is built into one static binary running in one address space in kernel mode (§2.8.1).

**Drawbacks**
1. **Tight coupling.** A change to one part can have wide-ranging effects on the others, so the kernel is difficult to implement, extend and maintain.
2. **Poor fault isolation and reliability.** Every component runs with full kernel privilege in the same address space, so a bug in one driver can crash the whole system.
3. **Weak security.** A compromise of any component exposes the entire kernel.
4. **Large size.** A big resident kernel uses more memory and is hard to verify and debug.
5. **Poor portability and flexibility.** Adding a feature normally means recompiling the kernel and rebooting (Linux reduces this with loadable kernel modules, §2.8.4).

**In its favour.** Very little overhead in the system-call interface and fast communication within the kernel, which is why UNIX, Linux and Windows still show this structure.

**Draw:** Fig 2.12 (traditional UNIX structure) or Fig 2.13 (Linux). Slide 16-microkernel p3 (monolithic vs microkernel pictures).

**Slide images (from the project slides):**

![16-microkernel p3](../images/16-microkernel_p03.png)

![ch2-sys_calls p12](../images/ch2-sys_calls_p12.png)

---
### 2023-Q10b-i  [part of Group F, answer any one question]
> **Question (as printed, part b):** "How does microkernel work? How is file system organised in Unix?"
> *(This ID answers the microkernel sentence. The Unix file system organisation is answered under 2023-Q10b-ii in the Unix wave.)*

**Idea.** Strip every non-essential component out of the kernel and run it as an ordinary user-level program in its own address space (§2.8.3). The result is a small kernel.

**What stays in the microkernel.** Minimal process management (scheduling), minimal memory management (address spaces), and a communication facility (message passing); also low-level interrupt handling.

**How it works.** Services such as the file server, device drivers and network server run in user space. The client and a service never interact directly; they exchange messages through the microkernel. Example: to read a file, the client sends a message to the file server via the microkernel, which delivers it; the file server (which may talk to a disk-driver server the same way) sends a reply message back.

**Benefits.** Easier to extend (new services are added in user space with no kernel change); easier to port; more secure and reliable because a failed service does not take down the rest.
**Cost.** Performance: messages are copied between address spaces and process switches are needed (the reason Windows NT's first layered-microkernel release was slower than Windows 95).
**Examples.** Mach (core of Darwin/macOS), QNX.

**Draw:** Fig 2.15 (application, file system, device driver, communicating via the microkernel). Slides 16-microkernel p6 (architecture), p7–8 (functioning); ch2-sys_calls p13.

**Slide images (from the project slides):**

![16-microkernel p6](../images/16-microkernel_p06.png)

![16-microkernel p7](../images/16-microkernel_p07.png)

![16-microkernel p8](../images/16-microkernel_p08.png)

![ch2-sys_calls p13](../images/ch2-sys_calls_p13.png)

---
### 2024-Q1A-ii  [5 marks, second half of A]
> **Question (as printed, part A):** "How will you map operating system to a computer system? How does microkernel differ from monolithic kernel?"
> *(This ID answers the microkernel/monolithic sentence. The mapping sentence is answered under 2024-Q1A-i in Chapter 1.)*

**Answer.** A monolithic kernel puts every service inside one kernel address space; a microkernel keeps only the bare essentials and moves the rest to user-level servers that talk by message passing.

| Point | Monolithic kernel | Microkernel |
|---|---|---|
| Structure | One large static binary, single address space | Small kernel plus user-level servers in separate address spaces |
| In the kernel | Scheduler, memory manager, file systems, drivers, networking | Basic scheduling, memory management, IPC (message passing) |
| Communication | Direct function calls inside the kernel (fast) | Messages through the kernel (copying plus process switches) |
| Performance | Faster | Slower due to message overhead |
| Reliability / security | One faulty module can crash the OS; all code is privileged | A failed server does not affect the kernel; services run unprivileged |
| Extensibility | Hard; recompile kernel (modules help) | Easy; add a server in user space |
| Portability | Harder | Easier, as little hardware-specific code is in the kernel |
| Examples | Traditional UNIX, Linux | Mach/Darwin, QNX |

In practice most systems are hybrids (§2.8.5): Linux is monolithic but modular; Windows and macOS combine ideas from both.

**Draw:** Fig 2.12 beside Fig 2.15. Slide 16-microkernel p3.

**Slide images (from the project slides):**

![ch2-sys_calls p12](../images/ch2-sys_calls_p12.png)

![ch2-sys_calls p13](../images/ch2-sys_calls_p13.png)

![16-microkernel p3](../images/16-microkernel_p03.png)

---
### 2025-Q8a  [5 marks; Group D, answer any one of 8a/8b]
> **Question (as printed):** "What are the problems with *monolithic kernel*?"

**Answer.**
A monolithic kernel runs all OS services (CPU scheduling, memory management, file system, device drivers, networking) as one program in one address space (§2.8.1). Its problems:

1. **Difficult to implement and extend.** The components are tightly coupled, so a change in one part can have wide effects on others (§2.8.2).
2. **No fault isolation.** A single error in any module, such as a buggy device driver, can bring down the whole OS because everything runs in privileged kernel mode.
3. **Security exposure.** All the code runs with full privilege, so any vulnerability gives access to the entire system.
4. **Large and hard to maintain or verify.** Debugging a huge, interdependent code base is hard.
5. **Poor portability.** Much machine-dependent code is spread throughout the kernel.
6. **New features need a rebuild.** Adding a driver or service typically means recompiling and rebooting, unless loadable modules are used.

The compensating advantage is speed (little system-call and internal communication overhead), which is why monolithic structures persist in UNIX, Linux and Windows.

**Draw:** Fig 2.12. Slide 16-microkernel p3.

**Slide images (from the project slides):**

![16-microkernel p3](../images/16-microkernel_p03.png)

![ch2-sys_calls p12](../images/ch2-sys_calls_p12.png)

---
### 2025-Q8b  [5 marks; Group D, answer any one of 8a/8b]
> **Question (as printed):** "What are the problems with *microkernel*?"

**Answer.**
A microkernel keeps only essential services in the kernel and runs the rest as user-level servers that communicate by message passing (§2.8.3). Its problems:

1. **Performance overhead (the main problem).** Every service request becomes messages between the client, the microkernel and the server. Messages must be copied between separate address spaces, and the OS may have to switch from one process to another to exchange them.
2. **Real-world evidence.** Windows NT's first release had a layered-microkernel organisation and performed poorly against Windows 95. NT 4.0 moved layers back into the kernel, and by Windows XP the design had become more monolithic.
3. **No agreement on what belongs in the kernel.** Where the line is drawn greatly affects performance and complexity.
4. **Complex design and debugging.** Behaviour is spread over many cooperating server processes, with design effort needed for IPC, synchronisation and failure handling between them.
5. **More mode switches.** One logical operation may need several user/kernel transitions.

**Remedies.** Enlarge the kernel (move performance-critical servers back in), or use a hybrid design such as macOS/iOS Darwin (Mach plus a BSD kernel).

**Draw:** Fig 2.15 with arrows marking the message path client → kernel → server → kernel → client. Slides 16-microkernel p13 (disadvantages) and p14 ("what can be done?").

**Slide images (from the project slides):**

![16-microkernel p13](../images/16-microkernel_p13.png)

![16-microkernel p14](../images/16-microkernel_p14.png)


---
### Extra-Q (asked in chat, not a printed PYQ)  [5 marks style]
> **Question:** "How would you implement a system call?"

**Answer.**
A system call is a controlled entry point from user mode into the kernel. Implementing one means adding the kernel routine, registering it in the dispatch table, and exposing it to programs through the system-call interface and a library wrapper (§2.3). Steps:

1. **Write the kernel routine.** It runs in kernel mode, must not trust anything it receives from user space, and returns a status. It validates every argument (valid pointers and addresses, legal file descriptors or flags, caller's permissions) and then does the privileged work (file, process, memory or device operation).
2. **Assign it a system-call number and register it.** The system-call interface keeps a table indexed by these numbers, and each entry points to the kernel routine (§2.3.2). Adding a call means adding a new number and a new table entry.
3. **Fix the parameter-passing convention.** The caller must hand over the call number and the arguments by one of three methods:
   - *Registers* (simplest, limited by the number of registers).
   - *A block or table in memory*, with its address passed in a register (Fig 2.7), when there are more parameters than registers.
   - *The stack*, pushed by the program and popped by the OS.
   Linux uses registers for up to five parameters and the block method for more. The block and stack methods do not limit the number or length of parameters.
4. **Create the user-side stub (library wrapper).** The language's run-time environment (for example the C library) provides a function such as `open()` that puts the call number and arguments where the kernel expects them and then executes the **trap** (software interrupt) instruction. The application only needs to obey the API and need not know how the call is implemented.
5. **Handle the trap in the kernel.** The trap switches the CPU from user mode to kernel mode, saves the user program's state (program counter, registers), and jumps to the system-call handler. The handler reads the call number, looks it up in the table, and invokes the routine.
6. **Return to the user program.** The routine's status or result is placed in the agreed register, the saved state is restored, the CPU switches back to user mode, and execution resumes after the trap instruction (Fig 2.6).
7. **Build, test and document.** Rebuild or reload the kernel, test with valid and invalid arguments (bad pointers, missing permissions), and add the call to the API documentation.

*Points 4 to 6 on the trap, the mode switch and state saving are standard textbook mechanics; the book's explicit statements are the number-indexed table, the API/run-time layer, and the three parameter-passing methods.*

**Why this design.** The mode switch keeps user code from running privileged instructions directly, and the numbered table gives the kernel a single, checked entry point. Hiding the implementation behind the API lets the kernel change without breaking programs.

**Example flow (open).** Program calls `open()` → library stub loads the call number and arguments → trap → kernel looks up the table entry → `open` implementation runs → result returned → back to user mode (Fig 2.6).

**Draw:** Fig 2.6 (user mode: `open()` → system-call interface → kernel mode: implementation of `open()` → return) and Fig 2.7 (parameters passed as a table). Slides: ch2-sys_calls p4–5 for the implementation and API relationship.
