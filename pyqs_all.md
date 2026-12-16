# ===== PAPER 2019 =====
===== PAGE 1 =====

Ex/CSE/T/313A/2019

**B. E. Computer Science & Engineering**

**THIRD YEAR, FIRST SEMESTER EXAMINATION 2019**

**OPERATING SYSTEM**

Time: 3 hours          Full Marks: 100

<u>Group A (Total Marks: 30) [CO2]</u>

<u>Answer Question No. 1 OR Question no. 2. Question no. 3 is COMPULSORY.</u>

1. a) Consider the following page reference during a given time interval for a memory consisting of 4 frames : 5,6,7,8,9,5,6,7,1,2,5,6,7,1,2,8,9,1,2,5. Find the hit ratio using both (i) First In First Out page replacement strategy and (ii) Least Recently Used page replacement strategy. Show the contents of memory. Comment on the results and justify your comments.
   b) What is *thrashing*? Which situation leads to thrashing? What is the effect of *thrashing*?
   c) How does *Buddy System Allocator* work?          (10+3)+(2+2+2)+3=22

2. a) Consider the following page reference during a given time interval: 3,2,1,0,3,2,4,3,2,1,0,4,2,3,2,1,0,4. Find the hit ratio using First In First Out page replacement strategy for a memory consisting of (i) 3 and (ii) 4 frames. Show the contents of memory. Comment on the results and justify your comments.
   b) What is *locality model*? Explain the *Working-Set Model*.          (10+3)+(3+6)=22

3. Answer ANY TWO questions:          4+4=8
   a) When are logical addresses and physical addresses same? When are they different?
   b) What is *external fragmentation*? When does it occur?
   c) Do you think *degree of multiprogramming* is limited in Partitioned memory allocation (fixed sized partition and variable sized partition) strategy? Justify your answer.
   d) Give an example of Two-level paging. In what situation will it be required?

<u>Group B (Total Marks: 30) [CO3]</u>

<u>Answer Question No. 4 OR Question no. 5. Question no. 6 is COMPULSORY.</u>

4. a) Each process P<sub>i</sub>, i = 1,2,3,......,9 is coded as follows with mutex initialized to 1:
   == while true { P(mutex); [critical section]; V(mutex);} ==
   Code for P₁₀: == while true { V(mutex); [critical section]; V(mutex);} ==
   How many number of processes (at most) can be in critical section at any moment? Give reasons for your answer.

[ Turn over ]

===== PAGE 2 =====

2                                                                                  Ex/CSE/T/313A/2019

   b) Consider the following system with 4 processes. Find the *waiting time* of each process using (i) Shortest Remaining Time Next strategy and (ii) First Come First Served strategy. Provide a comparative analysis of the above mentioned strategies based on the results.

| Process | Arrival time | Execution Time |
|---|---|---|
| A | 0 | 7 |
| B | 3 | 3 |
| C | 5 | 4 |
| D | 7 | 5 |

   c) What parameters of a process (to be aborted) may be consdered during recovery from deadlock?          4+(8+3)+3=18

5. a) What is the concept of *Mulitilevel Feedback Queue* scheduling strategy? What is *aging*?
   b) Consider the following system with 4 processes. Find the *turnaround time* of each process using Shortest Job Next strategy. Mention its disadvantages.

| Process | Arrival time | Execution Time |
|---|---|---|
| A | 0 | 5 |
| B | 3 | 5 |
| C | 5 | 4 |
| D | 7 | 5 |

   c) The following system with 4 processes and one type of resource is currently in *unsafe* state. Choose any one necessary condition for deadlock that can be prevented (at this point in time) to ensure smooth running of the system. Please provide appropriate reasons for your choice and mention the problems that this measure may come with. There are 18 nos of the resource in the system.

| Process | Maximum requirement | Currently holding |
|---|---|---|
| A | 10 | 7 |
| B | 6 | 3 |
| C | 5 | 2 |
| D | 7 | 4 |

   d) The following program snippet consists of three concurrent processes and three binary semaphores initialized as: s0=1, s1=0, s2=0
   Process P₀: == while true { P(s0); print 'hi'; V(s1); V(s2);}==
   Process P₁: == P(s1); V(s0);} ==
   Process P₀: == P(s2); V(s0);} ==   [NOTE: printed as "P0" in the scan; evidently a typo for P2]
   How many times (at most) will P₀ print 'hi'?          (3+2)+(4+2)+4+3=18

6. Answer ANY THREE questions:          3X4=12
   a) Explain *race condition* with the help of an example.
   b) What does Process Control Block (PCB) contain?
   c) Briefly explain the necessary conditions for deadlock to occur in a system.
   d) Give a brief overview of the requiremnets for solution to Critical-Section problem.
   e) Discuss briefly any one multithreading model.
   f) Compare between *process* and *thread*.

===== PAGE 3 =====

3                                                                                  Ex/CSE/T/313A/2019

<u>Group C (Total Marks: 20) [CO4]</u>

<u>Answer Question No. 7 OR Question no. 8.</u>

7. a) Explain *linked file allocation* strategy with relative merits and demerits.
   b) What is *seek time*?
   c) Disk requests come into the disk driver for cylinders 151, 223, 128, 109, 238, 142, 243 in that order. A seek takes 2 msec per cylinder move. What is the total seek time to access all blocks for the following disk scheduling policies: (i) Shortest Seek Time First and (ii) C-SCAN (initially moving up from cylinder 0 towards cylinder 299). In all cases disk arm is initially at cylinder 117. Assume the disk arm flies back to cylinder 0 at a rate of 1.5 msec per cylinder. Compare the seek times and comment.          6+2+(8+4)=20

