# Wave 4 - Chapter 17: Protection (16 questions, newest paper first)

Reference: Silberschatz 10th ed. Ch 17 - §17.4 Domain of Protection (domain structure, UNIX setuid), §17.5 Access Matrix (switch, copy, owner, control rights), §17.6 Implementation of the Access Matrix (global table, access lists for objects, capability lists for domains, lock-key, comparison), §17.10 Capability-Based Systems; the access-control list is defined in §13.4.2. There is no slide deck for this chapter (15-security.pdf covers threats and cryptography only), so the three figures are drawn with Excalidraw (`excalidraw/src/ch17_*.excalidraw`, `images/ch17_*.png`) from Fig 17.5 and 17.6 of the book. The capability lists constructed in 2024-Q1D and 2019-Q9b-iii are generated from the printed triples by `scripts/wave4_ch17_verify.py` (output in `wave4_ch17_verify_output.txt`).

Order: 2025 -> 2024 -> 2023 -> 2022 -> 2021 -> 2019; question order inside each paper.

Vocabulary used throughout: **domain** = set of <object, rights> a process may use; **object** = hardware or software resource; **access right** = permission to perform one operation on an object; **access matrix** = domains x objects; **access list** = a column; **capability list** = a row.

---

## 2025

### 2025-Q7a  [5 marks]
> **Question (as printed):** "What is *Access Matrix*? What are its contents?"

**Access matrix (Silberschatz 10e, §17.5).** The general model of protection viewed abstractly as a **matrix**. The **rows** represent **protection domains**, the **columns** represent **objects**, and each **entry** is a **set of access rights**. The entry *access(i, j)* is the set of operations that a process executing in domain Di may invoke on object Oj. (Because the column already names the object, the object name is left out of the right.)

**Contents of the access matrix:**
- **Rows - domains.** A domain is a collection of access rights, each an ordered pair <object-name, rights-set>; a process executes in one domain at a time (§17.4.1).
- **Columns - objects.** Hardware objects (CPU, memory segments, printers, disks, tape drives) and software objects (files, programs, semaphores); each has a unique name and is accessed only through well-defined operations.
- **Entries - rights sets.** Operations such as read, write, execute, print. An empty entry means no access at all. A process in Di can reach only the objects in row i, and only in the ways its entries allow.
- **Special rights** that make the matrix dynamic (§17.5)
  - **Switch** lets a process move from one domain to another and works because domains are also listed as objects so a process in Di can enter Dj only when switch is in access(i, j)
  - **Copy** is written as `*` after a right and lets a process copy that right for the same object into another domain so read with a star can be copied as read and the copy may drop the star which stops it being passed on
  - **Owner** lets a process add or remove any right in that object's column and the creator of an object normally gets it
  - **Control** applies to a domain treated as an object and lets a process in Di change or remove rights in the row of Dj
  - The access matrix itself is also a protected object
