# Wave 4 - Unix Case Study (tag U): 9 questions, newest paper first

**Chapter:** Unix case study. **Book:** Silberschatz 10e Appendix C *BSD UNIX* (§C.2 design principles, §C.3 programmer interface / kernel layering, §C.5 process management, §C.6 memory management, §C.7 file system: blocks and fragments, inodes, directories, disk structures, layout and allocation, §C.8 I/O system) and Ch14 §14.4.3 (combined scheme, Fig 14.8). **Slide decks:** `ch11-unix_kernel.pdf` (kernel architecture, file-system layout, inode; follows Bach, *The Design of the UNIX Operating System*) and `ch12-file_system.pdf` (slide 28 combined scheme).

**Terminology used.** The decks use Bach's vocabulary (boot block, super block, inode list, data blocks, disk inode, in-core inode, 13-entry address table with 10 direct blocks). The book's Appendix C is BSD (cylinder groups, 15-entry table with 12 direct blocks, symbolic links and sockets as file types). Answers use the deck terms and say where BSD differs. Facts that are in the decks/Bach but not in Silberschatz are labelled "Bach" or "standard UNIX knowledge".

**Numbers** (maximum file size) were computed in `scripts/wave4_unix_verify.py` (output: `wave4_unix_verify_output.txt`).

Order: 2025 -> 2024 -> 2023 -> 2022 -> 2019. IDs: 2025-Q9a, 2025-Q9b, 2024-Q1E, 2023-Q1F, 2023-Q10a-ii, 2023-Q10b-ii, 2022-Q36, 2019-Q9c, 2019-Q10c.

---

## 2025
### 2025-Q9a  [part of Q9 = 10 marks (9a + 9b, Group E, answer any one question)]
> **Question (as printed):** "a. What are the different types of inodes in Unix? What are their respective contents?"

An **inode** (index node) is the on-disk record, one per file, that stores everything the system needs to know about the file *except its name and its data*: who owns it, its type, permissions, times, number of links, size, and the table of disk-block addresses where its data lives. The name is kept in a directory entry (file name -> inode number); the kernel follows that number into the inode list, reads the inode and from it reaches the data blocks. So the inode, not the file name, is the file's real identity in UNIX (Silberschatz 10e, §C.7.2: a file is represented by an inode; the name comes from "index node").

**Types of inodes.** The type of an inode is the *file type* recorded in the inode. The inode layout is the same for every type, but what the address table points to (or holds) differs (Bach; Silberschatz 10e §C.7.2-C.7.3 for the BSD types):

| Inode type | What the inode / its data blocks contain |
|---|---|
| **Regular (plain) file** | the common fields below plus the table of 13 block addresses (10 direct, single, double, triple indirect); the data blocks hold the file's bytes - UNIX imposes no structure on them |
| **Directory** | same inode fields, type = directory; the data blocks hold the directory entries (inode number + file name). V7: 16-byte entries (2 bytes inode number, 14 bytes name); BSD: variable-length entries, names up to 255 bytes, `.` and `..` first (§C.7.3). Only the type field distinguishes it from a plain file |
| **Character special file** (e.g. terminal, printer, `/dev/null`) | no data blocks; the inode records the *major* and *minor* device numbers (device class and driver / unit) instead of disk addresses. The kernel sees the type and calls the character-device driver (§C.7.3, §C.8) |
| **Block special file** (e.g. disk, tape) | likewise no data blocks; the inode holds the major and minor numbers of a block device, and I/O goes through the buffer cache and the block driver (§C.8) |
| **FIFO (named pipe)** | an inode with a data area used as a pipe; only direct blocks are used (small buffer), and the read/write positions are tracked while it is open (Bach) |
| **Symbolic link** (BSD) | the data holds the path name that the link points to; the kernel restarts the name search with that path (§C.7.3) |
| **Socket** (BSD) | type recorded in the inode; a local-name endpoint for communication (§C.7.2, §C.9.1) |
| **Free inode** | type 0: the inode is unused (Bach) |