8. a) How does *contiguous file allocation* strategy work? What are the advantages and disadvantages of *contiguous file allocation* strategy?
   b) Compare between the *Grouping* and *Counting* free space management techniques.
   d) Disk requests come into the disk driver for cylinders 151, 223, 128, 109, 238, 142, 243 in that order. A seek takes 2 msec per cylinder move. What is the total seek time to access all blocks for the SCAN disk scheduling policy. Initially the disk arm is at cylinder 117. What are the disadvantages of the SCAN disk scheduling algorithm?
   c) What is *rotational latency*?          6+6+(4+2)+2=20

<u>Group D (Total Marks: 5+10+5=20) [CO1, CO5, CO6]</u>

<u>Answer Question No. 9 OR Question no.10.</u>

9. a) Do you consider user interface to be an essential component of OS. Why or why not?
   b) What are the different threats? What is *Public key encryption*? Construct the *capability list* using the following information: <Domain, Object, right-set> as given below: {D1,O1, read & execute}, {D1, O3, execute}, {D1, D2, switch}, {D2,O1, write}, {D2, O2, write & execute}, {D2, O4, execute}, {D2, D1, switch}, {D3,O2, execute}, {D3, O3, write}, {D3, D2, switch}
   c) What are the contents of *disk inode* in Unix?          5+(3+3+4)+5=20

10. a) What are meant by *resources* of a computer system? What is *system call*?
    b) What is *Symmetric key encryption*? What does *Access Matrix* contain? How can it be implemented?
    c) What is the *File system layout* in Unix?          5+(3+2+5)+5=20

[dashed separator line at page bottom]

# ===== PAPER 2021 =====
                                                             CSE/PC/B/T/313
            Bachelor of Computer Science & Engg. Examination, 2021
                            (3rd year, 1st semester)

                                OPERATING SYSTEM

Time: 5 hours
[The time includes downloading of question paper and scanning of handwritten
answerscript and uploading of scanned answerscript]

Full Marks: 100 [Part A: 30 and Part B: 70]

                                 Part A (Total Marks: 30) [CO3]

                          Answer Question No. 1 OR Question no. 2.

1.       a) Consider the following page reference during a given time interval for a memory
consisting of 4 frames : 25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25. Find the
hit ratio using both (i) First In First Out page replacement strategy and (ii) Least Recently
Used page replacement strategy. Show the final contents of memory in each case. Compare
the results and comment and justify your comments.
b) What are the differences between Paging and Segmentation?
c) What is internal fragmentation?                              (15+4+3)+(5+3)=30

2. a) Consider the following page reference during a given time interval:
25,36,17,78,89,25,36,17,11,22,25,36,17,1,2,78,89,11,22,25. Find the hit ratio using First In
First Out page replacement strategy for a memory consisting of (i) 5 and (ii) 6 frames. Show
the final contents of memory in each case. Compare the results and comment and justify your
comments.

b) What is Translation Lookaside Buffer (TLB)? What is the Effective Access time for the
situation with 95% hit ratio, TLB search time 20 ns and memory access time 125ns?

c) What is external fragmentation?                      (15+4+3)+(5+3)=30

                                 Part B (Total Marks: 70)

                                       Group B1 [CO2: 30]

                          Answer Question No. 3 OR Question no. 4.

3. a) Explain the necessary and sufficient conditions for deadlock. How can deadlock be
prevented by not allowing the “hold and wait” condition? What are the associated problems?
b) Consider the following system with 4 processes. Find the waiting time of each process
using (i) Shortest Remaining Time Next strategy and (ii) Round Robin with 4 time units as
time quantum. Provide a comparative analysis of the above mentioned strategies based on the
results. Mention the shortcomings of both strategies.
                                                                                             1
 Continued from Page 1: (Q 3b)

               Process      Arrival time    Execution Time
               A             0              12
               B             2               8
               C             6              18
               D            10              10

 c) Explain race condition with the help of an example.             (6+4+3)+(8+4)+5=30

 4. a) Consider the following system with 4 processes. Find the turnaround time of each
 process using Shortest Job First/Next strategy (SJF/SJN). Show the corresponding Gantt
 Chart. Mention the disadvantages of SJF/SJN.

               Process      Arrival time    Execution Time
               A             0              12
               B             2               8
               C             6              18
               D            10              10

 b) Consider the following snapshot of 4 resources (R1, R2, R3, R4) in a system with 5
 processes; P0, P1, P2, P3, P4.

                Allocated              Maximum Requirement         No. of Maximum resources
        R1     R2     R3       R4      R1      R2     R3     R4    R1     R2    R3    R4
 P0      2      1       0       2       3       2      0      4    8       6     7      8
 P1      0      2       1       3       2       3      3      5
 P2      1      1       2       1       4       3      5      2
 P3      2      2       2       2       2       5      4      3
 P4      3      0       2       2       4       0      4      5

(i) What are the further requirements of each of the processes?
(ii) Find out whether the system is in safe state or not. Show the working of the algorithm/s.
      What is the safe sequence of processes, if any, in this case?
(iii) Suppose there is request from P3 for 2 more instances of R2 and 2 more instances of R3.
      Show whether this request could be granted.                   (4+2+2)+(4+12+6)=30

                                    Group B2 (Total Marks: 20) [CO4]

                          Answer Question No. 5 OR Question no. 6.

 5. a) How does indexed file allocation work? What are its demerits?
    b) Disk requests come into the disk driver for cylinders 5, 29, 11, 91, 38, 14, 24, 19, 82, 41,
    27, 78, 56, 97, 33 in that order. A seek takes 2.5 msec per cylinder move. What is the total
    seek time to access all blocks for the following disk scheduling policies: (i) SCAN and (ii)
    C-SCAN (for both cases consider disk arm to be initially at cylinder 17 and moving
    towards cylinder 99). Assume the disk arm flies back to cylinder 0 at a rate of 1.5 msec per
    cylinder. Compare the seek times and comment.                            8+(8+4)=20

                                                                                                 2
