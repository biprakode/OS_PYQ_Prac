# Wave 4 - Chapter 14: File-System Implementation (17 questions, newest paper first)

Reference: Silberschatz 10th ed. §14.4 Allocation Methods (14.4.1 contiguous, 14.4.2 linked and FAT, 14.4.3 indexed: linked / multilevel / combined scheme with the UNIX inode, Fig 14.8) and §14.5 Free-Space Management (bit vector, linked list, grouping, counting, space maps). Slide deck: ch12-file_system (9th-ed. file-system slides; only graphical slides 15, 20, 21, 23, 28 are used). The numbers in the answers (bit-vector string, counting entries, grouping lists, bit-map sizes, block counts for 2024-Q4C, inode capacities, fragmentation example) were produced by `scripts/wave4_ch14_verify.py` (output in `wave4_ch14_verify_output.txt`). The two free-space figures were drawn in Excalidraw (`excalidraw/src/c14_*.excalidraw`).

Order: 2025 -> 2024 -> 2023 -> 2022 -> 2021 -> 2019; inside a year, in the order given by the tracker.

Flags: (1) 2024-Q4C prints no numbers (it is a conceptual question), so numbers are illustrative only; its marks are ambiguous in the printed header. (2) The book text prints the 1 TB bit-map size as "25 MB" (superscript lost); the correct value 2^25 bytes = 32 MB is used.

---


## 2025

### 2025-Q3b  [2x2 = 4 marks]
> **Question (as printed):** "What are the two basic problems of *Contiguous File Allocation technique* that are addressed in *Linked File Allocation technique* and how are the problems handled?"

**Contiguous allocation (Silberschatz 10e, §14.4.1)** stores every file in one run of consecutive disk blocks; the directory entry holds the address of the first block and the length in blocks. It has two basic problems, and linked allocation (§14.4.2) removes both.

1. **External fragmentation.** As files are created and deleted, the free space is broken into little pieces (holes). External fragmentation exists whenever free space is broken into chunks, and it becomes a problem when the largest contiguous chunk is too small for a request: there are several holes, none large enough, although their total size would be enough. First fit and best fit (the usual hole-selection strategies) both suffer from it. The cure is compaction (copying the files to another device and back so that all free space becomes one hole), which can take hours on large devices and often needs the file system off-line.
2. **Knowing the file size / letting the file grow.** The total space a file will need must be found and allocated when the file is created, but the final size of an output file is hard to predict. If too little is allocated, the file cannot be extended in place (the blocks on both sides are usually in use): the program must be stopped and rerun with a bigger allocation, or the whole file must be copied into a larger hole, which is slow. If the creator over-estimates to be safe, the unused part of the allocation is wasted (internal fragmentation); a file that grows slowly over months must be given its final size at the start.

**How linked allocation handles them (§14.4.2).** Each file is a linked list of disk blocks that may lie anywhere on the disk; the directory holds a pointer to the first (and last) block and every block holds a pointer to the next.

- **External fragmentation:** with linked allocation any free block on the free-space list can satisfy a request, because the blocks of a file need not be adjacent; they are chained by pointers. No space is lost in unusable holes, so there is no external fragmentation and compaction is never necessary.
- **File size and growth:** creating a file only creates a directory entry whose first-block pointer is null (size 0). Each write takes any free block from the free-space manager and links it at the end of the chain, so the file can keep growing as long as free blocks exist. The size need not be declared at creation, nothing has to be over-estimated, and a file never has to be copied to a bigger hole.

Draw/refer: ch12-file_system slide 20 (linked allocation of disk space).

![ch12-file_system p20 - linked allocation of disk space (file jeep: 9, 16, 1, 10, 25)](../images/ch12-file_system_p20.png)

---

### 2025-Q2c  [5 marks]
> **Question (as printed):** "Mention the techniques for keeping information about free space on disk and briefly explain any one of them."

The free-space list (the record of all blocks not allocated to any file or directory, §14.5) can be kept in these ways:
1. **Bit vector (bit map)** - one bit per block: 1 = free, 0 = allocated.
2. **Linked list** - all free blocks are chained together; the head pointer is kept in a special place (and cached in memory); each free block holds the address of the next (Fig 14.9).
3. **Grouping** - the first free block holds the addresses of n free blocks; the first n-1 of them are really free and the last holds the addresses of another n free blocks, and so on.
4. **Counting** - each entry is the address of the first free block plus the count of contiguous free blocks that follow it.
5. **Space maps (ZFS)** - the disk is divided into metaslabs; each has a log of allocations and frees in counting format, loaded into a balanced tree in memory.

