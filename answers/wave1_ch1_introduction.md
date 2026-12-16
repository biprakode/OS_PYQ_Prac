# Wave 1 – Chapter 1: Introduction (8 questions)

Reference: Silberschatz, Galvin, Gagne, *Operating System Concepts* (10th ed.) §1.1 What OSs do, §1.2 Computer-system organization, §1.4 OS operations, §1.5 Resource management, §2.1–2.2 Services and user interface.
Diagram key: **Fig n.m** = figure in the book, **slide chX pN** = project slide PDF page.

---

### 2019-Q9a  [5 marks]
> **Question (as printed):** "Do you consider user interface to be an essential component of OS. Why or why not?"

**Answer (verdict first, then both sides, then conclusion).**

**Verdict.** The user interface is essential for *using* a computer, but it is not an essential part of the *kernel*. It is an important, replaceable system program that sits on top of the OS.

**Why it is NOT essential to the OS proper**
- The kernel is the one program running at all times; its real job is resource management and protection (§1.1.3). The user interface is a user-mode program outside it.
- A UNIX shell is an ordinary program. The command `rm file.txt` just makes the shell load a file called `rm` and run it. The same Linux kernel runs with bash, csh, KDE or GNOME unchanged (§2.2.1, §2.2.2).
- Some systems have little or no user view: embedded controllers in cars and appliances run without user intervention, and servers run headless (§1.1.1).
- The book states that the user interface is substantially removed from the actual system structure, so designing a good one is not a direct function of the OS (§2.2.4).

**Why it IS essential in practice**
- On PCs and laptops the OS is designed mainly for ease of use (§1.1.1). Without a CLI, GUI or touch interface, no user could request any OS service.
- "User interface" is the first service listed in §2.1 (services that help the user).
- Mobile OSs (iOS, Android) ship the touch interface and middleware as part of the OS (§1.1.3).

**Conclusion.** Not an integral part of the kernel, but an indispensable part of the complete OS as the user sees it.

**Draw:** Fig 1.1 (user → application programs → OS → hardware), marking the shell/GUI as part of the application/system-programs layer. Also slide ch2-sys_calls p12 (traditional UNIX structure: shells and commands sit above the system-call interface).

**Slide images (from the project slides):**

![ch2-sys_calls p12](../images/ch2-sys_calls_p12.png)

---
### 2019-Q10a-i  [5 marks]
> **Question (as printed, part a):** "What are meant by *resources* of a computer system? What is *system call*?"
> *(This ID answers the first sentence: resources. The system call sentence is answered under 2019-Q10a-ii in Chapter 2.)*

**Answer.**
A *resource* is anything a program needs in order to run that is limited and must therefore be managed and shared. The OS is the resource manager (§1.5).

| Type | Examples |
|---|---|
| CPU time | processor cores / cycles |
| Main memory | RAM space for code, data, stack |
| Secondary storage | disk space, files |
| I/O devices | keyboard, display, printer, USB, network adapter |
| Logical (software) resources | files, semaphores/locks, buffers, process-table entries, network bandwidth |

**Classification.** Preemptible (CPU, memory) versus non-preemptible (a printer mid-job); sharable (read-only file) versus exclusive (printer); reusable (memory) versus consumable (messages).

**How the OS manages them (§1.5, §2.1):** process management and CPU scheduling; memory management; file-system and mass-storage management; I/O-system management through device drivers; plus logging for accounting and protection of every access. Facing many conflicting requests, the OS decides allocation so that the system is used efficiently and fairly (§1.1.2).

**Draw:** Fig 1.2 (CPU, memory, device controllers on a common bus) with each box labelled as a resource.

---

### 2021-Q7a  [5 marks]
> **Question (as printed):** "How do you like to describe the working of an operating system?"

**Answer.** Describe the OS as an *interrupt-driven resource manager* in four steps.

1. **Start-up.** On power-on the bootstrap program (in firmware) initialises CPU registers, device controllers and memory, then locates the kernel, loads it into memory and starts it. The kernel then starts system daemons (on Linux, `systemd`). After this the system sits waiting for events (§1.4).
2. **Event driven.** Events arrive as interrupts (hardware) or traps (software-generated: errors such as divide-by-zero, or a system call). The CPU jumps through the interrupt vector to the matching service routine, then resumes (§1.2.1).
3. **Protection by dual mode.** A mode bit distinguishes user mode (1) from kernel mode (0). Privileged instructions (I/O control, timer, interrupt management) run only in kernel mode. A system call traps into kernel mode, the kernel checks parameters, performs the service and returns to user mode (§1.4.2, Fig 1.13). A timer interrupt guarantees the OS regains the CPU from any program in an infinite loop (§1.4.3).
4. **Resource management and services.** It schedules the CPU among processes (multiprogramming/time sharing), allocates memory, manages files and disks, drives I/O devices, communicates between processes, detects errors, logs usage and enforces protection and security (§1.5, §2.1).

**Draw:** Fig 1.13 (user ↔ kernel transition with mode bit) and Fig 1.3 (interrupt timeline). Optional: Fig 2.1 (view of OS services).

**Slide images (from the project slides):**