Continued from Page 2:

6. a) How does linked file allocation strategy work?
    b) What is the Bit Vector or Bit Map free space management technique? What are its
        disadvantages?
   c) Disk requests come into the disk driver for cylinders 5, 29, 11, 91, 38, 14, 24, 19, 82, 41,
      27, 78, 56, 97, 33 in that order. A seek takes 2 msec per cylinder move. What is the total
      seek time to access all blocks for the First Come First Served (FCFS) disk scheduling
      policy. Initially the disk arm is at cylinder 11. What are the disadvantages of the FCFS
      disk scheduling algorithm?
                                                                   6+4+(6+4)=20

                      Group B3 (Total Marks: 5+10+5=20) [CO1, CO5, CO6]

                         Answer Question No. 7 OR Question no. 8.

7. a) How do you like to describe the working of an operating system?
   b) What are the different implementation methods of Access Matrix? Briefly describe any
      one. What is Symmetric key encryption?
   c) What is the concept of segmentation with paging in Intel architecture?
                                                                          5+(3+4+3)+5=20

8. a) What are the resources of a computer system?
   b) What does Access Matrix contain? How is Asymmetric key Encryption performed? You
      may take the help of an example.
   c) How is a process created and represented in Linux?           5+(3+7)+5=20

   --- --- --- --- --- --- --- --- THE --- --- END --- --- --- --- --- --- --- -

        Instructions for submission of answerscript:

        1.   Please scan your handwritten answerscript.
        2.   Mail the scanned answerscript to: sarmisthasn1010@gmail.com
        3.   Please put the subject line as: BCSE III OS SemI 2021 <Roll No.>
        4.   Insert your full Roll number in <Roll No.>

                                                                                                3

# ===== PAPER 2022 =====
                                                                     CSE/PC/B/T/313
                Bachelor of Computer Science & Engg. Examination, 2022
                                (3rd year, 1st semester)

                                  OPERATING SYSTEM

Time: 3 hours

       [And 0.5 hours for downloading of question paper and 1 hour for scanning of
       handwritten answerscript and uploading of scanned answerscript.]

       Instructions for submission of answerscript:

       1.   Please scan your handwritten answerscript.
       2.   Mail the scanned answerscript to: sarmisthasn1010@gmail.com
       3.   Please put your file name as follows: OS_<your full roll no.>
       4.   Please put the subject line as: BCSE III OS SemI 2022 < your full roll no.>

Section-1: CO1: 04 marks [Each question carries 1 mark.]

1. Some of the important functions of OS are:
a) Scheduling
b) Deadlock detection
c) Security
d) All of the above

2. What is GUI?
a) User interface
b) Initialisation program of OS
c) Interface between OS processes
d) None of the above

3. Bootstrap program
a) is a type of user interface
b) initializes OS
c) is an interface between OS processes
d) None of the above

4. Kernel may be
a) Monolithic
b) Micro
c) Nano
d) all of the above

                                                                                          1
Section-2: CO2: 20 marks [Each question carries 2 marks.]

5. If all processes are I/O bound, there may be _____ jobs in ready queue, and the Short term
Scheduler will have ______ to do.
a) less, less
b) many, less
c) many, much
d) less, much

6. Throughput is low when
a) processes are large
b) processes are small
c) processes have short execution times
d) processes have long execution times

7. Consider the following set of processes, the length of the CPU burst time is given in
milliseconds (ms). Assume that all processes arrive sequentially as shown.

  Process Burst time        Arrival time
   P1       6                          0
   P2       8                          4
   P3       7                          5
   P4       3                          8
Assuming the above processes being scheduled with the First Come First Served (FCFS)
scheduling algorithm.
a) The waiting time of process P2 is 2ms and that of P4 is 13ms.
b) The waiting time of process P2 is 4ms and that of P4 is 21ms.
c) The waiting time of process P2 is 6ms and that of P4 is 13ms.
d) None of the above is correct with respect to waiting times of P2 and P4.

8. Consider the following set of processes, the length of the CPU burst time is given in
milliseconds (ms). Assume that all processes arrive sequentially as shown.

  Process Burst time        Arrival time
   P1       6                          0
   P2       8                          4
   P3       7                          5
   P4       3                          8
Assuming the above processes being scheduled with the First Come First Served (FCFS)
scheduling algorithm.
a) The waiting time of process P3 is 9ms and that of P4 is 13ms.
b) The waiting time of process P3 is 7ms and that of P4 is 21ms.
c) The waiting time of process P3 is 5ms and that of P4 is 13ms.
d) None of the above is correct with respect to waiting times of P3 and P4.

9. Consider the following set of processes, the length of the CPU burst time is given in
milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time
quantum: 4ms

                                                                                            2
  Process Burst time         Arrival time
   P1       6                          0
   P2       8                          4
   P3       7                          5
   P4       3                          8
Assuming the above processes being scheduled with Round Robin (RR) scheduling
algorithm.
a) Process P4 has the highest waiting time.
b) Process P3 has the highest waiting time.
c) Process P2 has the highest waiting time.
d) None of the above is correct with respect to waiting times of processes.

10. Consider the following set of processes, the length of the CPU burst time given in
milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time
quantum: 4ms

  Process Burst time         Arrival time
   P1       6                          0
   P2       8                          4
   P3       7                          5
   P4       3                          8
Assuming the above process being scheduled with the Round Robin (RR) scheduling
algorithm.
a) Process P3 has the least waiting time.
b) Process P2 has the least waiting time.
c) Process P1 has the least waiting time.
d) None of the above is correct with respect to waiting times of processes.

