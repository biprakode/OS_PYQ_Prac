# CHAPTER_MAP.md - book chapter, slide deck, PYQ tag and answer file

Book: Silberschatz et al., Operating System Concepts, 10th ed. (silberschatz.txt). Line numbers refer to that text file (use `sed -n 'START,ENDp'` or grep inside the range).
Slide decks follow the 9th-edition numbering, so the deck name and book chapter number differ for some chapters. PYQ tags (C1..C17, U) follow the book chapter number.

| PYQ tag | Book chapter | Book lines | Slide deck (pages) | PYQ parts | Wave | Answer file |
|---|---|---|---|---|---|---|
| C1 | Ch1 Introduction | 1215-4169 | (no deck in project) | 8 | W1 | answers/wave1_ch1_introduction.md |
| C2 | Ch2 Operating-System Structures | 4169-7006 | ch2-sys_calls.pdf (15 p) | 8 | W1 | answers/wave1_ch2_os_structures.md |
| C3 | Ch3 Processes | 7006-10605 | ch3-processes.pdf (47 p) | 6 | W1 | answers/wave1_ch3_processes.md |
| C4 | Ch4 Threads & Concurrency | 10605-13365 | ch4-threads.pdf (19 p) | 6 | W4 | answers/wave4_ch4_threads.md |
| C5 | Ch5 CPU Scheduling | 13365-17551 | ch6-scheduling.pdf (23 p) | 22 | W1 | answers/wave1_ch5_cpu_scheduling.md |
| C6 | Ch6 Synchronization Tools | 17551-19734 | ch5-synchronization.pdf (first part) (38 p) | 16 | W2 | answers/wave2_ch6_sync_tools.md |
| C7 | Ch7 Synchronization Examples | 19734-21616 | ch5-synchronization.pdf (second part) (38 p) | 2 | W2 | answers/wave2_ch7_sync_examples.md |
| C8 | Ch8 Deadlocks | 21616-23764 | ch7-deadlocks.pdf (41 p) | 14 | W2 | answers/wave2_ch8_deadlocks.md |
| C9 | Ch9 Main Memory | 23764-26648 | ch8-main_memory.pdf (67 p) | 31 | W3 | answers/wave3_ch9_main_memory.md |
| C10 | Ch10 Virtual Memory | 26648-30898 | ch9-virtual_memory.pdf (43 p) | 24 | W3 | answers/wave3_ch10_virtual_memory.md |
| C11 | Ch11 Mass-Storage Structure | 30898-35150 | ch10-mass_storage.pdf (27 p) | 22 | W4 | answers/wave4_ch11_mass_storage.md |
| C14 | Ch14 File-System Implementation | 37096-39238 | ch12-file_system.pdf (allocation (35 p), free space) | 17 | W4 | answers/wave4_ch14_file_system_implementation.md |
| C16 | Ch16 Security | 40375-42757 | 15-security.pdf (41 p), 18-cryptosystem.pdf (10 p) | 10 | W4 | answers/wave4_ch16_security.md |
| C17 | Ch17 Protection | 42757-44450 | (slides: 15-security.pdf touches it; book is main source) | 16 | W4 | answers/wave4_ch17_protection.md |
| U | Unix case study (BSD UNIX, Appendix C; Bach) | 59075-61500 | ch11-unix_kernel.pdf (30 p), ch12-file_system.pdf (35 p) | 9 | W4 | answers/wave4_unix_case_study.md |

Other decks in the project (not tied to a PYQ tag yet): `16-microkernel.pdf` (microkernel structure, relates to Ch2), `ch10-mass_storage.pdf` is the Ch11 deck (9th-ed. Ch10).

## Section index for the Wave 4 chapters (book line numbers)

**C4**: 4.2 Multicore Programming (line 10767); 4.3 Multithreading Models (line 11029); 4.4 Thread Libraries (line 11146); 4.5 Implicit Threading (line 11541); 4.6 Threading Issues (line 12108); 4.8 Summary (line 12572)

**C11**: 11.1 Overview of Mass-Storage Structure (line 30898); 11.2 HDD Scheduling (line 31237); 11.3 NVM Scheduling (line 31416); 11.4 Error Detection and Correction (line 31466); 11.5 Storage Device Management (line 31514); 11.6 Swap-Space Management (line 31738); 11.7 Storage Attachment (line 31849); 11.8 RAID Structure (line 32038)

**C14**: 14.1 File-System Structure (line 37098); 14.2 File-System Operations (line 37204); 14.3 Directory Implementation (line 37329); 14.4 Allocation Methods (line 37426); 14.5 Free-Space Management (line 38080); 14.6 Efficiency and Performance (line 38301); 14.7 Recovery (line 38506); 14.8 WAFL (line 38694)

**C16**: 16.1 The Security Problem (line 40363); 16.2 Program Threats (line 40530); 16.3 System and Network Threats (line 40967); 16.4 Cryptography as a Security Tool (line 41139); 16.5 User Authentication (line 41724); 16.6 Implementing Security Defenses (line 41963); 16.7 Windows 10 (line 42424)

**C17**: 17.1 Goals of Protection (line 42745); 17.2 Principles of Protection (line 42789); 17.3 Protection Rings (line 42837); 17.4 Domain of Protection (line 42921); 17.5 Access Matrix (line 43102); 17.6 Implementation of the Access Matrix (line 43455); 17.7 Revocation of Access Rights (line 43611); 17.8 Role-Based Access Control (line 43686); 17.9 Mandatory Access Control (line 43722); 17.10 Capability-Based Systems (line 43774); 17.11 Other Protection Improvement Methods (line 43860); 17.12 Language-Based Protection (line 44015)

**U**: C.2 Design Principles (line 59424); C.3 Programmer Interface (line 59497); C.4 User Interface (line 59945); C.5 Process Management (line 60128); C.6 Memory Management (line 60346); C.7 File System (blocks, inodes, directories) (line 60465); C.8 I/O System (line 60922); C.9 Interprocess Communication (line 61131); C.10 Summary (line 61425)

Cross-chapter note: the UNIX inode with direct/single/double/triple indirect blocks (the 'combined scheme') is also in Ch14.4 (Figure 14.8, lines ~37947-38012) and Appendix C.7 (Figure C.7, line ~60562).