Draw/refer: ch12-file_system slides 31-34 (bit vector, linked free list, grouping, counting).

Explaining one technique, the **bit vector**:

**Bit vector / bit map (Silberschatz 10e, §14.5.1).** The free-space list is implemented as a bit map in which every disk block is represented by one bit: **1 = block free, 0 = block allocated**. Example: if blocks 2-5, 8-13, 17-18 and 25-27 are free, the map is 001111001111110001100000011100000... Allocating a block clears its bit, freeing a block sets it.
- *Finding a free block:* scan the map word by word for the first word that is not 0, then find the first 1 bit in it: first free block = (bits per word) x (number of 0-valued words) + offset of the first 1 bit. For n contiguous blocks, look for a run of n 1-bits. Many CPUs have bit-manipulation instructions for this.
- *Advantages:* simple, and efficient at finding the first free block or n consecutive free blocks.

**Disadvantages**
- It is efficient only if the whole bit vector is kept in main memory (and written to disk now and then for recovery). That is possible for small disks but not necessarily for big ones.
- The map is large and grows with the disk: a 1.3 GB disk with 512-byte blocks needs a bit map of about 332.8 KB (about 83.2 KB if blocks are clustered in groups of four); a 1 TB disk with 4 KB blocks needs 2^40 / 2^12 = 2^28 bits = 32 MB (8 MB with clusters of four) (code-checked).
- Searching a large map for a long run of 1s means scanning much of it, and when freed blocks are scattered many bit-map blocks have to be updated.

Draw/refer: the bit-vector example above (Silberschatz §14.5.1) and ch12-file_system slide 31.