![ch2-sys_calls p14](../images/ch2-sys_calls_p14.png)

---
### 2021-Q8a  [5 marks]
> **Question (as printed, part a):** "What are the resources of a computer system?"

**Answer.**
A computer system's resources are the hardware and software facilities that programs compete for. The OS acts as their manager and allocator (§1.5).

1. **Processor (CPU) time.** Allocated by the CPU scheduler to one process at a time per core.
2. **Main memory.** Space for programs and data; the OS tracks which parts are in use and by whom (memory management).
3. **Secondary storage.** Disk space and the files stored on it, managed by the file system and mass-storage manager.
4. **I/O devices.** Keyboards, displays, printers, USB drives, network adapters, each driven through a device controller and driver.
5. **Software/logical resources.** Files, locks and semaphores, buffers, process control blocks, network bandwidth.

**Why they must be managed.** Many processes run concurrently and request the same resources, so the OS must allocate them efficiently and fairly (§1.1.2), keep one process from interfering with another (protection), and record usage (logging/accounting, §2.1). CPU and memory have special allocation code (scheduling, paging); I/O devices use general request/release code.

**Draw:** Fig 1.2 (typical PC: CPU, memory, controllers, bus).

---

### 2022-Q1  [1 mark, MCQ]
> **Question (as printed):** "Some of the important functions of OS are: a) Scheduling  b) Deadlock detection  c) Security  d) All of the above"

**Answer: (d) All of the above.**
- Scheduling: the OS decides which process gets the CPU (CPU-scheduling routines, §2.1, Ch 5).
- Deadlock detection: the OS can run detection/recovery algorithms for resource deadlocks (Ch 8).
- Security: it authenticates users and protects resources from invalid access (§2.1 protection and security, Ch 16–17).

---

### 2022-Q2  [1 mark, MCQ]
> **Question (as printed):** "What is GUI?  a) User interface  b) Initialisation program of OS  c) Interface between OS processes  d) None of the above"

**Answer: (a) User interface.**
GUI = graphical user interface: a mouse-driven window-and-menu system with a desktop metaphor, where icons stand for programs, files and folders and clicking invokes them (§2.2.2). First seen on the Xerox Alto (1973), popularised by Macintosh; on Linux, KDE and GNOME are examples.
Why not the others: (b) describes the bootstrap program; (c) describes inter-process communication.

---

### 2023-Q1A  [3+2 = 5 marks]
> **Question (as printed):** "How do you visualise operating system as resource allocator? Do you consider user interface to be an integral part of an operating system? Why or why not?"

**Part 1 – OS as resource allocator (3 marks).**
From the computer's point of view the OS is the program most intimately involved with the hardware (§1.1.2). A computer has many resources (CPU time, memory space, storage space, I/O devices). Several programs and users request them at once and the requests may conflict. The OS acts as the manager: it decides how to allocate each resource to specific programs and users so the system runs efficiently and fairly.

| Resource | Allocation mechanism |
|---|---|
| CPU | CPU scheduler / dispatcher |
| Memory | allocation, paging/segmentation, swapping |
| Disk, files | file system, space allocation |
| Devices | device queues, drivers, request/release |

Closely related is the *control program* view: the OS controls user programs and I/O devices to prevent errors and improper use. It also logs usage for accounting.

**Part 2 – Is the user interface integral? (2 marks).**
No for the kernel, yes for usability. The interface (CLI shell, GUI, touch screen) is a user-level program; the same kernel runs with different shells and desktops, and embedded or server systems have little or no user interface (§2.2.4, §1.1.1). Yet for a desktop or mobile user it is the only way to reach OS services, so it is an essential part of the complete OS product (§1.1.3).

**Draw:** Fig 1.1 plus a small table of resource → manager.

---

### 2024-Q1A-i  [5 marks, first half of A]
> **Question (as printed, part A):** "How will you map operating system to a computer system? How does microkernel differ from monolithic kernel?"
> *(This ID answers the first sentence. The microkernel/monolithic sentence is answered under 2024-Q1A-ii in Chapter 2.)*

**Interpretation (state this in the exam).** "Map the OS to the computer system" = show where the OS sits relative to the hardware and the user, and which OS component manages which hardware resource.

**Layered position (Fig 1.1).** Hardware (CPU, memory, I/O devices) → operating system (kernel, plus system programs and middleware) → application programs → user. The OS is the only layer that talks directly to the hardware; applications reach it through system calls.

**Mapping of hardware to OS components**

| Hardware | Managed by OS component |
|---|---|
| CPU | process management and CPU scheduler |
| Main memory | memory manager (allocation, paging, protection) |
| Disk / SSD | file system and mass-storage manager |
| I/O devices and controllers | device drivers and I/O subsystem |
| Network adapter | networking stack |
| Mode bit, timer, base/limit registers | protection and control (dual-mode operation) |

**How the mapping comes alive.** At boot the bootstrap program loads the kernel into main memory; the kernel stays resident and runs in kernel mode, while user programs run in user mode and enter the kernel only through system calls, traps or interrupts (§1.4).

**Draw:** Fig 1.1 and Fig 1.2 side by side.