11. Consider the following set of processes, the length of the CPU burst time is given in
milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time
quantum: 4ms

  Process Burst time        Arrival time
   P1       6                          0
   P2       8                          4
   P3       7                          5
   P4       3                          8
Assuming the above processes being scheduled with Round Robin (RR) scheduling
algorithm.
a) The waiting time of process P3 is 10ms and that of P4 is 4ms.
b) The waiting time of process P3 is 9ms and that of P4 is 9ms.
c) The waiting time of process P3 is 5ms and that of P4 is 13ms.
d) None of the above is correct with respect to waiting times of P3 and P4.

12. Consider the following set of processes, the length of the CPU burst time is given in
milliseconds (ms). Assume that all processes arrive sequentially as shown. CPU time
quantum: 4ms

                                                                                            3
  Process Burst time        Arrival time
   P1       6                          0
   P2       8                          4
   P3       7                          5
   P4       3                          8
Assuming the above processes being scheduled with Round Robin (RR) scheduling
algorithm.
a) The waiting time of process P1 is 0ms and that of P4 is 4ms.
b) The waiting time of process P1 is 8ms and that of P4 is 9ms.
c) The waiting time of process P1 is 5ms and that of P4 is 0ms.
d) None of the above is correct with respect to waiting times of P1 and P4.

13. Processes share a semaphore variable semex, initialized to 1.
Suppose a process executes in the following manner.
signal(semex);
.....
critical section
.....
wait(semex);
What may happen in this situation:
a) A deadlock will definitely occur
b) Entering critical section will take infinite time
c) More than one processes maybe executing in their critical section
d) None of the above will happen.

14. Processes share a semaphore variable semex, initialized to 1.
Suppose a process executes in the following manner.
wait(semex);
.....
critical section
.....
wait(semex);
What may happen in this situation:
a) A deadlock may occur
b) No starvation happens for entering critical section
c) More than one processes maybe executing in their critical section
d) None of the above will happen.

Section-3: CO3: 20 marks[Each question carries 2 marks.]

15. A solution to the problem of external fragmentation is ____________
a) compaction
b) smaller memory space
c) both (a) and (b)
d) none of the mentioned

                                                                                4
16. Internal fragmentation occurs in ________________
a) Segmentation
b) Paging
c) OS kernel
d) None of the above

17. Consider the following page references during a given time interval for a memory
consisting of 5 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page
hits using First In First Out (FIFO) page replacement strategy?
a) 10
b) 5
c) 3
d) 0

18. Consider the following page references during a given time interval for a memory
consisting of 5 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page
hits using Least Recently Used (LRU) page replacement strategy?
a) 10
b) 5
c) 3
d) 0

19. Consider the following page references during a given time interval for a memory
consisting of 4 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page
hits using First In First Out (FIFO) page replacement strategy?
a) 10
b) 5
c) 3
d) 0

20. Consider the following page references during a given time interval for a memory
consisting of 4 frames : 25,46,17,38,39,25,46,17,11,22,25,46. What is the number of page
hits using Least Recently Used (LRU) page replacement strategy?
a) 10
b) 5
c) 3
d) 0

21. Which one will be beneficial: demand paged segmentation or demand paging? Justify
your answer.
22. Differentiate between temporal locality and spatial locality.
23. Does implementation of Inverted page table help? Justify your answer.
24. What type of fragmentation does buddy memory allocation lead to and how?

                                                                                           5
Section-4: CO4: 16 marks [Each question carries 2 marks.]

For question nos. 25, 26, 27, 28:
Consider a storage disk with 8 platters (numbered as 0…7), 150 cylinders (numbered as
0…149), and 256 sectors per track (numbered as 0, 1, … 255). Disk requests come in the
form [sector number, cylinder number, platter number].
25. The following disk requests are received by the disk controller at the same time:
[150, 72, 0], [120, 134, 4], [160, 20, 1], [202, 86, 3], [236, 116, 5], [138, 16, 2]
Currently head is positioned at sector number 100 of cylinder 80, and is moving towards
higher cylinder numbers. The average power dissipation in moving the head over 100
cylinders is 20 milliwatts and for reversing the direction of the head movement once is 15
milliwatts. Considering Shortest Seek Time First (SSTF), what is the dissipated power?
a) 45
b) 80
c) 85
d) None of these

26. The following disk requests are received by the disk controller at the same time:
[150, 4, 0], [120, 34, 4], [160, 10, 1], [202, 7, 3], [236, 19, 5], [138, 73, 2], [152, 2, 0], [120,
15, 4], [160, 6, 1], [202, 20, 3]
Currently head is positioned at sector number 100 of cylinder 50. Using shortest seek time
first (SSTF), find out the time required to service all requests if time taken to move from
one cylinder to another is 1 ms.
a) 119 ms
b) 98 ms
c) 121 ms
d) none of the above

27. The following disk requests are received by the disk controller at the same time:
[150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]
Currently head is positioned at sector number 100 of cylinder 32. Using First Come First
Served (FCFS), find out the no. of disk head moves and the no. of times the direction of the
move changes.
a) 319, 5
b) 298, 6
c) 321, 4
d) none of the above

28. The following disk requests are received by the disk controller at the same time:
[150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]
Currently head is positioned at sector number 100 of cylinder 32, and is moving towards
higher cylinder numbers. Using SCAN, find out the no. of disk head moves and the no. of
times the direction of the move changes.
a) 202, 1
b) 212, 2
c) 221, 4
d) none of the above

                                                                                                  6
29. Compare and contrast between grouping technique and counting technique.
30. What is seek time? What is rotational latency?
31. How does Linked disk space allocation technique work?
32. What are the disadvantages of Indexed file allocation technique?