![Bit vector for the book's example (free blocks 2-5, 8-13, 17-18, 25-27)](../images/c14_bit_vector.png)

---


## 2024

### 2024-Q4C  [2 marks]
> **Question (as printed):** "Will the number of blocks (in secondary memory) required be same for a file allocated through (i) linked file allocation technique, (ii) indexed allocation technique? Justify your answer."

*Printed-paper note: no numbers are given, and the header [(4+2)+3+2+(2+2)=15] does not make clear whether this part carries 2 or 2+2 marks (2 is used); both counting conventions are therefore shown.*

**Answer: not necessarily. The number of blocks is in general different, so it cannot be assumed to be the same.** (The printed question gives no file size, block size or pointer size, so the result is argued in general and then illustrated with numbers computed by code.)

**Reason (Silberschatz 10e, §14.4.2-14.4.3)**
- **Linked allocation:** the pointer to the next block is stored *inside each data block*. A block of B bytes holds only B - p bytes of data (512 - 4 = 508 in the book's example), so the file needs ceil(size / (B - p)) blocks. There are no other blocks (the directory holds the first/last pointer), but about 0.78 % of every block is lost to pointers.
- **Indexed allocation:** the data blocks are full (ceil(size / B) of them) but the file also needs at least one **extra index block**, and more index blocks (linked, multilevel or inode indirect blocks) when the file is large. The book notes that the pointer overhead of the index block is generally greater than that of linked allocation, because a file of only one or two blocks still needs a whole index block.

**Illustration (assumptions: B = 512 bytes, p = 4 bytes, so 128 pointers per index block; indexed count = data blocks + index blocks; code in `scripts/wave4_ch14_verify.py`):**

| file size (bytes) | linked blocks | indexed: data + index = total | same? |
|---|---|---|---|
| 1 | 1 | 1 + 1 = 2 | no |
| 512 | 2 | 1 + 1 = 2 | yes |
| 1,000 | 2 | 2 + 1 = 3 | no |
| 65,536 | 130 | 128 + 1 = 129 | no |
| 1,000,000 | 1,969 | 1,954 + 16 = 1,970 | no |
| 10,000,000 | 19,686 | 19,532 + 153 = 19,685 | no |

Over every file size from 1 to 2,000,000 bytes the code finds the counts equal for 1,192,388 sizes, linked smaller for 787,772 sizes and linked larger for 19,840 sizes, so neither technique always needs fewer blocks. **Alternative reading:** if only *data* blocks are counted (index blocks ignored), linked allocation needs the same or more blocks than indexed (e.g. 130 against 128 for 65,536 bytes), because each linked block carries 4 bytes of pointer.

**Conclusion:** the numbers differ because linked allocation spends 4 bytes of every block on a pointer, whereas indexed allocation spends whole extra blocks on index blocks (at least one even for a one-block file); the two overheads are of similar size, but not identical.

---

### 2024-Q3E  [1+2 marks]
> **Question (as printed):** "What are the problems with *Contiguous File allocation* technique? How is this problem dealt with in *Linked file allocation* technique?"

**Contiguous allocation (Silberschatz 10e, §14.4.1)** stores every file in one run of consecutive disk blocks; the directory entry holds the address of the first block and the length in blocks. It has two basic problems, and linked allocation (§14.4.2) removes both.

1. **External fragmentation.** As files are created and deleted, the free space is broken into little pieces (holes). External fragmentation exists whenever free space is broken into chunks, and it becomes a problem when the largest contiguous chunk is too small for a request: there are several holes, none large enough, although their total size would be enough. First fit and best fit (the usual hole-selection strategies) both suffer from it. The cure is compaction (copying the files to another device and back so that all free space becomes one hole), which can take hours on large devices and often needs the file system off-line.
2. **Knowing the file size / letting the file grow.** The total space a file will need must be found and allocated when the file is created, but the final size of an output file is hard to predict. If too little is allocated, the file cannot be extended in place (the blocks on both sides are usually in use): the program must be stopped and rerun with a bigger allocation, or the whole file must be copied into a larger hole, which is slow. If the creator over-estimates to be safe, the unused part of the allocation is wasted (internal fragmentation); a file that grows slowly over months must be given its final size at the start.

**How linked allocation handles them (§14.4.2).** Each file is a linked list of disk blocks that may lie anywhere on the disk; the directory holds a pointer to the first (and last) block and every block holds a pointer to the next.

- **External fragmentation:** with linked allocation any free block on the free-space list can satisfy a request, because the blocks of a file need not be adjacent; they are chained by pointers. No space is lost in unusable holes, so there is no external fragmentation and compaction is never necessary.
- **File size and growth:** creating a file only creates a directory entry whose first-block pointer is null (size 0). Each write takes any free block from the free-space manager and links it at the end of the chain, so the file can keep growing as long as free blocks exist. The size need not be declared at creation, nothing has to be over-estimated, and a file never has to be copied to a bigger hole.

Draw/refer: ch12-file_system slide 20 (linked allocation of disk space).

---

### 2024-Q2D  [5 marks]
> **Question (as printed):** "Which free space management (disk) technique/s would be suitable for Contiguous file allocation technique? Justify your answer."

**Suitable: the bit vector and counting. Not suitable: the linked list and grouping.**

Contiguous allocation (§14.4.1) needs a run of n adjacent free blocks for every new file (first fit / best fit over the holes), and a deleted file returns a whole run of blocks, so the technique must make *runs* easy to find and update.

- **Bit vector (§14.5.1) - suitable.** Every block is one bit (1 = free), so n consecutive free blocks are simply n consecutive 1 bits; the book stresses its efficiency in finding the first free block or n consecutive free blocks, and CPUs supply bit-manipulation instructions for it. Example (code-checked) on the map 001111001111110001100000011100000: a run of 4 free blocks starts at block 2, a run of 6 at block 8, and a run of 7 does not exist. Allocation clears n bits; deletion sets them. The map should be kept in memory.
- **Counting (§14.5.4) - suitable.** Each entry is (address of first free block, number of contiguous free blocks), i.e. one entry per hole, which is exactly what first fit or best fit searches. Because contiguous allocation allocates and frees blocks in runs, the list is short (4 entries instead of 15 addresses for the same disk) and can be kept in a balanced tree for fast search; it is the same idea as the extent method, and ZFS space maps use it.
- **Linked free list (§14.5.2) - not suitable.** Free blocks are in list order only; to find n adjacent blocks every block must be read, which is slow on an HDD, and adjacency is not visible (slide 33: contiguous space cannot be obtained easily).
- **Grouping (§14.5.3) - not suitable.** It lets many free block addresses be found with one read, but it still records single addresses and does not show which of them are adjacent, so it does not help a contiguous request.

---


## 2023

### 2023-Q8e  [4 marks]
> **Question (as printed):** "Which file allocation technique may cause external fragmentation? How?"

**Contiguous allocation** (§14.4.1; also the extent-based modification of it, because extents of different sizes are allocated and freed) may cause external fragmentation.

**How:** As files are created and deleted, the free space is broken into little pieces (holes). External fragmentation exists whenever free space is broken into chunks, and it becomes a problem when the largest contiguous chunk is too small for a request: there are several holes, none large enough, although their total size would be enough. First fit and best fit (the usual hole-selection strategies) both suffer from it. The cure is compaction (copying the files to another device and back so that all free space becomes one hole), which can take hours on large devices and often needs the file system off-line.

Example (code-checked): a disk has three separate holes of 3, 2 and 3 free blocks, 8 free blocks in all. A new file of 6 blocks cannot be allocated contiguously because the largest hole is only 3 blocks, even though 8 blocks are free. Linked and indexed allocation do not have this problem.

---

### 2023-Q8f  [4 marks]
> **Question (as printed):** "Which file allocation technique alleviates the problem of external fragmentation? How?"

**Linked allocation** (§14.4.2) alleviates the problem of external fragmentation; **indexed allocation** (§14.4.3) does so as well.

**How:** **External fragmentation:** with linked allocation any free block on the free-space list can satisfy a request, because the blocks of a file need not be adjacent; they are chained by pointers. No space is lost in unusable holes, so there is no external fragmentation and compaction is never necessary. In indexed allocation the file's index block simply lists the addresses of whichever free blocks were obtained, so again any free block can satisfy a request.

Example (code-checked): in the disk with holes of 3, 2 and 3 free blocks (8 free blocks), a 6-block file that could not be placed contiguously can be stored in linked or indexed allocation by using blocks from all three holes. (A little internal fragmentation remains in the last block of each file.)

---

### 2023-Q8g  [4 marks]
> **Question (as printed):** "Mention the techniques for keeping information about free space on disk and briefly explain any one of them."

The free-space list (the record of all blocks not allocated to any file or directory, §14.5) can be kept in these ways:
1. **Bit vector (bit map)** - one bit per block: 1 = free, 0 = allocated.
2. **Linked list** - all free blocks are chained together; the head pointer is kept in a special place (and cached in memory); each free block holds the address of the next (Fig 14.9).
3. **Grouping** - the first free block holds the addresses of n free blocks; the first n-1 of them are really free and the last holds the addresses of another n free blocks, and so on.
4. **Counting** - each entry is the address of the first free block plus the count of contiguous free blocks that follow it.
5. **Space maps (ZFS)** - the disk is divided into metaslabs; each has a log of allocations and frees in counting format, loaded into a balanced tree in memory.

Draw/refer: ch12-file_system slides 31-34 (bit vector, linked free list, grouping, counting).

Explaining one technique, the **bit vector**:

**Bit vector / bit map (Silberschatz 10e, §14.5.1).** The free-space list is implemented as a bit map in which every disk block is represented by one bit: **1 = block free, 0 = block allocated**. Example: if blocks 2-5, 8-13, 17-18 and 25-27 are free, the map is 001111001111110001100000011100000... Allocating a block clears its bit, freeing a block sets it.
- *Finding a free block:* scan the map word by word for the first word that is not 0, then find the first 1 bit in it: first free block = (bits per word) x (number of 0-valued words) + offset of the first 1 bit. For n contiguous blocks, look for a run of n 1-bits. Many CPUs have bit-manipulation instructions for this.
- *Advantages:* simple, and efficient at finding the first free block or n consecutive free blocks.

**Disadvantages**
- It is efficient only if the whole bit vector is kept in main memory (and written to disk now and then for recovery). That is possible for small disks but not necessarily for big ones.
- The map is large and grows with the disk: a 1.3 GB disk with 512-byte blocks needs a bit map of about 332.8 KB (about 83.2 KB if blocks are clustered in groups of four); a 1 TB disk with 4 KB blocks needs 2^40 / 2^12 = 2^28 bits = 32 MB (8 MB with clusters of four) (code-checked).
- Searching a large map for a long run of 1s means scanning much of it, and when freed blocks are scattered many bit-map blocks have to be updated.

Draw/refer: the bit-vector example above (Silberschatz §14.5.1) and ch12-file_system slide 31.

---


## 2022

### 2022-Q29  [2 marks]
> **Question (as printed):** "Compare and contrast between grouping technique and counting technique."

**Grouping** (Silberschatz 10e, §14.5.3) is a modification of the linked free list. The first free block stores the addresses of n free blocks. The first n-1 of these are actually free; the last one is itself a free block that stores the addresses of another n free blocks, and so on. The addresses of many free blocks can therefore be found with one disk read.
**Counting** (§14.5.4) uses the fact that several contiguous blocks are usually allocated or freed together (contiguous allocation, extents, clustering). Each entry of the free list is the address of the first free block plus the number n of contiguous free blocks that follow it.

Example on the book's free blocks 2-5, 8-13, 17-18, 25-27 (15 free blocks; verified by code): grouping with n = 4 keeps the lists in blocks 2 -> (3, 4, 5, 8), 8 -> (9, 10, 11, 12), 12 -> (13, 17, 18, 25) and 25 -> (26, 27); counting needs only four entries (2, 4), (8, 6), (17, 2), (25, 3).

| | Grouping | Counting |
|---|---|---|
| What is stored | addresses of n free blocks inside a free block; the last address points to the next such block | (address of first free block, count of contiguous free blocks after it) |
| Basis | improvement of the linked free list | exploits contiguous runs of free blocks (similar to the extent method of allocation) |
| Size of the list | still one address per free block (n addresses per block read) | shorter than a list of addresses as long as the counts are mostly greater than 1; each entry is larger (address + count) |
| Finding contiguous space | gives many free addresses quickly but says nothing about adjacency | runs are explicit, so a request for n contiguous blocks is easy to satisfy |
| Allocation | take the first n-1 addresses of the list block, then follow its last address | take blocks from the run, then update (address, count) |
| Best suited to | non-contiguous allocation (linked, indexed) | contiguous allocation, extents, clustering; can be kept in a balanced tree for fast lookup, insertion and deletion |

Both avoid reading the free blocks one by one as the plain linked list does and neither needs a bit map in memory.

Draw/refer: ch12-file_system slide 34 (grouping and counting).

![Grouping (n = 4) and counting for the same free blocks](../images/c14_grouping_counting.png)

---

### 2022-Q31  [2 marks]
> **Question (as printed):** "How does Linked disk space allocation technique work?"

In **linked allocation (Silberschatz 10e, §14.4.2)** each file is a linked list of disk blocks, and the blocks may be scattered anywhere on the disk. The directory entry holds a pointer to the first (and last) block of the file; every block contains a pointer to the next block, and the last block carries a null (end-of-list) pointer. To read a file the system follows the pointers from block to block; to extend it, it takes any free block and links it at the end of the chain.

---

### 2022-Q32  [2 marks]
> **Question (as printed):** "What are the disadvantages of Indexed file allocation technique?"

- **Wasted space.** The pointer overhead of an index block is generally greater than that of linked allocation: a file of only one or two blocks still needs an entire index block, almost all of whose pointers are null.
- **Index-block size dilemma.** Every file needs an index block, so it should be small; but if it is too small it cannot hold enough pointers for a large file, so extra mechanisms are needed (linked index blocks, a multilevel index, or the combined/inode scheme), which add complexity.
- **Extra accesses.** Unless the index block is cached in memory (which takes considerable memory), the index block must be read before the data block; a two-level index needs two index reads, and a block near the end of a very large file may need several index blocks. Data blocks may still be scattered over the volume, so seeks remain.

---


## 2021

### 2021-Q5a  [8 marks]
> **Question (as printed):** "How does indexed file allocation work? What are its demerits?"

In **indexed allocation (Silberschatz 10e, §14.4.3)** all the block pointers of a file are brought together in one place, its **index block**, which is an array of disk-block addresses: the i-th entry points to the i-th block of the file. The directory entry holds the address of the index block (Fig 14.7).
- **Create:** all pointers in the index block are set to null.
- **Write block i for the first time:** the free-space manager supplies a free block, the data are written and its address is put in the i-th index entry.
- **Read block i:** read the index block (or use the cached copy), take the i-th entry and read that block. This is like a page table (§9.3), so direct access is supported without external fragmentation, because any free block can satisfy a request. For a file of at most 256 KB with 512-byte blocks one index block is enough: LA/512 gives Q = displacement in the index table and R = displacement in the block (9th-ed. slide 24).
- **Large files** need more than one index block:
  - *Linked scheme:* index blocks are chained; the last word of an index block is null or points to the next index block.
  - *Multilevel index:* a first-level index block points to second-level index blocks, which point to the data blocks. With 4,096-byte blocks and 4-byte pointers an index block holds 1,024 pointers, so two levels address 1,048,576 data blocks = 4 GB (code-checked).
  - *Combined scheme (UNIX inode, Fig 14.8):* the inode keeps 15 pointers: 12 direct pointers (48 KB of data with 4 KB blocks, so small files need no separate index block), then one single-indirect, one double-indirect and one triple-indirect pointer. With 4 KB blocks and 4-byte pointers these cover 4 MB, 4 GB and 4 TB respectively (code-checked).

![ch12-file_system p23 - indexed allocation: directory points to index block 19 holding 9, 16, 1, 10, 25](../images/ch12-file_system_p23.png)

![ch12-file_system p28 - combined scheme (UNIX inode): direct, single, double and triple indirect blocks](../images/ch12-file_system_p28.png)

Draw/refer: ch12-file_system slide 23 (indexed allocation example), slide 27 (two-level index) and slide 28 (combined scheme, UNIX inode).

**Demerits**
- **Wasted space.** The pointer overhead of an index block is generally greater than that of linked allocation: a file of only one or two blocks still needs an entire index block, almost all of whose pointers are null.
- **Index-block size dilemma.** Every file needs an index block, so it should be small; but if it is too small it cannot hold enough pointers for a large file, so extra mechanisms are needed (linked index blocks, a multilevel index, or the combined/inode scheme), which add complexity.
- **Extra accesses.** Unless the index block is cached in memory (which takes considerable memory), the index block must be read before the data block; a two-level index needs two index reads, and a block near the end of a very large file may need several index blocks. Data blocks may still be scattered over the volume, so seeks remain.

---

### 2021-Q6a  [6 marks]
> **Question (as printed):** "How does linked file allocation strategy work?"

In **linked allocation (Silberschatz 10e, §14.4.2)** each file is a linked list of disk blocks, and the blocks may be scattered anywhere on the disk. The directory entry holds a pointer to the first (and last) block of the file; every block contains a pointer to the next block, and the last block carries a null (end-of-list) pointer. To read a file the system follows the pointers from block to block; to extend it, it takes any free block and links it at the end of the chain.

- **Block layout.** The pointer is kept inside the block and is not visible to the user: with 512-byte blocks and a 4-byte pointer the user sees 508 bytes per block.
- **Create:** only a new directory entry is made; its first-block pointer is null and the size field is 0.
- **Write:** the free-space manager finds a free block, the data are written into it, and it is linked to the end of the file.
- **Read:** read the first block, then follow the pointers block by block. Sequential access is therefore natural; to reach the i-th block the chain must be followed from the start.
- **Address mapping (9th-ed. slide 19):** with d data bytes per block, a logical address LA gives Q = LA div d and R = LA mod d; the wanted block is the Q-th block in the chain and the displacement inside it is R plus the size of the pointer (the slide's example uses LA/511 and R + 1).
- **FAT variation (§14.4.2, Fig 14.6).** A table (file-allocation table) at the start of the volume has one entry per disk block, indexed by block number. The directory entry holds the first block number; the table entry of a block holds the number of the next block of the file; the last block's entry holds a special end-of-file value and an unused block has the value 0. Example: a file occupying blocks 217, 618, 339 has FAT[217] = 618, FAT[618] = 339, FAT[339] = EOF. The chain is followed in the (cached) table instead of in the data blocks, so random access improves; MS-DOS used it.

Draw/refer: ch12-file_system slide 20 (linked allocation, file "jeep": 9 -> 16 -> 1 -> 10 -> 25) and slide 21 (file-allocation table).

![ch12-file_system p21 - file-allocation table (FAT): file blocks 217, 618, 339](../images/ch12-file_system_p21.png)

---

### 2021-Q6b  [4 marks]
> **Question (as printed):** "What is the Bit Vector or Bit Map free space management technique? What are its disadvantages?"

**Bit vector / bit map (Silberschatz 10e, §14.5.1).** The free-space list is implemented as a bit map in which every disk block is represented by one bit: **1 = block free, 0 = block allocated**. Example: if blocks 2-5, 8-13, 17-18 and 25-27 are free, the map is 001111001111110001100000011100000... Allocating a block clears its bit, freeing a block sets it.
- *Finding a free block:* scan the map word by word for the first word that is not 0, then find the first 1 bit in it: first free block = (bits per word) x (number of 0-valued words) + offset of the first 1 bit. For n contiguous blocks, look for a run of n 1-bits. Many CPUs have bit-manipulation instructions for this.
- *Advantages:* simple, and efficient at finding the first free block or n consecutive free blocks.

**Disadvantages**
- It is efficient only if the whole bit vector is kept in main memory (and written to disk now and then for recovery). That is possible for small disks but not necessarily for big ones.
- The map is large and grows with the disk: a 1.3 GB disk with 512-byte blocks needs a bit map of about 332.8 KB (about 83.2 KB if blocks are clustered in groups of four); a 1 TB disk with 4 KB blocks needs 2^40 / 2^12 = 2^28 bits = 32 MB (8 MB with clusters of four) (code-checked).
- Searching a large map for a long run of 1s means scanning much of it, and when freed blocks are scattered many bit-map blocks have to be updated.

Draw/refer: the bit-vector example above (Silberschatz §14.5.1) and ch12-file_system slide 31.

---


## 2019

### 2019-Q7a  [6 marks]
> **Question (as printed):** "Explain *linked file allocation* strategy with relative merits and demerits."

In **linked allocation (Silberschatz 10e, §14.4.2)** each file is a linked list of disk blocks, and the blocks may be scattered anywhere on the disk. The directory entry holds a pointer to the first (and last) block of the file; every block contains a pointer to the next block, and the last block carries a null (end-of-list) pointer. To read a file the system follows the pointers from block to block; to extend it, it takes any free block and links it at the end of the chain.

- **Block layout.** The pointer is kept inside the block and is not visible to the user: with 512-byte blocks and a 4-byte pointer the user sees 508 bytes per block.
- **Create:** only a new directory entry is made; its first-block pointer is null and the size field is 0.
- **Write:** the free-space manager finds a free block, the data are written into it, and it is linked to the end of the file.
- **Read:** read the first block, then follow the pointers block by block. Sequential access is therefore natural; to reach the i-th block the chain must be followed from the start.
- **Address mapping (9th-ed. slide 19):** with d data bytes per block, a logical address LA gives Q = LA div d and R = LA mod d; the wanted block is the Q-th block in the chain and the displacement inside it is R plus the size of the pointer (the slide's example uses LA/511 and R + 1).
- **FAT variation (§14.4.2, Fig 14.6).** A table (file-allocation table) at the start of the volume has one entry per disk block, indexed by block number. The directory entry holds the first block number; the table entry of a block holds the number of the next block of the file; the last block's entry holds a special end-of-file value and an unused block has the value 0. Example: a file occupying blocks 217, 618, 339 has FAT[217] = 618, FAT[618] = 339, FAT[339] = EOF. The chain is followed in the (cached) table instead of in the data blocks, so random access improves; MS-DOS used it.

Draw/refer: ch12-file_system slide 20 (linked allocation, file "jeep": 9 -> 16 -> 1 -> 10 -> 25) and slide 21 (file-allocation table).

**Merits**
- No external fragmentation: any free block can be used, so compaction is never needed.
- The file size need not be declared at creation; the file can grow while free blocks exist.
- Creating and extending a file is simple (a directory entry, then link a free block at the end), and the free-space list is all that is needed to find blocks.

**Demerits**
- Effective only for sequential access: to reach the i-th block we must start at the beginning and follow i pointers; every pointer costs a device read (often an HDD seek), so direct access is inefficient.
- Space for pointers: 4 bytes in a 512-byte block is 0.78 % of the disk used for pointers instead of data. The usual remedy is to allocate **clusters** (say 4 blocks) instead of blocks; this lowers the pointer overhead and the number of seeks but increases internal fragmentation and hurts random I/O on small requests.
- Poor reliability: a pointer that is lost or damaged (software bug or hardware fault) can send the chain into the free list or into another file. Partial remedies are doubly linked lists, or storing the file name and relative block number in every block, both of which add overhead.
- The FAT variant improves random access but costs extra head movement (first to the FAT at the start of the volume, then to the block) unless the FAT is cached in memory.

---

### 2019-Q8a  [6 marks]
> **Question (as printed):** "How does *contiguous file allocation* strategy work? What are the advantages and disadvantages of *contiguous file allocation* strategy?"

**How it works (Silberschatz 10e, §14.4.1).** Each file occupies a set of consecutive blocks on the disk. If the file is n blocks long and starts at block b it occupies blocks b, b+1, ..., b+n-1, so the directory entry only needs the **start block and the length**. Example (Fig 14.4): count = (0, 2), tr = (14, 3), mail = (19, 6), list = (28, 4), f = (6, 2). To create a file the file system looks in the free-space list for a hole of n blocks, using first fit or best fit (both better than worst fit; first fit is generally faster). Sequential access remembers the last block read and reads the next one; direct access to block i is immediate at block b + i (slide: LA/512 gives Q and R, block = Q + start address, displacement = R).

![ch12-file_system p15 - contiguous allocation of disk space with directory (start, length)](../images/ch12-file_system_p15.png)

Draw/refer: ch12-file_system slide 15 (contiguous allocation of disk space and directory).

**Advantages**
- Simple to implement; only the start block and length are stored.
- Supports both sequential and direct access: block i is found at b + i, one access per block.
- Best performance: block b + 1 needs no head movement after block b, so the number of seeks on an HDD is minimal for a contiguous file.

**Disadvantages**
1. **External fragmentation.** As files are created and deleted, the free space is broken into little pieces (holes). External fragmentation exists whenever free space is broken into chunks, and it becomes a problem when the largest contiguous chunk is too small for a request: there are several holes, none large enough, although their total size would be enough. First fit and best fit (the usual hole-selection strategies) both suffer from it. The cure is compaction (copying the files to another device and back so that all free space becomes one hole), which can take hours on large devices and often needs the file system off-line.
2. **Knowing the file size / letting the file grow.** The total space a file will need must be found and allocated when the file is created, but the final size of an output file is hard to predict. If too little is allocated, the file cannot be extended in place (the blocks on both sides are usually in use): the program must be stopped and rerun with a bigger allocation, or the whole file must be copied into a larger hole, which is slow. If the creator over-estimates to be safe, the unused part of the allocation is wasted (internal fragmentation); a file that grows slowly over months must be given its final size at the start.

(A modified scheme, the *extent*, adds another contiguous chunk when a file outgrows its first one, but internal and external fragmentation can still occur with extents of varying size.)

---

### 2019-Q8b  [6 marks]
> **Question (as printed):** "Compare between the *Grouping* and *Counting* free space management techniques."

**Grouping** (Silberschatz 10e, §14.5.3) is a modification of the linked free list. The first free block stores the addresses of n free blocks. The first n-1 of these are actually free; the last one is itself a free block that stores the addresses of another n free blocks, and so on. The addresses of many free blocks can therefore be found with one disk read.
**Counting** (§14.5.4) uses the fact that several contiguous blocks are usually allocated or freed together (contiguous allocation, extents, clustering). Each entry of the free list is the address of the first free block plus the number n of contiguous free blocks that follow it.

Example on the book's free blocks 2-5, 8-13, 17-18, 25-27 (15 free blocks; verified by code): grouping with n = 4 keeps the lists in blocks 2 -> (3, 4, 5, 8), 8 -> (9, 10, 11, 12), 12 -> (13, 17, 18, 25) and 25 -> (26, 27); counting needs only four entries (2, 4), (8, 6), (17, 2), (25, 3).

| | Grouping | Counting |
|---|---|---|
| What is stored | addresses of n free blocks inside a free block; the last address points to the next such block | (address of first free block, count of contiguous free blocks after it) |
| Basis | improvement of the linked free list | exploits contiguous runs of free blocks (similar to the extent method of allocation) |
| Size of the list | still one address per free block (n addresses per block read) | shorter than a list of addresses as long as the counts are mostly greater than 1; each entry is larger (address + count) |
| Finding contiguous space | gives many free addresses quickly but says nothing about adjacency | runs are explicit, so a request for n contiguous blocks is easy to satisfy |
| Allocation | take the first n-1 addresses of the list block, then follow its last address | take blocks from the run, then update (address, count) |
| Best suited to | non-contiguous allocation (linked, indexed) | contiguous allocation, extents, clustering; can be kept in a balanced tree for fast lookup, insertion and deletion |

Both avoid reading the free blocks one by one as the plain linked list does and neither needs a bit map in memory.

Draw/refer: ch12-file_system slide 34 (grouping and counting).

---