**Contents common to all types.**

**Contents of the disk inode** (Bach, *Design of the UNIX Operating System*, and lecture deck ch11 slide 27; Silberschatz 10e §C.7.2, Fig. C.7 / Fig. 14.8 for the BSD form).

The *disk inode* is the permanent copy of an inode, stored in the inode list on disk. It contains:

| # | Field | What it records |
|---|---|---|
| 1 | File owner identifier | user ID (UID) and group ID (GID) of the owner |
| 2 | File type | regular file, directory, character special (device), block special (device), FIFO (pipe); a free inode has type 0. BSD also has symbolic link and socket |
| 3 | File access permissions | read / write / execute bits for owner, group and others (plus the set-UID, set-GID and sticky bits) |
| 4 | File access times | time of last access, time of last modification of the data, time the inode itself was last changed |
| 5 | Number of links | number of directory entries (hard links) that name this inode; the file is removed when it reaches 0 |
| 6 | Table of contents of disk addresses | 13 block addresses: 10 **direct** blocks, 1 **single indirect**, 1 **double indirect**, 1 **triple indirect** |
| 7 | File size | size of the file in bytes |

- The book's BSD inode (Fig. C.7) shows the same information as *mode, owners (2), timestamps (3), size, block count* followed by **15** block pointers: **12 direct** + single + double + triple indirect (§C.7.2). So the number of direct pointers is 10 in Bach / the deck and 12 in BSD; the idea is identical.
- Not stored in the disk inode: the **file name** (it is in the directory entry), the file data itself, and the inode number (it is implicit in the inode's position in the inode list).

*Draw/refer:* ch11-unix_kernel slide 29 (inode with direct0..direct9, single, double and triple indirect pointers leading to data blocks).

![ch11-unix_kernel p29 - structure of a regular file: inode with direct0..direct9, single, double and triple indirect pointers](../images/ch11-unix_kernel_p29.png)

**If "types of inodes" is read as the two forms of an inode** (disk inode and in-core inode): the *disk inode* has the contents listed above; the *in-core inode* is the copy the kernel makes in memory when the file is used, and it holds all the disk-inode fields plus the following extra fields (Bach; lecture deck ch11 slide 28):

| Extra field in the in-core inode | Why the kernel needs it |
|---|---|
| **Status** of the in-core inode: locked; a process is waiting for it to be unlocked; in-core copy differs from the disk inode (inode changed); in-core file data differs from disk; the file is a mount point | to serialise access to the inode and to know whether it must be written back |
| **Logical device number** of the file system that contains the file | a disk inode lives on one particular device; once copied to memory it must remember which one |
| **Inode number** | on disk the number is implicit (the inode's position in the inode list); the in-core copy has no position, so the number is stored |
| **Pointers to other in-core inodes** (hash queue and free list) | to find an inode quickly by (device, inode number) and to reuse unused entries |
| **Reference count** | number of active references (open-file-table entries) to the inode; when it falls to 0 the entry can be moved to the free list and, if modified, written back (the book also names the reference count as the extra in-core field, §C.7.4) |

### 2025-Q9b  [part of Q9 = 10 marks (9a + 9b, Group E, answer any one question)]
> **Question (as printed):** "b. With the help of the block diagram of the Unix kernel architecture, mention the subsystems."

![ch11-unix_kernel p3 - UNIX kernel architecture: user level, kernel level, hardware level](../images/ch11-unix_kernel_p03.png)

*(Block diagram: lecture deck ch11 slide 3, after Bach. The book's own layered picture is Fig. C.2, §C.3: everything below the system-call interface and above the hardware is the kernel.)*

**Three levels.** *User level* (user programs and libraries), *kernel level* (the operating system proper) and *hardware level*. Programs reach the kernel only through the **system call interface**; the kernel reaches the machine only through **hardware control**. Libraries (C library) wrap system calls so that a library function call becomes a trap into kernel mode.

**Subsystems and modules shown in the diagram**

| Part of the diagram | Role |
|---|---|
| **System call interface** | the boundary between user programs and the kernel: open, close, read, write, stat, chmod ... go to the file subsystem; fork, exec, exit, wait, signal, brk ... go to the process control subsystem. A system call switches the process from user mode to kernel mode |
| **File subsystem** | manages files: allocates file space, administers free space, controls access to files and retrieves data for users. It talks to the process control subsystem when a program is loaded for `exec` |
| - **Buffer cache** | a pool of kernel buffers between the file subsystem and block devices; it caches disk blocks to cut disk traffic and regulates the flow of data between kernel and secondary storage (§C.8 block buffer cache) |
| - **Device drivers: character and block** | the file subsystem reaches the hardware through drivers. *Block* drivers (disks, tapes) are used through the buffer cache; *character* (raw) drivers (terminals, printers, and block devices accessed in raw mode) transfer data directly without the buffer cache (§C.8) |
| **Process control subsystem** | creation and termination of processes, process synchronisation and scheduling, and memory for processes. It contains: |
| - **Inter-process communication (IPC)** | pipes, signals, messages, shared memory (and sockets in BSD, §C.9) |
| - **Scheduler** | decides which ready process gets the CPU next (priority-based, §C.5) |
| - **Memory management** | allocates main memory to processes: swapping and paging / demand paging (§C.6) |
| **Hardware control** | the lowest kernel layer: handles interrupts from devices and communicates with the machine hardware; the device drivers and the process-control subsystem sit above it |

**Interactions (arrows in the figure).** User programs and libraries enter the kernel at the system call interface; the system call interface feeds both the file subsystem and the process control subsystem; those two subsystems interact with each other (loading an executable, `fork`/`exec`); the file subsystem uses the buffer cache and the drivers; both drivers and process control use hardware control.

*Draw/refer:* ch11-unix_kernel slide 3 (reproduce the boxes in this order: user program/library; dashed line; system call interface; file subsystem with buffer cache above character|block device drivers on the left, process control subsystem with IPC / scheduler / memory management on the right; hardware control; dashed line; hardware).

---

## 2024
### 2024-Q1E  [10 marks (Group A, compulsory Q1; part E)]
> **Question (as printed):** "E) How is filesystem organized in Unix? What is inode (Unix) and what are its contents?"

**Part 1 - How is the file system organised in Unix?**

**Organisation (logical view).** The UNIX file system is a single hierarchical (multilevel) tree of files and directories, with the root directory `/` at the top. A directory is just a file whose data blocks hold entries of the form (inode number, file name); the first two entries of every directory are `.` and `..`. A path name is turned into an inode by searching directory after directory from the root (or the current directory), one component at a time (Silberschatz 10e, §C.2, §C.7.3). A physical disk is split into partitions; each partition holds one file system, and other file systems are *mounted* into the root tree (§C.7.5).

**Layout (physical view on a disk partition).** A file system is a sequence of logical blocks (512, 1024 bytes etc.) arranged as four regions (Bach; lecture deck ch11 slides 4-9):

| Boot block | Super block | Inode list | Data blocks |
|---|---|---|---|

**Region 1 - Boot block.** The beginning of the file system, typically the first sector. It holds the bootstrap code that is read into the machine to load and initialise the operating system (the book: the first sector of the logical device, possibly with a primary bootstrap program, §C.7.5). Only one file system needs a usable boot block, but every file system reserves the block.

**Region 2 - Super block.** Follows the boot block and is followed by the inode list.

**Super block (superblock).** The second block of a UNIX file system. It *describes the state of the file system*: how big it is, how many files it can store, and where the free space is (lecture deck ch11 slides 6-7; Bach). Contents:
- size of the file system
- number of free blocks in the file system
- list of free blocks available in the file system (a partial list held in the superblock)
- index of the next free block in the free-block list
- size of the inode list
- number of free inodes in the file system
- list of free inodes in the file system (a partial list)
- index of the next free inode in the free-inode list
- lock fields for the free-block list and the free-inode list
- a flag saying that the superblock has been modified

For speed the kernel keeps a copy of the superblock of every mounted file system in memory and writes it back to disk periodically (the `sync` call; the book gives a 30-second period for the update program, §C.7.7). A crash between two updates therefore leaves the on-disk free list out of date. In BSD the superblock holds the *static* parameters (total size, block and fragment sizes, allocation-policy parameters, §C.7.5) and is replicated in every cylinder group so that it can be recovered from any copy (§C.7.7).

**Region 3 - Inode list.** An array of inodes that follows the super block. There is one inode for every file; the inode number is the index into this array, and the inode is how the kernel maps a file to its disk blocks (the inode list also keeps track of the directory structure, because directories are files with inodes). The size of the list is fixed when the file system is created.

**Region 4 - Data blocks.** They start where the inode list ends and contain the file data, the contents of directories and the indirect (index) blocks. An allocated data block belongs to one and only one file in the file system.

**Book / BSD difference (§C.7.5-C.7.7).** The book describes the Version 7 layout in the same way (a single superblock, then the inode array, then data blocks). 4.2BSD's Fast File System divides the partition into **cylinder groups**; each group has its own copy of the superblock, a *cylinder block* (bit maps of free blocks, fragments and inodes), an array of inodes and data blocks (Fig. C.10), so that a file's inode and data stay close together and one head crash cannot destroy all headers.

**In memory** the kernel adds three tables: the per-process file-descriptor table, the system-wide open file table (file offset, access mode, reference count) and the in-core inode table (Silberschatz Fig. C.8; deck slides 10-12, 28).

*Draw/refer:* ch11-unix_kernel slide 4 (four adjacent boxes: Boot Block, Super Block, Inode List, Data Blocks).

![ch11-unix_kernel p4 - UNIX file-system layout: boot block, super block, inode list, data blocks](../images/ch11-unix_kernel_p04.png)

**Part 2 - What is an inode?**

An **inode** (index node) is the on-disk record, one per file, that stores everything the system needs to know about the file *except its name and its data*: who owns it, its type, permissions, times, number of links, size, and the table of disk-block addresses where its data lives. The name is kept in a directory entry (file name -> inode number); the kernel follows that number into the inode list, reads the inode and from it reaches the data blocks. So the inode, not the file name, is the file's real identity in UNIX (Silberschatz 10e, §C.7.2: a file is represented by an inode; the name comes from "index node").

**Part 3 - What are its contents?**

**Contents of the disk inode** (Bach, *Design of the UNIX Operating System*, and lecture deck ch11 slide 27; Silberschatz 10e §C.7.2, Fig. C.7 / Fig. 14.8 for the BSD form).

The *disk inode* is the permanent copy of an inode, stored in the inode list on disk. It contains:

| # | Field | What it records |
|---|---|---|
| 1 | File owner identifier | user ID (UID) and group ID (GID) of the owner |
| 2 | File type | regular file, directory, character special (device), block special (device), FIFO (pipe); a free inode has type 0. BSD also has symbolic link and socket |
| 3 | File access permissions | read / write / execute bits for owner, group and others (plus the set-UID, set-GID and sticky bits) |
| 4 | File access times | time of last access, time of last modification of the data, time the inode itself was last changed |
| 5 | Number of links | number of directory entries (hard links) that name this inode; the file is removed when it reaches 0 |
| 6 | Table of contents of disk addresses | 13 block addresses: 10 **direct** blocks, 1 **single indirect**, 1 **double indirect**, 1 **triple indirect** |
| 7 | File size | size of the file in bytes |

- The book's BSD inode (Fig. C.7) shows the same information as *mode, owners (2), timestamps (3), size, block count* followed by **15** block pointers: **12 direct** + single + double + triple indirect (§C.7.2). So the number of direct pointers is 10 in Bach / the deck and 12 in BSD; the idea is identical.
- Not stored in the disk inode: the **file name** (it is in the directory entry), the file data itself, and the inode number (it is implicit in the inode's position in the inode list).

*Draw/refer:* ch11-unix_kernel slide 29 (inode with direct0..direct9, single, double and triple indirect pointers leading to data blocks).

---

## 2023
### 2023-Q1F  [3 marks (Group A, compulsory Q1; part F)]
> **Question (as printed):** "F) Why does an In-core inode (Unix) have additional information than the corresponding disk inode? What is Superblock (Unix)?"

**Part 1 - Why does the in-core inode have additional information?**

The **disk inode** is the *static, permanent* form of the inode: it lives in the inode list on disk and holds only what has to survive on disk (owner, type, permissions, times, links, address table, size). When a process opens a file the kernel reads the disk inode into the **in-core inode table** in main memory. In memory the inode is a *live* object shared by processes: it has to be locked, found quickly, counted and written back, and it no longer has a position in the inode list. That bookkeeping is the "additional information": the in-core inode contains every field of the disk inode **plus** the following (Bach; lecture deck ch11 slide 28):

| Extra field in the in-core inode | Why the kernel needs it |
|---|---|
| **Status** of the in-core inode: locked; a process is waiting for it to be unlocked; in-core copy differs from the disk inode (inode changed); in-core file data differs from disk; the file is a mount point | to serialise access to the inode and to know whether it must be written back |
| **Logical device number** of the file system that contains the file | a disk inode lives on one particular device; once copied to memory it must remember which one |
| **Inode number** | on disk the number is implicit (the inode's position in the inode list); the in-core copy has no position, so the number is stored |
| **Pointers to other in-core inodes** (hash queue and free list) | to find an inode quickly by (device, inode number) and to reuse unused entries |
| **Reference count** | number of active references (open-file-table entries) to the inode; when it falls to 0 the entry can be moved to the free list and, if modified, written back (the book also names the reference count as the extra in-core field, §C.7.4) |

**Part 2 - What is the superblock?**

**Super block (superblock).** The second block of a UNIX file system. It *describes the state of the file system*: how big it is, how many files it can store, and where the free space is (lecture deck ch11 slides 6-7; Bach). Contents:
- size of the file system
- number of free blocks in the file system
- list of free blocks available in the file system (a partial list held in the superblock)
- index of the next free block in the free-block list
- size of the inode list
- number of free inodes in the file system
- list of free inodes in the file system (a partial list)
- index of the next free inode in the free-inode list
- lock fields for the free-block list and the free-inode list
- a flag saying that the superblock has been modified

For speed the kernel keeps a copy of the superblock of every mounted file system in memory and writes it back to disk periodically (the `sync` call; the book gives a 30-second period for the update program, §C.7.7). A crash between two updates therefore leaves the on-disk free list out of date. In BSD the superblock holds the *static* parameters (total size, block and fragment sizes, allocation-policy parameters, §C.7.5) and is replicated in every cylinder group so that it can be recovered from any copy (§C.7.7).

### 2023-Q10a-ii  [Q10 = 4 marks in total (Group F, answer any one of Q10; this part is the second sentence of 10a)]
> **Question (as printed):** "a) What are the possible drawbacks of monolithic kernel? Give an idea about the maximum size of a file in Unix."

*(This entry answers "Give an idea about the maximum size of a file in Unix"; the monolithic-kernel part is the Chapter 2 question.)*

**Printed question gives no numbers**, so the standard UNIX assumptions are used and several variants are shown (computed in `scripts/wave4_unix_verify.py`).

**Mechanism (Silberschatz 10e §14.4.3 combined scheme, Fig 14.8; Fig C.7).** The inode keeps a fixed table of block addresses: some **direct** pointers (data blocks), then one **single**, one **double** and one **triple indirect** pointer. With block size *B* and pointer size *P*, an index block holds N = B/P pointers, so

**Max file size = (D + N + N^2 + N^3) x B**, where D = number of direct pointers.

| Variant | B | P | N | D | direct | single | double | triple | **Maximum** |
|---|---|---|---|---|---|---|---|---|---|
| **A (standard, Bach / deck: 10 direct)** | 1 KB | 4 B | 256 | 10 | 10 KB | 256 KB | 64 MB | 16 GB | **17,247,250,432 B = 16.06 GiB (about 16 GB)** |
| B (larger blocks, 10 direct) | 4 KB | 4 B | 1,024 | 10 | 40 KB | 4 MB | 4 GB | 4 TB | 4,402,345,713,664 B = 4.004 TiB (about 4 TB) |
| C (book: 12 direct, 4 KB blocks) | 4 KB | 4 B | 1,024 | 12 | 48 KB | 4 MB | 4 GB | 4 TB | 4,402,345,721,856 B = 4.004 TiB (about 4 TB) |

Variant A in blocks: 10 + 256 + 65,536 + 16,777,216 = 16,843,018 data blocks. A byte is reached with 1 disk access through a direct pointer (the inode is already in memory while the file is open), 2 through the single indirect, 3 through the double and 4 through the triple indirect block.

**Practical limit.** The pointer scheme alone allows 16 GB (A) or 4 TB (B, C), but the size / offset of a file is kept in a **32-bit** field, so the file size cannot exceed 2^32 bytes = 4 GiB (the book gives the actual maximum as 2^32 - 1 bytes because file offsets are signed integers); the book makes the same point for 4.2BSD: direct + single + double indirection already give 4,299,210,752 bytes, which exceeds 2^32, so the triple indirect pointer is never needed (§C.7.2). Modern systems with 64-bit file pointers (§14.4.3) lift this limit to exabytes. *(The 32-bit size field in Bach's inode is standard UNIX knowledge; the 2^32 limit for BSD is in the book.)*

**Short exam answer.** With 10 direct, single, double and triple indirect pointers and 1 KB blocks / 4-byte pointers the maximum is 10 KB + 256 KB + 64 MB + 16 GB, roughly **16 GB**; with 4 KB blocks it is roughly 4 TB; in a 32-bit-size-field implementation the file size is further capped at 4 GB.

*Draw/refer:* ch11-unix_kernel slide 29 (inode with direct0-9, single, double, triple indirect) and ch12-file_system slide 28 (combined scheme: UNIX UFS, 4 KB blocks, 32-bit addresses).
### 2023-Q10b-ii  [Q10 = 4 marks in total (Group F, answer any one of Q10; this part is the second sentence of 10b)]
> **Question (as printed):** "b) How does microkernel work? How is file system organised in Unix?"

*(This entry answers "How is file system organised in Unix?"; the microkernel part is the Chapter 2 question.)*

**Organisation (logical view).** The UNIX file system is a single hierarchical (multilevel) tree of files and directories, with the root directory `/` at the top. A directory is just a file whose data blocks hold entries of the form (inode number, file name); the first two entries of every directory are `.` and `..`. A path name is turned into an inode by searching directory after directory from the root (or the current directory), one component at a time (Silberschatz 10e, §C.2, §C.7.3). A physical disk is split into partitions; each partition holds one file system, and other file systems are *mounted* into the root tree (§C.7.5).

**Layout (physical view on a disk partition).** A file system is a sequence of logical blocks (512, 1024 bytes etc.) arranged as four regions (Bach; lecture deck ch11 slides 4-9):

| Boot block | Super block | Inode list | Data blocks |
|---|---|---|---|

**Region 1 - Boot block.** The beginning of the file system, typically the first sector. It holds the bootstrap code that is read into the machine to load and initialise the operating system (the book: the first sector of the logical device, possibly with a primary bootstrap program, §C.7.5). Only one file system needs a usable boot block, but every file system reserves the block.

**Region 2 - Super block.** Follows the boot block and is followed by the inode list.

**Super block (superblock).** The second block of a UNIX file system. It *describes the state of the file system*: how big it is, how many files it can store, and where the free space is (lecture deck ch11 slides 6-7; Bach). Contents:
- size of the file system
- number of free blocks in the file system
- list of free blocks available in the file system (a partial list held in the superblock)
- index of the next free block in the free-block list
- size of the inode list
- number of free inodes in the file system
- list of free inodes in the file system (a partial list)
- index of the next free inode in the free-inode list
- lock fields for the free-block list and the free-inode list
- a flag saying that the superblock has been modified

For speed the kernel keeps a copy of the superblock of every mounted file system in memory and writes it back to disk periodically (the `sync` call; the book gives a 30-second period for the update program, §C.7.7). A crash between two updates therefore leaves the on-disk free list out of date. In BSD the superblock holds the *static* parameters (total size, block and fragment sizes, allocation-policy parameters, §C.7.5) and is replicated in every cylinder group so that it can be recovered from any copy (§C.7.7).

**Region 3 - Inode list.** An array of inodes that follows the super block. There is one inode for every file; the inode number is the index into this array, and the inode is how the kernel maps a file to its disk blocks (the inode list also keeps track of the directory structure, because directories are files with inodes). The size of the list is fixed when the file system is created.

**Region 4 - Data blocks.** They start where the inode list ends and contain the file data, the contents of directories and the indirect (index) blocks. An allocated data block belongs to one and only one file in the file system.

**Book / BSD difference (§C.7.5-C.7.7).** The book describes the Version 7 layout in the same way (a single superblock, then the inode array, then data blocks). 4.2BSD's Fast File System divides the partition into **cylinder groups**; each group has its own copy of the superblock, a *cylinder block* (bit maps of free blocks, fragments and inodes), an array of inodes and data blocks (Fig. C.10), so that a file's inode and data stay close together and one head crash cannot destroy all headers.

**In memory** the kernel adds three tables: the per-process file-descriptor table, the system-wide open file table (file offset, access mode, reference count) and the in-core inode table (Silberschatz Fig. C.8; deck slides 10-12, 28).

*Draw/refer:* ch11-unix_kernel slide 4 (four adjacent boxes: Boot Block, Super Block, Inode List, Data Blocks).

---

## 2022
### 2022-Q36  [2 marks (Section 6, CO6)]
> **Question (as printed):** "What is inode?"

An **inode** (index node) is the on-disk record, one per file, that stores everything the system needs to know about the file *except its name and its data*: who owns it, its type, permissions, times, number of links, size, and the table of disk-block addresses where its data lives. The name is kept in a directory entry (file name -> inode number); the kernel follows that number into the inode list, reads the inode and from it reaches the data blocks. So the inode, not the file name, is the file's real identity in UNIX (Silberschatz 10e, §C.7.2: a file is represented by an inode; the name comes from "index node").

---

## 2019
### 2019-Q9c  [5 marks (Group D, Q9; part c)]
> **Question (as printed):** "c) What are the contents of *disk inode* in Unix?"

**Contents of the disk inode** (Bach, *Design of the UNIX Operating System*, and lecture deck ch11 slide 27; Silberschatz 10e §C.7.2, Fig. C.7 / Fig. 14.8 for the BSD form).

The *disk inode* is the permanent copy of an inode, stored in the inode list on disk. It contains:

| # | Field | What it records |
|---|---|---|
| 1 | File owner identifier | user ID (UID) and group ID (GID) of the owner |
| 2 | File type | regular file, directory, character special (device), block special (device), FIFO (pipe); a free inode has type 0. BSD also has symbolic link and socket |
| 3 | File access permissions | read / write / execute bits for owner, group and others (plus the set-UID, set-GID and sticky bits) |
| 4 | File access times | time of last access, time of last modification of the data, time the inode itself was last changed |
| 5 | Number of links | number of directory entries (hard links) that name this inode; the file is removed when it reaches 0 |
| 6 | Table of contents of disk addresses | 13 block addresses: 10 **direct** blocks, 1 **single indirect**, 1 **double indirect**, 1 **triple indirect** |
| 7 | File size | size of the file in bytes |

- The book's BSD inode (Fig. C.7) shows the same information as *mode, owners (2), timestamps (3), size, block count* followed by **15** block pointers: **12 direct** + single + double + triple indirect (§C.7.2). So the number of direct pointers is 10 in Bach / the deck and 12 in BSD; the idea is identical.
- Not stored in the disk inode: the **file name** (it is in the directory entry), the file data itself, and the inode number (it is implicit in the inode's position in the inode list).

*Draw/refer:* ch11-unix_kernel slide 29 (inode with direct0..direct9, single, double and triple indirect pointers leading to data blocks).

---
### 2019-Q10c  [5 marks (Group D, Q10; part c)]
> **Question (as printed):** "c) What is the *File system layout* in Unix?"

**Organisation (logical view).** The UNIX file system is a single hierarchical (multilevel) tree of files and directories, with the root directory `/` at the top. A directory is just a file whose data blocks hold entries of the form (inode number, file name); the first two entries of every directory are `.` and `..`. A path name is turned into an inode by searching directory after directory from the root (or the current directory), one component at a time (Silberschatz 10e, §C.2, §C.7.3). A physical disk is split into partitions; each partition holds one file system, and other file systems are *mounted* into the root tree (§C.7.5).

**Layout (physical view on a disk partition).** A file system is a sequence of logical blocks (512, 1024 bytes etc.) arranged as four regions (Bach; lecture deck ch11 slides 4-9):

| Boot block | Super block | Inode list | Data blocks |
|---|---|---|---|

**Region 1 - Boot block.** The beginning of the file system, typically the first sector. It holds the bootstrap code that is read into the machine to load and initialise the operating system (the book: the first sector of the logical device, possibly with a primary bootstrap program, §C.7.5). Only one file system needs a usable boot block, but every file system reserves the block.

**Region 2 - Super block.** Follows the boot block and is followed by the inode list.

**Super block (superblock).** The second block of a UNIX file system. It *describes the state of the file system*: how big it is, how many files it can store, and where the free space is (lecture deck ch11 slides 6-7; Bach). Contents:
- size of the file system
- number of free blocks in the file system
- list of free blocks available in the file system (a partial list held in the superblock)
- index of the next free block in the free-block list
- size of the inode list
- number of free inodes in the file system
- list of free inodes in the file system (a partial list)
- index of the next free inode in the free-inode list
- lock fields for the free-block list and the free-inode list
- a flag saying that the superblock has been modified

For speed the kernel keeps a copy of the superblock of every mounted file system in memory and writes it back to disk periodically (the `sync` call; the book gives a 30-second period for the update program, §C.7.7). A crash between two updates therefore leaves the on-disk free list out of date. In BSD the superblock holds the *static* parameters (total size, block and fragment sizes, allocation-policy parameters, §C.7.5) and is replicated in every cylinder group so that it can be recovered from any copy (§C.7.7).

**Region 3 - Inode list.** An array of inodes that follows the super block. There is one inode for every file; the inode number is the index into this array, and the inode is how the kernel maps a file to its disk blocks (the inode list also keeps track of the directory structure, because directories are files with inodes). The size of the list is fixed when the file system is created.

**Region 4 - Data blocks.** They start where the inode list ends and contain the file data, the contents of directories and the indirect (index) blocks. An allocated data block belongs to one and only one file in the file system.

**Book / BSD difference (§C.7.5-C.7.7).** The book describes the Version 7 layout in the same way (a single superblock, then the inode array, then data blocks). 4.2BSD's Fast File System divides the partition into **cylinder groups**; each group has its own copy of the superblock, a *cylinder block* (bit maps of free blocks, fragments and inodes), an array of inodes and data blocks (Fig. C.10), so that a file's inode and data stay close together and one head crash cannot destroy all headers.

**In memory** the kernel adds three tables: the per-process file-descriptor table, the system-wide open file table (file offset, access mode, reference count) and the in-core inode table (Silberschatz Fig. C.8; deck slides 10-12, 28).

*Draw/refer:* ch11-unix_kernel slide 4 (four adjacent boxes: Boot Block, Super Block, Inode List, Data Blocks).