Section-5: CO5: 6 marks [Each question carries 2 marks.]

33. What are the characteristics of Capability List?
34. How does an implementation combination of access list and capability list help a
system?
35. How does a switch between domains occur?

Section-6: CO6: 4 marks [Each question carries 2 marks.]

36. What is inode?
37. What is the difference between context switch and mode switch?

==. ==. ==. ==. == == ==. ==. ==. ==. ==. ==. ==. == == ==. ==. ==. ==. ==. ==. ==. ==

                                                                                       7

# ===== PAPER 2023 =====
===== PAGE 1 =====

Ex/CSE/PC/B/T/313/2023

B.E. Computer Science and Engineering Third Year First Semester Examination 2023

Time: 3 hours	Full Marks: 100

OPERATING SYSTEM

Group A [Total Marks: 25]
[CO1:(3+2=5), CO2(4+1=5), CO3:(1+2+2=5), CO4:4, CO5:3, CO6:(1+2=3)]
Question no. 1 is COMPULSORY

1.

A) How do you visualise operating system as resource allocator? Do you consider user interface to be an integral part of an operating system? Why or why not?

B) (i) Consider the methods used by processes P1 and P2 for accessing their critical sections whenever needed, as given below. The initial values of shared Boolean variables S1 and S2 are randomly assigned.

P1: while (S1 == S2); Critical Section; S1=S2
P2: while (S1 != S2); Critical Section; S2 = !S1

Which of the following is correct and why?
a. Mutual exclusion but not progress
b. Progress but not mutual exclusion
c. Neither mutual exclusion nor progress
d. Both mutual exclusion and progress

(ii) Which condition prompts the transition of a process from Run state to Ready state?

C) (i) Is virtual memory a larger secondary memory or an illusion of large main memory?
(ii) On what parameters does page fault service time depend?
(iii) What are the probable causes of thrashing?

D) The following disk requests are received by the disk controller at the same time [Disk requests come in the form (sector number, cylinder number, platter number)]:
[150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]
Currently head is positioned at sector number 100 of cylinder 32. Using First Come First Served (FCFS), find out the no. of times the direction of the move changes.
a. 5		b. 6		c. 7		d. none of the above

E) Why is it not feasible to obtain a private key given the corresponding public key and the product of the corresponding two prime numbers?

F) Why does an In-core inode (Unix) have additional information than the corresponding disk inode? What is Superblock (Unix)?

1

===== PAGE 2 =====

Ex/CSE/PC/B/T/313/2023

Group B [CO2: 25]

Answer Question No. 2 (Compulsory)
Answer Question No.3 OR Question no. 4.

[(6+2)+5)=13]

2.

A) (i) Consider a system with five processes as shown below with corresponding arrival time and execution time:

| Process | Arrival time | Execution time |
|---|---|---|
| P0 | 0 | 7 |
| P1 | 2 | 4 |
| P2 | 5 | 5 |
| P3 | 8 | 6 |
| P4 | 10 | 3 |

Calculate waiting time and turnaround time of each process using Shortest Remaining Time Next (SRTN) scheduling policy. Show the scheduling decisions using Gantt chart. Mention any assumption/s that you take.

(ii) What are the implementation difficulties of SRTN policy?

B) Consider the following system state with 3 instances of R1 and 3 instances of R2 available at present. Is the following system deadlocked? Find a safe sequence.

Allocation matrix (resources already allocated to processes)

| | R1 | R2 | R3 |
|---|---|---|---|
| P0 | 1 | 0 | 1 |
| P1 | 1 | 1 | 2 |
| P2 | 1 | 0 | 3 |
| P3 | 2 | 0 | 0 |

Max (Maximum need of processes)

| | R1 | R2 | R3 |
|---|---|---|---|
| P0 | 4 | 3 | 1 |
| P1 | 2 | 1 | 4 |
| P2 | 1 | 3 | 3 |
| P3 | 5 | 4 | 1 |


[(4+2+3+3)=12]

3.

a) How does Many to Many multithreading model work? What are its advantages and disadvantages?

b) A counting semaphore was initialized to 10. Then 6 P (wait) operations and 4 V (signal) operations were completed on this semaphore. The resulting value of the semaphore is ____.

c) What is race condition? Explain with a suitable example.

d) How can you avoid deadlock by not allowing "No pre-emption"?

2

===== PAGE 3 =====

Ex/CSE/PC/B/T/313/2023

[(4+3+3+2+=12]

4.

a) What is implied if the value of counting semaphore is N? Give an example of a situation in which counting semaphore is utilized.

b) The following two functions P1 and P2 that share a variable B with an initial value of 2 execute concurrently.

P1() {
  C = B - 1;
  B = 2 * C;
}

P2() {
  D = 2 * B;
  B = D - 1;
}

The number of distinct values that B can possibly take after the execution is ____.

c) What are the conditions for solution to critical-section problem?

d) What information is local to thread?

Group C [CO3: 25]

Answer Question No. 5 (Compulsory)
Answer Question No.6 OR Question no. 7.

[(5+3)+(1+2+2)=13]

5.

A) A process refers to 5 pages, A1, B2, C3, D4, E5 in the order : A1, B2, C3, D4, A1, B2, E5, A1, B2, C3, D4, E5. If the page replacement algorithm is FIFO, the number of page transfers with an empty internal store of 3 frames is? What will be the number of page transfers if number of page frames is increased to 4? Comment on your findings. Justify properly.

B) Suppose Valid-Invalid bit = "I/i" in a page table. What does it signify? What actions are taken? How will you find out Effective Access Time in such cases?

[3+4+(3+2)=12]

6.