- **Who fills it in.** Users decide the entries (when a user creates an object, its column is added with the creator's initial entries); the OS decides the domain in which each process runs.

**Example (Fig 17.5).** Domains D1-D4, objects F1, F2, F3 and a printer: D1 can read F1 and F3; D2 can only print on the printer; D3 can read F2 and execute F3; D4 has D1's rights and in addition can write F1 and F3.

Draw/refer: Silberschatz Fig 17.5 (rows D1-D4, columns F1, F2, F3, printer).

![Access matrix (Silberschatz Fig 17.5): rows = domains, columns = objects](../images/ch17_access_matrix.png)

---

### 2025-Q7b  [5 marks]
> **Question (as printed):** "Why are *Capability lists* called so? What are its contents?"

**Why they are called capability lists (§17.6.3).** A capability list is a list of **capabilities** held by a domain. A *capability* is the name or address of an object (a kind of **secure pointer**) which, once presented, proves the right to use that object: simple possession of the capability means access is allowed. Because every entry of the list is such a capability, the list is called a capability list (capability-based protection).

**Contents of a capability list (§17.6.3).** It is attached to a **domain** (one row of the access matrix) and holds one entry for each object the domain may use: **<object (capability = its physical name or address), rights-set>**, i.e. the list of objects together with the operations allowed on them. Empty entries are not stored. Domains are objects too, so an entry may be <Dj, {switch}>. Example from Fig 17.5: the list of D4 is <F1, {read, write}>, <F3, {read, write}>. The list itself is a protected object maintained by the OS; a user process can use its capabilities only indirectly.

![Same matrix stored by columns (access lists) and by rows (capability lists)](../images/ch17_acl_vs_capability.png)

---

### 2025-Q7d  [5 marks]
> **Question (as printed):** "What does *Access Control List* contain?"

**Access-control list (ACL) (§13.4.2, §17.6.2).** An ACL is associated with each file, directory or other object and specifies **user names (domains) and the types of access allowed to each**. It is one **column** of the access matrix with the empty entries removed.

**Contents:** a list of ordered pairs **<domain/user, rights-set>** for the object, for example <D1, {read, execute}>, <D2, {write}>; optionally a **default set** of rights for everybody not listed. The rights are the controlled operations: read, write, execute, append, delete, list, attribute change.

**Working.** When a user requests access, the OS searches the object's ACL (default set checked first or last). If the user is listed for the requested operation, access is allowed; otherwise a protection violation occurs and the request is refused.

**Condensed form.** Long lists are tedious, so many systems keep only three classes - **owner, group, universe (other)** - with three bits *rwx* each (UNIX: 9 bits per file), and add full ACLs only for files needing finer control (Solaris). Example (§13.4.2), file *book.tex*: Sara (owner) - all operations; Jim, Dawn, Jill - read, write; all others - read only.

---


## 2024

### 2024-Q1D  [5 marks]
> **Question (as printed):** "Construct the *capability list* using the following information: <Domain, Object, right-set> as given below: {D1,O1, read & execute}, {D1, O3, execute}, {D1, D2, switch}, {D2,O1, write}, {D2, O2, write & execute}, {D2, O4, execute}, {D2, D1, switch}, {D3,O2, execute}, {D3, O3, write}, {D3, D2, switch}"

**Method (§17.6.3).** A capability list belongs to a **domain** - it is one **row** of the access matrix: the list of **<object, rights-set>** pairs (capabilities) for every non-empty entry in that row. So the given triples are grouped by domain. Domains D1, D2 can also appear as objects (right *switch*).

**Given triples:** {D1, O1, read & execute}; {D1, O3, execute}; {D1, D2, switch}; {D2, O1, write}; {D2, O2, write & execute}; {D2, O4, execute}; {D2, D1, switch}; {D3, O2, execute}; {D3, O3, write}; {D3, D2, switch}

**Step 1 - access matrix** (rows = domains, columns = objects, empty = no access):

| domain \ object | O1 | O2 | O3 | O4 | D1 | D2 |
|---|---|---|---|---|---|---|
| **D1** | read, execute |  | execute |  |  | switch |
| **D2** | write | write, execute |  | execute | switch |  |
| **D3** |  | execute | write |  |  | switch |

**Step 2 - capability list of each domain (one row each):**

- **D1**: <O1, {read, execute}>, <O3, {execute}>, <D2, {switch}>
- **D2**: <O1, {write}>, <O2, {write, execute}>, <O4, {execute}>, <D1, {switch}>
- **D3**: <O2, {execute}>, <O3, {write}>, <D2, {switch}>

**Check.** The three lists hold 10 capabilities, one for each of the 10 given triples. Reading the lists: a process in D1 may read and execute O1, execute O3 and switch to D2; in D2 it may write O1, write and execute O2, execute O4 and switch to D1; in D3 it may execute O2, write O3 and switch to D2. Since D3 has no switch entry in any other row, no domain can switch into D3 (it can only be the starting domain), and from D3 one can only reach D2 (then D1).

Draw/refer: three boxes D1, D2, D3, each with its list of <object, rights> pairs (as in Step 2).

---

### 2024-Q7A  [5 marks]
> **Question (as printed):** "What is *Access Matrix*? What are the different implementations of *Access Matrix*?"

**Access matrix (Silberschatz 10e, §17.5).** The general model of protection viewed abstractly as a **matrix**. The **rows** represent **protection domains**, the **columns** represent **objects**, and each **entry** is a **set of access rights**. The entry *access(i, j)* is the set of operations that a process executing in domain Di may invoke on object Oj. (Because the column already names the object, the object name is left out of the right.)

**Contents of the access matrix:**
- **Rows - domains.** A domain is a collection of access rights, each an ordered pair <object-name, rights-set>; a process executes in one domain at a time (§17.4.1).
- **Columns - objects.** Hardware objects (CPU, memory segments, printers, disks, tape drives) and software objects (files, programs, semaphores); each has a unique name and is accessed only through well-defined operations.
- **Entries - rights sets.** Operations such as read, write, execute, print. An empty entry means no access at all. A process in Di can reach only the objects in row i, and only in the ways its entries allow.
- **Special rights** that make the matrix dynamic (§17.5)
  - **Switch** lets a process move from one domain to another and works because domains are also listed as objects so a process in Di can enter Dj only when switch is in access(i, j)
  - **Copy** is written as `*` after a right and lets a process copy that right for the same object into another domain so read with a star can be copied as read and the copy may drop the star which stops it being passed on
  - **Owner** lets a process add or remove any right in that object's column and the creator of an object normally gets it
  - **Control** applies to a domain treated as an object and lets a process in Di change or remove rights in the row of Dj
  - The access matrix itself is also a protected object
- **Who fills it in.** Users decide the entries (when a user creates an object, its column is added with the creator's initial entries); the OS decides the domain in which each process runs.

**Example (Fig 17.5).** Domains D1-D4, objects F1, F2, F3 and a printer: D1 can read F1 and F3; D2 can only print on the printer; D3 can read F2 and execute F3; D4 has D1's rights and in addition can write F1 and F3.

Draw/refer: Silberschatz Fig 17.5 (rows D1-D4, columns F1, F2, F3, printer).

**Implementations of the access matrix (§17.6).** The matrix is large and **sparse** (most entries are empty), so it is stored in one of four ways.

1. **Global table (§17.6.1).** A single set of ordered triples **<domain, object, rights-set>**. When operation M is executed on object Oj in domain Di, the table is searched for a triple <Di, Oj, Rk> with M in Rk; if found the operation proceeds, otherwise an exception is raised.
   - *Demerits:* the table is usually too large for main memory, so extra I/O (or virtual memory) is needed; it cannot exploit groupings of objects or domains - an object readable by everyone needs a separate entry in every domain.
2. **Access lists for objects (§17.6.2).** Each **column** of the matrix is stored with its object as a list of pairs **<domain, rights-set>**; empty entries are discarded. A **default set** of rights may be added: the list is searched for <Di, Rk> with M in Rk, and if absent the default set is checked (or the default set is checked first, for speed).
   - *Merit:* corresponds directly to users' needs - the creator of an object states which domains may use it and how.
   - *Demerits:* the rights of one domain are scattered over many lists, so finding the rights of a given domain is difficult; every access needs a search of the list, which is slow for long lists.
3. **Capability lists for domains (§17.6.3).** Each **row** of the matrix is stored with its domain as a list of objects with the operations allowed on them. An object is named by its physical name or address, called a **capability**; to run operation M on Oj the process presents the capability for Oj, and mere possession means access is allowed. The list is a protected object kept by the OS and never directly accessible to the process; capabilities are told apart from data by a tag, or by keeping the list in a separate OS-only part of the address space.
   - *Merit:* localizes the information for a process; the system only checks that the capability is valid.
   - *Demerits:* does not correspond directly to users' needs; revocation of capabilities may be inefficient (§17.7).
4. **Lock-key mechanism (§17.6.4).** A compromise between access lists and capability lists. Each **object** has a list of unique bit patterns called **locks**; each **domain** has a list of **keys**. A process in a domain can access an object only if the domain holds a key matching one of the object's locks. The OS manages the keys; users cannot examine or modify them. Keys can be passed freely between domains, and rights are revoked by changing some of the object's locks.

Draw/refer: the matrix with a column circled (access list) and a row circled (capability list); Silberschatz §17.6.

---

### 2024-Q7B  [5 marks]
> **Question (as printed):** "What do you mean by *domain*? What does *Capability list* specify?"

**Domain of protection (§17.4.1).** A computer system is a collection of processes and objects. To follow the **need-to-know** principle (a process may access only the objects it currently needs), a process operates within a **protection domain**, which specifies the resources it may access. A **domain is a collection of access rights**, each an ordered pair **<object-name, rights-set>**; the ability to execute an operation on an object is an *access right*. If domain D has <file F, {read, write}>, a process in D can read and write F and do nothing else with it. Domains may **share** access rights (Fig 17.4: <O4, {print}> is shared by D2 and D3).

The association between a process and a domain is either **static** (the set of resources is fixed for the process lifetime) or **dynamic** (domain switching is possible). A domain can be realized as a **user**, a **process** or a **procedure**. The dual-mode system is the simplest case: kernel-mode and user-mode are two domains; in UNIX the setuid bit gives temporary change of domain.

**Contents of a capability list (§17.6.3).** It is attached to a **domain** (one row of the access matrix) and holds one entry for each object the domain may use: **<object (capability = its physical name or address), rights-set>**, i.e. the list of objects together with the operations allowed on them. Empty entries are not stored. Domains are objects too, so an entry may be <Dj, {switch}>. Example from Fig 17.5: the list of D4 is <F1, {read, write}>, <F3, {read, write}>. The list itself is a protected object maintained by the OS; a user process can use its capabilities only indirectly.

---

### 2024-Q7D  [5 marks]
> **Question (as printed):** "What is *Access control*? What is *Access Control list*?"

**Access control (§13.4, §17.1).** Access control means giving **controlled access** to a resource instead of either no protection or free access: the system limits the **types of access** that can be made (read, write, execute, append, delete, list, change of attributes) and permits or denies a request depending on who asks and what operation is requested. The most common approach makes access depend on the **identity of the user** (identity-dependent access, §13.4.2). In Chapter 17 the same idea is formalised with **protection domains** and the **access matrix**, so that every process can use only the objects it is authorised for, with the least privilege it needs.

**Access-control list (ACL) (§13.4.2, §17.6.2).** An ACL is associated with each file, directory or other object and specifies **user names (domains) and the types of access allowed to each**. It is one **column** of the access matrix with the empty entries removed.

**Contents:** a list of ordered pairs **<domain/user, rights-set>** for the object, for example <D1, {read, execute}>, <D2, {write}>; optionally a **default set** of rights for everybody not listed. The rights are the controlled operations: read, write, execute, append, delete, list, attribute change.

**Working.** When a user requests access, the OS searches the object's ACL (default set checked first or last). If the user is listed for the requested operation, access is allowed; otherwise a protection violation occurs and the request is refused.

**Condensed form.** Long lists are tedious, so many systems keep only three classes - **owner, group, universe (other)** - with three bits *rwx* each (UNIX: 9 bits per file), and add full ACLs only for files needing finer control (Solaris). Example (§13.4.2), file *book.tex*: Sara (owner) - all operations; Jim, Dawn, Jill - read, write; all others - read only.

---


## 2023

### 2023-Q9a  [marks not printed (Q9 is a 5-mark Group E question)]
> **Question (as printed):** "What does an Access Matrix contain? What are the disadvantages of Access List?"

**Access matrix (Silberschatz 10e, §17.5).** The general model of protection viewed abstractly as a **matrix**. The **rows** represent **protection domains**, the **columns** represent **objects**, and each **entry** is a **set of access rights**. The entry *access(i, j)* is the set of operations that a process executing in domain Di may invoke on object Oj. (Because the column already names the object, the object name is left out of the right.)

**Contents of the access matrix:**
- **Rows - domains.** A domain is a collection of access rights, each an ordered pair <object-name, rights-set>; a process executes in one domain at a time (§17.4.1).
- **Columns - objects.** Hardware objects (CPU, memory segments, printers, disks, tape drives) and software objects (files, programs, semaphores); each has a unique name and is accessed only through well-defined operations.
- **Entries - rights sets.** Operations such as read, write, execute, print. An empty entry means no access at all. A process in Di can reach only the objects in row i, and only in the ways its entries allow.
- **Special rights** that make the matrix dynamic (§17.5)
  - **Switch** lets a process move from one domain to another and works because domains are also listed as objects so a process in Di can enter Dj only when switch is in access(i, j)
  - **Copy** is written as `*` after a right and lets a process copy that right for the same object into another domain so read with a star can be copied as read and the copy may drop the star which stops it being passed on
  - **Owner** lets a process add or remove any right in that object's column and the creator of an object normally gets it
  - **Control** applies to a domain treated as an object and lets a process in Di change or remove rights in the row of Dj
  - The access matrix itself is also a protected object
- **Who fills it in.** Users decide the entries (when a user creates an object, its column is added with the creator's initial entries); the OS decides the domain in which each process runs.

**Example (Fig 17.5).** Domains D1-D4, objects F1, F2, F3 and a printer: D1 can read F1 and F3; D2 can only print on the printer; D3 can read F2 and execute F3; D4 has D1's rights and in addition can write F1 and F3.

Draw/refer: Silberschatz Fig 17.5 (rows D1-D4, columns F1, F2, F3, printer).

**Disadvantages of an access list (§13.4.2, §17.6.5).**
- The list can be **long**: to let everybody read a file, every user must be listed, which is tedious and impossible if the users are not known in advance.
- The directory entry, formerly fixed-size, becomes **variable-size**, which complicates space management.
- **Every access** to the object must be checked by **searching the list**, which is time-consuming for long lists in a large system.
- The access-right information of one domain is **not localized** - it is spread over the lists of many objects - so determining the set of rights of a given domain is difficult.

---

### 2023-Q9b  [marks not printed (Q9 is a 5-mark Group E question)]
> **Question (as printed):** "What are the characteristics of Capability List?"

**Characteristics of a capability list (§17.6.3).**
- It is the **row** of the access matrix kept with a **domain**: one list per domain, each entry a pair <object, rights-set>; empty entries are dropped.
- Each object is named by a **capability** - its physical name or address, a secure pointer. To perform operation M on Oj the process names the capability for Oj; **possession of the capability means access is allowed**, so the system only has to check that it is valid (fast access check).
- The list is a **protected object**, maintained by the OS and never directly accessible by the process; capabilities must never migrate into an address space the user process can modify.
- Capabilities are distinguished from ordinary data either by a **tag** on every object (hardware/firmware enforced) or by splitting the address space into a user part and a capability part reachable only by the OS (segmented memory).
- It **localizes** the access information of a process, but does not correspond directly to users' needs (users think in terms of objects and who may use them).
- **Revocation** of capabilities may be inefficient (§17.7).

---


## 2022

### 2022-Q33  [2 marks]
> **Question (as printed):** "What are the characteristics of Capability List?"

**Characteristics of a capability list (§17.6.3).**
- It is the **row** of the access matrix kept with a **domain**: one list per domain, each entry a pair <object, rights-set>; empty entries are dropped.
- Each object is named by a **capability** - its physical name or address, a secure pointer. To perform operation M on Oj the process names the capability for Oj; **possession of the capability means access is allowed**, so the system only has to check that it is valid (fast access check).
- The list is a **protected object**, maintained by the OS and never directly accessible by the process; capabilities must never migrate into an address space the user process can modify.
- Capabilities are distinguished from ordinary data either by a **tag** on every object (hardware/firmware enforced) or by splitting the address space into a user part and a capability part reachable only by the OS (segmented memory).
- It **localizes** the access information of a process, but does not correspond directly to users' needs (users think in terms of objects and who may use them).
- **Revocation** of capabilities may be inefficient (§17.7).

---

### 2022-Q34  [2 marks]
> **Question (as printed):** "How does an implementation combination of access list and capability list help a system?"

**Combination of access lists and capabilities (§17.6.5).** Most systems use both. **First access:** when a process first tries to access an object, the **access list** is searched; if access is denied an exception occurs, otherwise a **capability** is created and attached to the process. **Later accesses** simply present the capability, which shows quickly that access is allowed. After the last access the capability is destroyed.

**Example - UNIX file system.** On open(), the directory is searched, the file's access list (permissions) is checked and a new entry is made in the process's **file table**; open returns an index into it. The entry holds a capability only for the allowed operations (read if opened for reading). All later read/write calls name the index, so a write on a read-only file is rejected by comparing the request with the capability. The file table is kept by the OS, so the user cannot corrupt it; the entry is deleted on close.

**How it helps:** the flexible, user-oriented specification of the access list is used once, and the cheap check of the capability is used on every later access - so protection is checked without a list search at each reference.

---

### 2022-Q35  [2 marks]
> **Question (as printed):** "How does a switch between domains occur?"

**Domain switching (§17.5, §17.4.1).** A process with a *dynamic* association to a domain can change from domain Di to domain Dj. To control this, **domains are included as objects in the access matrix**, and switching is an operation (**switch**) on the object Dj: a process in Di may switch to Dj **if and only if switch is in access(i, j)**. After the switch the process has the rights of row Dj.

In Fig 17.6 a process in D2 can switch to D3 or D4, a process in D4 can switch to D1, and one in D1 can switch to D2 (no other switches are allowed).

*How it happens in practice:* if each **user** is a domain, switching occurs when one user logs out and another logs in; if each **process** is a domain, when a process sends a message to another and waits for the reply; if each **procedure** is a domain, on a procedure call. In UNIX the **setuid bit** on an executable lets whoever runs it temporarily assume the identity (domain) of the file's owner.

![Access matrix with domains as objects (Fig 17.6): switch right](../images/ch17_domain_switch.png)

---


## 2021

### 2021-Q7b-i  [3+4 marks]
> **Question (as printed):** "What are the different implementation methods of Access Matrix? Briefly describe any one."
> *Printed as Q7b: methods of access-matrix implementation (3) + describe any one (4) + "What is Symmetric key encryption?" (3, a Security-chapter part).*

**Implementations of the access matrix (§17.6).** The matrix is large and **sparse** (most entries are empty), so it is stored in one of four ways.

1. **Global table (§17.6.1).** A single set of ordered triples **<domain, object, rights-set>**. When operation M is executed on object Oj in domain Di, the table is searched for a triple <Di, Oj, Rk> with M in Rk; if found the operation proceeds, otherwise an exception is raised.
   - *Demerits:* the table is usually too large for main memory, so extra I/O (or virtual memory) is needed; it cannot exploit groupings of objects or domains - an object readable by everyone needs a separate entry in every domain.
2. **Access lists for objects (§17.6.2).** Each **column** of the matrix is stored with its object as a list of pairs **<domain, rights-set>**; empty entries are discarded. A **default set** of rights may be added: the list is searched for <Di, Rk> with M in Rk, and if absent the default set is checked (or the default set is checked first, for speed).
   - *Merit:* corresponds directly to users' needs - the creator of an object states which domains may use it and how.
   - *Demerits:* the rights of one domain are scattered over many lists, so finding the rights of a given domain is difficult; every access needs a search of the list, which is slow for long lists.
3. **Capability lists for domains (§17.6.3).** Each **row** of the matrix is stored with its domain as a list of objects with the operations allowed on them. An object is named by its physical name or address, called a **capability**; to run operation M on Oj the process presents the capability for Oj, and mere possession means access is allowed. The list is a protected object kept by the OS and never directly accessible to the process; capabilities are told apart from data by a tag, or by keeping the list in a separate OS-only part of the address space.
   - *Merit:* localizes the information for a process; the system only checks that the capability is valid.
   - *Demerits:* does not correspond directly to users' needs; revocation of capabilities may be inefficient (§17.7).
4. **Lock-key mechanism (§17.6.4).** A compromise between access lists and capability lists. Each **object** has a list of unique bit patterns called **locks**; each **domain** has a list of **keys**. A process in a domain can access an object only if the domain holds a key matching one of the object's locks. The OS manages the keys; users cannot examine or modify them. Keys can be passed freely between domains, and rights are revoked by changing some of the object's locks.

Draw/refer: the matrix with a column circled (access list) and a row circled (capability list); Silberschatz §17.6.

---

### 2021-Q8b-i  [3 marks]
> **Question (as printed):** "What does Access Matrix contain?"
> *Printed as Q8b: "What does Access Matrix contain? How is Asymmetric key Encryption performed? ..." (3+7 marks). This entry answers the access-matrix part (3 marks).*

**Access matrix (Silberschatz 10e, §17.5).** The general model of protection viewed abstractly as a **matrix**. The **rows** represent **protection domains**, the **columns** represent **objects**, and each **entry** is a **set of access rights**. The entry *access(i, j)* is the set of operations that a process executing in domain Di may invoke on object Oj. (Because the column already names the object, the object name is left out of the right.)

**Contents of the access matrix:**
- **Rows - domains.** A domain is a collection of access rights, each an ordered pair <object-name, rights-set>; a process executes in one domain at a time (§17.4.1).
- **Columns - objects.** Hardware objects (CPU, memory segments, printers, disks, tape drives) and software objects (files, programs, semaphores); each has a unique name and is accessed only through well-defined operations.
- **Entries - rights sets.** Operations such as read, write, execute, print. An empty entry means no access at all. A process in Di can reach only the objects in row i, and only in the ways its entries allow.
- **Special rights** that make the matrix dynamic (§17.5)
  - **Switch** lets a process move from one domain to another and works because domains are also listed as objects so a process in Di can enter Dj only when switch is in access(i, j)
  - **Copy** is written as `*` after a right and lets a process copy that right for the same object into another domain so read with a star can be copied as read and the copy may drop the star which stops it being passed on
  - **Owner** lets a process add or remove any right in that object's column and the creator of an object normally gets it
  - **Control** applies to a domain treated as an object and lets a process in Di change or remove rights in the row of Dj
  - The access matrix itself is also a protected object
- **Who fills it in.** Users decide the entries (when a user creates an object, its column is added with the creator's initial entries); the OS decides the domain in which each process runs.

**Example (Fig 17.5).** Domains D1-D4, objects F1, F2, F3 and a printer: D1 can read F1 and F3; D2 can only print on the printer; D3 can read F2 and execute F3; D4 has D1's rights and in addition can write F1 and F3.

Draw/refer: Silberschatz Fig 17.5 (rows D1-D4, columns F1, F2, F3, printer).

---


## 2019

### 2019-Q9b-iii  [4 marks]
> **Question (as printed):** "Construct the *capability list* using the following information: <Domain, Object, right-set> as given below: {D1,O1, read & execute}, {D1, O3, execute}, {D1, D2, switch}, {D2,O1, write}, {D2, O2, write & execute}, {D2, O4, execute}, {D2, D1, switch}, {D3,O2, execute}, {D3, O3, write}, {D3, D2, switch}"
> *Printed as part of Q9b: "What are the different threats? What is *Public key encryption*? Construct the *capability list* ..." (3+3+4 marks). This entry answers the last part only (capability list, 4 marks).*

**Method (§17.6.3).** A capability list belongs to a **domain** - it is one **row** of the access matrix: the list of **<object, rights-set>** pairs (capabilities) for every non-empty entry in that row. So the given triples are grouped by domain. Domains D1, D2 can also appear as objects (right *switch*).

**Given triples:** {D1, O1, read & execute}; {D1, O3, execute}; {D1, D2, switch}; {D2, O1, write}; {D2, O2, write & execute}; {D2, O4, execute}; {D2, D1, switch}; {D3, O2, execute}; {D3, O3, write}; {D3, D2, switch}

**Step 1 - access matrix** (rows = domains, columns = objects, empty = no access):

| domain \ object | O1 | O2 | O3 | O4 | D1 | D2 |
|---|---|---|---|---|---|---|
| **D1** | read, execute |  | execute |  |  | switch |
| **D2** | write | write, execute |  | execute | switch |  |
| **D3** |  | execute | write |  |  | switch |

**Step 2 - capability list of each domain (one row each):**

- **D1**: <O1, {read, execute}>, <O3, {execute}>, <D2, {switch}>
- **D2**: <O1, {write}>, <O2, {write, execute}>, <O4, {execute}>, <D1, {switch}>
- **D3**: <O2, {execute}>, <O3, {write}>, <D2, {switch}>

**Check.** The three lists hold 10 capabilities, one for each of the 10 given triples. Reading the lists: a process in D1 may read and execute O1, execute O3 and switch to D2; in D2 it may write O1, write and execute O2, execute O4 and switch to D1; in D3 it may execute O2, write O3 and switch to D2. Since D3 has no switch entry in any other row, no domain can switch into D3 (it can only be the starting domain), and from D3 one can only reach D2 (then D1).

Draw/refer: three boxes D1, D2, D3, each with its list of <object, rights> pairs (as in Step 2).

---

### 2019-Q10b-ii  [2+5 marks]
> **Question (as printed):** "What does *Access Matrix* contain? How can it be implemented?"
> *Printed as Q10b: "What is *Symmetric key encryption*? What does *Access Matrix* contain? How can it be implemented?" (3+2+5 marks). This entry answers the access-matrix parts only (2 marks contents + 5 marks implementation).*

**Access matrix (Silberschatz 10e, §17.5).** The general model of protection viewed abstractly as a **matrix**. The **rows** represent **protection domains**, the **columns** represent **objects**, and each **entry** is a **set of access rights**. The entry *access(i, j)* is the set of operations that a process executing in domain Di may invoke on object Oj. (Because the column already names the object, the object name is left out of the right.)

**Contents of the access matrix:**
- **Rows - domains.** A domain is a collection of access rights, each an ordered pair <object-name, rights-set>; a process executes in one domain at a time (§17.4.1).
- **Columns - objects.** Hardware objects (CPU, memory segments, printers, disks, tape drives) and software objects (files, programs, semaphores); each has a unique name and is accessed only through well-defined operations.
- **Entries - rights sets.** Operations such as read, write, execute, print. An empty entry means no access at all. A process in Di can reach only the objects in row i, and only in the ways its entries allow.
- **Special rights** that make the matrix dynamic (§17.5)
  - **Switch** lets a process move from one domain to another and works because domains are also listed as objects so a process in Di can enter Dj only when switch is in access(i, j)
  - **Copy** is written as `*` after a right and lets a process copy that right for the same object into another domain so read with a star can be copied as read and the copy may drop the star which stops it being passed on
  - **Owner** lets a process add or remove any right in that object's column and the creator of an object normally gets it
  - **Control** applies to a domain treated as an object and lets a process in Di change or remove rights in the row of Dj
  - The access matrix itself is also a protected object
- **Who fills it in.** Users decide the entries (when a user creates an object, its column is added with the creator's initial entries); the OS decides the domain in which each process runs.

**Example (Fig 17.5).** Domains D1-D4, objects F1, F2, F3 and a printer: D1 can read F1 and F3; D2 can only print on the printer; D3 can read F2 and execute F3; D4 has D1's rights and in addition can write F1 and F3.

Draw/refer: Silberschatz Fig 17.5 (rows D1-D4, columns F1, F2, F3, printer).

**Implementations of the access matrix (§17.6).** The matrix is large and **sparse** (most entries are empty), so it is stored in one of four ways.

1. **Global table (§17.6.1).** A single set of ordered triples **<domain, object, rights-set>**. When operation M is executed on object Oj in domain Di, the table is searched for a triple <Di, Oj, Rk> with M in Rk; if found the operation proceeds, otherwise an exception is raised.
   - *Demerits:* the table is usually too large for main memory, so extra I/O (or virtual memory) is needed; it cannot exploit groupings of objects or domains - an object readable by everyone needs a separate entry in every domain.
2. **Access lists for objects (§17.6.2).** Each **column** of the matrix is stored with its object as a list of pairs **<domain, rights-set>**; empty entries are discarded. A **default set** of rights may be added: the list is searched for <Di, Rk> with M in Rk, and if absent the default set is checked (or the default set is checked first, for speed).
   - *Merit:* corresponds directly to users' needs - the creator of an object states which domains may use it and how.
   - *Demerits:* the rights of one domain are scattered over many lists, so finding the rights of a given domain is difficult; every access needs a search of the list, which is slow for long lists.
3. **Capability lists for domains (§17.6.3).** Each **row** of the matrix is stored with its domain as a list of objects with the operations allowed on them. An object is named by its physical name or address, called a **capability**; to run operation M on Oj the process presents the capability for Oj, and mere possession means access is allowed. The list is a protected object kept by the OS and never directly accessible to the process; capabilities are told apart from data by a tag, or by keeping the list in a separate OS-only part of the address space.
   - *Merit:* localizes the information for a process; the system only checks that the capability is valid.
   - *Demerits:* does not correspond directly to users' needs; revocation of capabilities may be inefficient (§17.7).
4. **Lock-key mechanism (§17.6.4).** A compromise between access lists and capability lists. Each **object** has a list of unique bit patterns called **locks**; each **domain** has a list of **keys**. A process in a domain can access an object only if the domain holds a key matching one of the object's locks. The OS manages the keys; users cannot examine or modify them. Keys can be passed freely between domains, and rights are revoked by changing some of the object's locks.

Draw/refer: the matrix with a column circled (access list) and a row circled (capability list); Silberschatz §17.6.