a) Consider six memory partitions of sizes 200 KB, 400 KB, 600 KB, 500 KB, 300 KB and 250 KB, where KB refers to kilobyte. These partitions need to be allotted to four processes of sizes 357 KB, 210 KB, 468 KB and 491 KB in that order. If the best fit algorithm is used, which partitions are NOT allotted to any process? Can all the processes be accommodated?

b) How can segmentation be combined with paging? What will be the components of the virtual address?

c) What is Translation Lookaside Buffer (TLB)? What is the Effective Access time for the situation with 97% hit ratio, TLB search time 15 ns and memory access time 100 ns?

3

===== PAGE 4 =====

Ex/CSE/PC/B/T/313/2023

7.

[4+3+(3+2)=12]

a) Consider six memory partitions of sizes 200 KB, 400 KB, 600 KB, 500 KB, 300 KB and 250 KB, where KB refers to kilobyte. These partitions need to be allotted to four processes of sizes 357 KB, 210 KB, 468 KB and 491 KB in that order. If the first fit algorithm is used, which partitions are NOT allotted to any process? Can all the processes be accommodated? Why or why not?

b) Compare external fragmentation and internal fragmentation.

c) What is Translation Lookaside Buffer (TLB)? What is the Effective Access time for the situation with 90% hit ratio, TLB search time 18 ns and memory access time 115 ns?

Group D [CO4: 16]

Answer Any 4 (Four) Questions from the following:

8.

[4X4=16]

a) What is rotational latency? How does rotational latency affect performance of disk request access?

b) What is seek time? Why or why not is it considered to affect performance of disk request access?

c) Suppose requests to disk are concentrated at one end of the disk. Which disk scheduling technique would be appropriate to be implemented? Justify your answer.

d) Suppose requests to a disk are scattered all over the disk. Which disk scheduling technique would be appropriate to be implemented in such case? Justify your answer.

e) Which file allocation technique may cause external fragmentation? How?

f) Which file allocation technique alleviates the problem of external fragmentation? How?

g) Mention the techniques for keeping information about free space on disk and briefly explain any one of them.


Group E [CO5: 05]

Answer any one question from the following:

9.

a) What does an Access Matrix contain? What are the disadvantages of Access List?

b) What are the characteristics of Capability List?

c) Compare and contrast Symmetric Key and Asymmetric Key cryptosystem.

Group F [CO6: 04]

Answer any one question from the following:

10.

a) What are the possible drawbacks of monolithic kernel? Give an idea about the maximum size of a file in Unix.

b) How does microkernel work? How is file system organised in Unix?

4

# ===== PAPER 2024 =====
===== PAGE 1 =====

Ex/CSE/PC/B/T/313/2024

B.E. Computer Science and Engineering Third Year First Semester Examination 2024

Time: 3 hours	Full Marks: 100

OPERATING SYSTEM

Group A [Total Marks: 30]
Question no. 1 is COMPULSORY
[A (CO1:5), B (CO2:5), C (CO3:5), D (CO4:5), E (CO5:10)]

1.

A) How will you map operating system to a computer system? How does microkernel differ from monolithic kernel?

B) Why is *busy waiting* termed as *busy*? When does *page fault* occur?

C) The following disk requests are received by the disk controller at the same time [Disk requests come in the form {sector number, cylinder number, platter number}]:
[150, 98, 0], [120, 37, 4], [160, 14, 1], [202, 124, 3], [236, 65, 5], [138, 67, 2]
Currently head is positioned at sector number 100 of cylinder 32. Using First Come First Served (FCFS), find out the no. of times the direction of the move changes.

D) Construct the *capability list* using the following information: <Domain, Object, right-set> as given below: {D1,O1, read & execute}, {D1, O3, execute}, {D1, D2, switch}, {D2,O1, write}, {D2, O2, write & execute}, {D2, O4, execute}, {D2, D1, switch}, {D3,O2, execute}, {D3, O3, write}, {D3, D2, switch}

E) How is filesystem organized in Unix? What is inode (Unix) and what are its contents?

Group B [CO2: Total Marks: 30]

Answer Question No. 2 (Compulsory)
Answer Question No. 3 OR Question No. 4.

2.	[4+2+4+5=15]

A) What are the requirements for the solution of *critical-section problem*?

B) What are the contents of Process Control Block (PCB)?

C) How does SCAN disk scheduling technique work? Compare SCAN with CSCAN.

D) Which free space management (disk) technique/s would be suitable for Contiguous file allocation technique? Justify your answer.

[ Turn over ]

===== PAGE 2 =====

[ 2 ]

Ex/CSE/PC/B/T/313/2024

(Page 2: Group B contd.)

3.	[(4+2)+2+2+2+(1+2)=15]

A) (i) Consider a system with four processes as shown below with corresponding arrival time and execution time:

| Process | Arrival time | Execution time |
|---|---|---|
| P₀ | 0 | 6 |
| P₁ | 2 | 4 |
| P₂ | 5 | 7 |
| P₃ | 8 | 4 |

Calculate waiting time and turnaround time of each process using *Shortest Job First (SJF)* scheduling policy. Show the scheduling decisions using Gantt chart. Mention any assumption/s that you take.

(ii) What are the implementation difficulties with SJF scheduling?

B) Why is *thread* referred to as lightweight process?

C) What is *compaction*?

D) Why do you think you need *monitors* to solve some synchronization problems while some others can be solved with *semaphores*?

E) What are the problems with *Contiguous File allocation* technique? How is this problem dealt with in *Linked file allocation* technique?

4.	[(4+2)+3+2+(2+2)=15]

A) (i) Consider a system with four processes as shown below with corresponding arrival time and execution time:

| Process | Arrival time | Execution time |
|---|---|---|
| P₀ | 0 | 6 |
| P₁ | 2 | 4 |
| P₂ | 5 | 7 |
| P₃ | 8 | 4 |

Calculate waiting time and turnaround time of each process using *First Come First Served (FCFS)* scheduling policy. Show the scheduling decisions using Gantt chart. Mention any assumption/s that you take.

(ii) What are the problems with FCFS scheduling?

B) How can *deadlock* be prevented by not allowing the *Hold and Wait* condition? What are the problems with that situation?

C) Will the number of blocks (in secondary memory) required be same for a file allocated through (i) linked file allocation technique, (ii) indexed allocation technique? Justify your answer.

[ Turn over ]

===== PAGE 3 =====

[ 3 ]

Ex/CSE/PC/B/T/313/2024

(Page 3 Group B Q4 Contd.)

D) How can sharing be achieved in *Segmentation* memory management scheme? How is the sharing different from *Paging* memory management?

Group C [CO3: Total Marks: 30]
Answer Question No. 5 OR Question No. 6.

5.	[(3+3+2)+(2+3)+4+8+5=30]

A) For 3 page frames consider the following reference string:

7 0 1 2 0 3 0 4 2 3 0 3 2 1 2 0 1 7 0 1

[NOTE by main session: the first 7 digits (7 0 1 2 0 3 0) are overwritten by pen ink in the scan but are visible on the page image; the 20-entry string is the classic Silberschatz LRU/FIFO string.]

How many page faults does the Least Recently Used (LRU) page replacement algorithm produce? What will be the number of page faults if number of page frames is increased to 4? Comment on your findings. Justify properly.

B) What are the causes of *thrashing*? How can you relate *locality of reference* and *working set model*?

C) How is *inverted page table* implemented? What is the advantage? What may be the disadvantage?

D) Consider the current *Allocation matrix* for 4 processes with 2 types of resources:
P1: (1, 3); P2: (4, 1); P3:(1, 2) and P4: (2, 0)
and the pending *Request matrix*: P1: (1, 2); P2: (3, 3); P3: (1, 7) and P4: (5, 1)
with *Availability Vector* as: R1(1), R2(4)

Find out whether the request of P2 can be granted and show the steps of the Banker's and other resource allocation algorithms that you use to arrive at your answer.

E) Disk requests come into the disk driver for cylinders [210, 151,6] ,[190, 223,4], [120,128,3], [150,109,5], [100,238,5], [120,142,1], [135,243,2] in that order. A seek takes 1.5 msec per cylinder move. What is the total seek time to execute all requests for the following disk scheduling policies: (i) Shortest Seek Time First and (ii) C-SCAN (initially moving up from cylinder 0 towards cylinder 299). In all cases disk arm is initially at cylinder 117. Assume the disk arm flies back to cylinder 0 at a rate of 0.5 msec per cylinder. Compare the seek times and comment.

6.	[(3+3+2)+3+3+3+8+5=30]

A) Consider the following page reference string:
1 2 3 4 2 1 5 6 2 1 2 3 7 6 3 2 1 2 3 6

For First in First Out (FIFO) page replacement algorithms with 3 frames, what is the number of page faults? What will be the number of page faults if number of page frames is increased to 4? Comment on your findings. Justify properly.

[ Turn over ]

===== PAGE 4 =====

[ 4 ]

Ex/CSE/PC/B/T/313/2024

(Page 4: Group C Q6 contd.)

B) What are the similarities and/or differences between *Many to many* multithreading model and *Two-level* multithreading model?

C) How is kernel memory allocated using *slab allocation technique*?

D) How is the logical address interpreted in *Paged Segmentation* scheme?

E) Consider the current *Allocation matrix* for 4 processes with 2 types of resources:
P1: (1, 3); P2: (4, 1); P3:(1, 2) and P4: (2, 0)
and the pending *Request matrix*: P1: (1, 2); P2: (3, 3); P3: (1, 7) and P4: (5, 1)
with *Availability Vector* as: R1(1), R2(4)

Find out whether the request of P3 can be granted and show the steps of the Banker's and other resource allocation algorithms that you use to arrive at your answer.

F) Disk requests come into the disk driver for cylinders [210, 151,6] ,[190, 223,4], [120,128,3], [150,109,5], [100,238,5], [120,142,1], [135,243,2] in that order. A seek takes 2 msec per cylinder move. What is the total seek time to execute all requests for the following disk scheduling policies: (i) First Come First Served (FCFS) and (ii) LOOK (initially moving up from cylinder 0 towards cylinder 299). In all cases disk arm is initially at cylinder 117. Assume the disk arm flies back to cylinder 0 at a rate of 0.5 msec per cylinder. Compare the seek times and comment.

Group D [CO4: Total Marks: 10]
Answer Any 2(Two) Questions from the following

7.	[5X2=10]

A) What is *Access Matrix*? What are the different implementations of *Access Matrix*?

B) What do you mean by *domain*? What does *Capability list* specify?

C) Differentiate between *Symmetric Key Cryptosystem* and *Asymmetric Key Cryptosystem*.

D) What is *Access control*? What is *Access Control list*?

[Turn over]

# ===== PAPER 2025 =====
===== PAGE 1 =====

Ex/CSE/PC/B/T/313/2025

B.E. Computer Science and Engineering Third Year First Semester Examination 2025

Time: 3 hours                                                    Full Marks: 100

OPERATING SYSTEM

Group A [CO2: Total Marks: 35]
Question no. 1 is COMPULSORY [Marks: 20]
Answer Question No. 2 OR Question No. 3 [Marks: 15]

1.

[(4+4)+3+3+3+3=20]

a. What are the necessary conditions for deadlock to occur? Explain any one deadlock prevention technique and its disadvantages.

b. Suppose requests for disk access are concentrated in the middle of the disk. Which disk scheduling technique will be advantageous in this scenario. Justify your answer.

c. What will be the advantage/s and disadvantage/s if the CPU time slice is very small in Round Robin process scheduling technique?

d. Distinguish between the two types of memory fragmentation with respect to their occurrences and management.

e. What are fixed equal size partitioned memory and fixed variable size partitioned memory?

2.

[3*2+2*2+5=15]

a. What are the challenges and/or disadvantages of implementing (i) *Shortest Job First (SJF)* scheduling policy, and (ii) *Shortest Remaining time Next (SRTN)* scheduling policy?

b. What is the ideological difference between *Segmentation memory allocation technique* and *Paging memory allocation technique*? How are the logical addresses interpreted in both the above cases?

c. Mention the techniques for keeping information about free space on disk and briefly explain any one of them.

3.

[3*2+2*2+5=15]

a. What are the advantages and disadvantages of implementing (i) *First Come First Served (FCFS)* scheduling policy, and (ii) *Shortest Remaining time Next (SRTN)* scheduling policy?

b. What are the two basic problems of *Contiguous File Allocation technique* that are addressed in *Linked File Allocation technique* and how are the problems handled?

c. How can *Segmentation memory allocation technique* be combined with *Paging memory allocation technique*? How will the information be kept? What will be the components of the virtual address?

[ Turn over ]

===== PAGE 2 =====

[ 2 ]

Ex/CSE/PC/B/T/313/2025

Group B [CO3: Total Marks: 35]
Question no. 4 is COMPULSORY [Marks: 25]
Answer Question No. 5 OR Question No. 6 [Marks: 10].

4.

[3*2+(2+1+1+5)+(3+3)+4=25]

a. Consider a system with four processes as shown below with corresponding arrival time and execution time:

| Process | Arrival time | Execution time |
|---|---|---|
| P0 | 0 | 5 |
| P1 | 2 | 4 |
| P2 | 4 | 6 |
| P3 | 7 | 3 |
| P4 | 8 | 4 |

Calculate waiting time and turnaround time of each process using (i) *First Come First Served (FCFS)* scheduling policy, and (ii) *Shortest Remaining time Next (SRTN)* scheduling policy. Show the scheduling decisions using Gantt chart for both cases. Mention any assumption/s that you take.

b. Consider the following system state with 3 instances each of R1, R2 and R3 are available at present. What are the total instances of each of R1, R2 and R3? What are the further requirements of each of the processes? Is the following system deadlocked? Find a safe sequence, if any, using Banker's Algorithm.

Allocation matrix (resources already allocated to processes)

| | R1 | R2 | R3 |
|---|---|---|---|
| P0 | 1 | 0 | 1 |
| P1 | 1 | 1 | 2 |
| P2 | 1 | 0 | 3 |
| P3 | 2 | 0 | 0 |

Max (Maximum requirement of processes)

| | R1 | R2 | R3 |
|---|---|---|---|
| P0 | 4 | 3 | 1 |
| P1 | 2 | 1 | 4 |
| P2 | 1 | 3 | 3 |
| P3 | 5 | 4 | 1 |

c. A process refers to 5 pages A1, B2, C3, D4, E5 in the order : A1, B2, C3, D4, A1, B2, E5, A1, B2, C3, D4, E5. If the page replacement algorithm is Least Recently Used (LRU), what is the number of page transfers with an empty internal store of 4 frames? Show the successive memory contents. How can LRU be implemented?

d. The following disk requests are received by the disk controller at the same time:

[150, 4, 0], [120, 34, 4], [160, 10, 1], [202, 7, 3], [236, 19, 5], [138, 73, 2], [152, 2, 0], [120, 15, 4], [160, 6, 1], [202, 20, 3]

Disk requests come in the form [sector number, cylinder number, platter number]. Currently head is positioned at sector number 100 of cylinder 50. Using *Shortest Seek Time First (SSTF)*, find out the time required to service all requests if time taken to move from one cylinder to another is 1 ms.

===== PAGE 3 =====

[ 3 ]

Ex/CSE/PC/B/T/313/2025

5.

[5+3+2=10]

a. Consider Lamport's bakery algorithm, in which each process waiting to enter its critical section gets a token number, and the process with the lowest number enters the critical section. If two processes have the same token number, the process with a lower process ID enters its critical section. After coming out of the critical section, the process sends a signal. Mention the conditions for the solution to *Critical-Section problem*. Do you think these are met by Lamport's Bakery algorithm? Why/why not?

b. How does *Buddy System memory allocator* work?

c. what is the *Effective Access Time (EAT)* in *Demand paging*?

6.

[3+2+5=10]

a. What is *Translation Lookaside Buffer (TLB)* and how is it used?

b. What do the following mean and in which table these occur: (i) valid/invalid bit, (ii) dirty bit

c. Show the implementation of *Wait* and *Signal* operations without busy waiting. Why is binary semaphore initialized to 1 in order to allow only one process to enter the Critical section?

Group C [CO4: Total Marks: 15]
Answer any three (3) questions [5*3=15]

7.

a. What is *Access Matrix*? What are its contents?

b. Why are *Capability lists* called so? What are its contents?

c. Differentiate between *Public/Asymmetric key cryptography* and *Symmetric key cryptography*.

d. What does *Access Control List* contain?

e. What is the limitation of *Symmetric key cryptography*? Is it possible to derive *private key* from the corresponding *public key*?

Group D [CO1: Total Marks: 05]
Answer any one (1) question [5*1=05]

8.

a. What are the problems with *monolithic kernel*?

b. What are the problems with *microkernel*?

Group E [CO5: Total Marks: 10]
Answer any one (1) question [10*1=10]

9.

a. What are the different types of inodes in Unix? What are their respective contents?

b. With the help of the block diagram of the Unix kernel architecture, mention the subsystems.

