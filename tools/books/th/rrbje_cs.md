# RRB JE Computer Science and IT: Core Concepts

These notes are for candidates preparing for the Technical Abilities paper (Computer Science and Information Technology group) of RRB Junior Engineer CBT 2, at diploma and JE level. They cover the PC and peripherals, computer organisation, operating systems, DBMS and SQL, data structures and algorithms, programming in C, C++ and Java, computer networks, web technologies, software engineering and information security. Each section ends with the most common traps.

## RRB JE Computer Science: Computer Fundamentals, PC Hardware and Peripherals

### Generations and basic organisation

- Generations: first vacuum tubes (ENIAC, UNIVAC), second transistors, third integrated circuits, fourth microprocessors (VLSI, personal computers), fifth ULSI and artificial intelligence.
- A computer has an **input unit**, a **CPU** (ALU for arithmetic and logic, control unit for directing operations, and registers), **memory** and an **output unit**.
- **BIOS** or **UEFI** firmware on the motherboard runs the **POST** (power-on self-test), then loads the boot loader, which loads the operating system. A **CMOS battery** keeps the clock and settings.

### Memory hierarchy and units

- Fastest and costliest per bit first: **registers, cache (L1, L2, L3), RAM, SSD or hard disk, tape**. Capacity rises down the list. RAM is volatile; ROM is not.
- Units: 1 nibble = 4 bits, 1 byte = 8 bits, 1 KB = 2¹⁰ bytes = 1024 bytes, 1 MB = 2²⁰ bytes, 1 GB = 2³⁰ bytes, 1 TB = 2⁴⁰ bytes.

### Storage devices

- **Hard disk**: platters divided into **tracks** and **sectors**; the same track on all surfaces forms a **cylinder**. Access time = seek time + rotational latency + transfer time. Average rotational latency = half a rotation.
- Disk capacity = surfaces × tracks per surface × sectors per track × bytes per sector.
- **SSD**: NAND flash, no moving parts, faster than a hard disk.

Worked examples: a 7200 rpm disk takes 60/7200 = 8.33 ms per rotation, so average rotational latency is about 4.17 ms. A disk with 8 surfaces, 1000 tracks per surface, 64 sectors per track and 512 bytes per sector holds 8 × 1000 × 64 × 512 = 262,144,000 bytes = 250 MB (binary).

### Input and output devices

- **Input**: keyboard, mouse, scanner, light pen, touch screen, barcode reader, **OMR** (optical mark reader for answer sheets), **OCR** (optical character recognition), **MICR** (magnetic ink character recognition, for bank cheques).
- **Output**: monitor, printer, plotter, speakers, projector.
- **Printers**: impact (dot matrix, daisy wheel, line printers) and non-impact (inkjet, laser, thermal). Speed is quoted in characters per second (dot matrix), lines per minute (line printers) and pages per minute (laser). A **plotter** draws large engineering drawings.
- **Ports**: USB (2.0 up to 480 Mbit/s, 3.0 up to 5 Gbit/s), HDMI (digital), VGA (analog video), RJ-45 (Ethernet), RJ-11 (telephone).

Worked example: a 1920 × 1080 screen at 24-bit colour needs 1920 × 1080 × 3 = 6,220,800 bytes, about 5.93 MB, per frame.

### Software

- **System software** (OS, drivers, utilities, translators) runs the machine; **application software** (word processors, browsers) serves users.
- **Assembler** converts assembly language to machine code. **Compiler** translates the whole high-level program at once and reports all errors together. **Interpreter** translates and runs line by line. **Linker** joins object files and libraries; **loader** places the program in memory.
- Languages: machine language (binary), assembly language (mnemonics), high-level languages.

### Common traps

- 1 KB is 1024 bytes in computer memory, not 1000.
- MICR is used for cheques; OMR for answer sheets.
- A compiler translates the whole program before running; an interpreter works line by line.

## RRB JE Computer Science: Data Representation and Computer Organisation

### Number representation

- Binary, octal (group bits in threes) and hexadecimal (group bits in fours). (156)₁₀ = (10011100)₂ = (234)₈ = (9C)₁₆.
- **2's complement**: invert all bits and add 1. An n-bit signed range is −2^(n−1) to 2^(n−1) − 1. **Overflow** occurs when two numbers of the same sign give a result of the opposite sign.
- **IEEE 754 floating point**: single precision has 1 sign bit, 8 exponent bits (bias 127) and 23 fraction bits; double precision has 1, 11 (bias 1023) and 52.
- Character codes: ASCII (7-bit), Unicode (UTF-8, UTF-16). **NAND and NOR are universal gates**.

Worked example: 5.75 = 101.11₂ = 1.0111 × 2². Sign 0, exponent 2 + 127 = 129 = 10000001, fraction 0111 followed by zeros. Single precision pattern = 40B80000 in hex.

### CPU organisation

- Registers: **PC** (address of the next instruction), **IR** (current instruction), **MAR** (memory address), **MDR or MBR** (data to or from memory), accumulator, general-purpose registers, status (flag) register, stack pointer.
- **Instruction cycle**: fetch, decode, operand fetch, execute, write back.
- **Control unit**: **hardwired** (fast, used in RISC designs) or **microprogrammed** (flexible, easier to modify, used in CISC designs).
- **Buses**: the address bus is one-way from CPU to memory; the data bus is two-way; the control bus carries read, write and interrupt signals. An n-bit address bus addresses 2^n locations (32 bits address 4 GB of bytes).
- **Von Neumann architecture** stores program and data in one memory (the "Von Neumann bottleneck"). **Harvard architecture** uses separate memories and buses.

### Addressing modes

| Mode | Operand is |
|---|---|
| Immediate | In the instruction itself |
| Direct | At the address given in the instruction |
| Indirect | At the address stored at the address given |
| Register | In a register |
| Register indirect | At the address held in a register |
| Indexed | At base address plus index register |
| Relative | At PC plus offset (used in branches) |

### RISC and CISC

- **RISC** (ARM, MIPS): few simple fixed-length instructions, mostly one cycle each, many registers, only load and store touch memory.
- **CISC** (Intel x86): many complex variable-length instructions taking several cycles, many of which access memory.

### Pipelining

- A k-stage pipeline completes n instructions in k + n − 1 cycles instead of nk. Speed-up = nk/(k + n − 1), approaching k for large n.
- **Hazards**: structural (resource conflict), data (RAW, WAR, WAW dependencies) and control (branches). Remedies include forwarding, stalls and branch prediction.

Worked example: 100 instructions in a 5-stage pipeline take 104 cycles instead of 500, a speed-up of about 4.81.

### Cache memory

- Works because of **locality of reference**: temporal (recently used items are used again) and spatial (nearby items are used soon).
- **Hit ratio** h = hits/total accesses. When a miss goes straight to main memory, average access time = h × Tc + (1 − h) × Tm.
- **Mapping**: direct (block goes to line = block number mod number of lines), fully associative (any line) and set-associative (any line within one set).
- **Replacement**: LRU, FIFO, random. **Write policies**: write-through (memory updated each time) and write-back (memory updated when the block is replaced).

Worked examples: h = 0.9, Tc = 10 ns, Tm = 100 ns give 0.9 × 10 + 0.1 × 100 = 19 ns. In a 16-line direct-mapped cache, block 100 goes to line 100 mod 16 = 4.

### Input-output methods

- **Programmed I/O** wastes CPU time polling; **interrupt-driven I/O** lets the device signal when ready; **DMA** moves blocks between device and memory without the CPU.

### Common traps

- The program counter holds the address of the next instruction, not the current one.
- Pipelining improves throughput, not the time of a single instruction.
- Direct mapping is the simplest cache mapping but suffers conflict misses.

## RRB JE Computer Science: Operating System Processes, Scheduling and Deadlocks

### Operating system basics

- An OS manages processes, memory, files, devices and security, and provides a user interface and system calls.
- Types: batch, **multiprogramming** (several programs in memory to keep the CPU busy), **time-sharing** (CPU time sliced among users), multiprocessing, **real-time** (hard and soft), distributed and embedded.
- **Monolithic** kernels (Linux) run all services in kernel space; **microkernels** keep only minimal services there.
- A **system call** requests an OS service; the **shell** is the command interpreter.

### Processes and threads

- A **program** is passive code; a **process** is a program in execution with its own memory and resources.
- The **PCB** (process control block) stores process ID, state, program counter, registers, scheduling and memory information and open files.
- **States**: new, ready, running, waiting (blocked), terminated. A running process moves to waiting on an I/O request and back to ready when it completes.
- **Context switch**: saving one process's state and loading another's; it is pure overhead.
- **Threads** within a process share code, data and open files but each has its own stack, registers and program counter. Creating and switching threads is cheaper than for processes.

### CPU scheduling

- **Turnaround time** = completion − arrival; **waiting time** = turnaround − burst. Other measures: CPU utilisation, throughput, response time.

| Algorithm | Type | Notes |
|---|---|---|
| FCFS | Non-preemptive | Simple; convoy effect |
| SJF | Non-preemptive | Minimum average waiting time; long jobs may starve |
| SRTF | Preemptive SJF | Shortest remaining time first |
| Priority | Either | Starvation, cured by **aging** |
| Round robin | Preemptive | Time quantum; suits time-sharing; a very large quantum behaves like FCFS |
| Multilevel feedback queue | Preemptive | Processes move between queues |

Worked example: P1 = 24, P2 = 3 and P3 = 3 ms, all arriving at 0.
- FCFS (P1, P2, P3): waiting times 0, 24, 27; average 17 ms.
- SJF (P2, P3, P1): waiting times 0, 3, 6; average 3 ms.
- Round robin with quantum 4: P1 runs 0 to 4, P2 4 to 7, P3 7 to 10, P1 10 to 30. Waiting times P1 = 6, P2 = 4, P3 = 7; average about 5.67 ms.

### Process synchronisation

- A **race condition** arises when the result depends on the order of access to shared data. The code that touches shared data is the **critical section**.
- A solution must ensure **mutual exclusion**, **progress** and **bounded waiting**. Peterson's algorithm solves it for two processes.
- **Semaphore**: an integer accessed only through wait (P, decrement) and signal (V, increment). **Binary semaphore** (mutex) takes 0 or 1; **counting semaphore** any non-negative value. A **monitor** is a higher-level construct.
- Classic problems: producer-consumer (bounded buffer), readers-writers, dining philosophers.

Worked example: a counting semaphore starts at 10; after 6 wait and 4 signal operations its value is 10 − 6 + 4 = 8.

### Deadlock

- Four necessary conditions (all must hold): **mutual exclusion**, **hold and wait**, **no preemption** and **circular wait**.
- Handling: **prevention** (break one condition), **avoidance** (**Banker's algorithm** keeps the system in a safe state; Need = Max − Allocation), **detection and recovery**, or ignoring it (ostrich approach).
- In a resource allocation graph with single-instance resources, a cycle means deadlock. With multiple instances, a cycle is necessary but not sufficient.

Worked example: n processes each need at most k units of a resource. Deadlock is impossible if the total units R ≥ n(k − 1) + 1. For 3 processes needing 4 units each, R must be at least 10.

### Common traps

- SJF gives the minimum average waiting time but needs burst times in advance.
- Turnaround time includes waiting time; waiting time excludes burst time.
- A cycle in a resource graph guarantees deadlock only for single-instance resources.

## RRB JE Computer Science: Memory Management, Virtual Memory, Files and Disks

### Contiguous allocation

- **Fixed partitions** waste space inside partitions (**internal fragmentation**). **Variable partitions** leave scattered holes (**external fragmentation**), removed by **compaction**.
- Placement strategies: **first fit** (first hole large enough; fast), **best fit** (smallest adequate hole), **worst fit** (largest hole).

### Paging and segmentation

- **Paging** divides logical memory into fixed-size **pages** and physical memory into equal **frames**. It removes external fragmentation but can leave internal fragmentation in the last page.
- Logical address = page number + offset. With page size 2^d, the offset has d bits.
- The **page table** maps pages to frames. A **TLB** (translation lookaside buffer) caches recent mappings.
- Effective access time with TLB = h(t + m) + (1 − h)(t + 2m), where t is TLB time and m memory time.
- **Segmentation** divides a program into variable-size logical units (code, data, stack); it suffers external fragmentation.

Worked examples: a 32-bit logical address with 4 KB pages has a 12-bit offset and a 20-bit page number, so the page table has 2²⁰ entries; at 4 bytes per entry it occupies 4 MB. With t = 20 ns, m = 100 ns and h = 0.8, EAT = 0.8 × 120 + 0.2 × 220 = 140 ns.

### Virtual memory

- Lets a process run with only part of it in RAM, using **demand paging**. A reference to a page not in memory causes a **page fault**.
- **Page replacement**: **FIFO** (can show **Belady's anomaly**: more frames, more faults), **optimal** (replace the page not needed for the longest time; fewest faults, used as a benchmark), **LRU** (replace the least recently used page).
- **Thrashing**: the system spends more time paging than executing, usually when too many processes are loaded. The **working set** model controls it.

Worked example: reference string 1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5.
- FIFO with 3 frames gives 9 faults; with 4 frames 10 faults (Belady's anomaly).
- LRU with 3 frames gives 10 faults.
- Optimal with 3 frames gives 7 faults.

### File systems

- Access methods: sequential, direct (random) and indexed.
- Directory structures: single-level, two-level, tree (hierarchical) and acyclic graph (shared files).
- **Allocation**: contiguous (fast, but external fragmentation), linked (no random access; FAT is a table-based variant) and indexed (an index block per file; Unix uses **inodes**).
- Free space is tracked with a **bitmap** or a free list.
- File systems: FAT32 (maximum file size 4 GB), NTFS (Windows), ext4 (Linux).
- Unix permissions: read 4, write 2, execute 1 for owner, group and others. chmod 755 gives rwxr-xr-x; 644 gives rw-r--r--.

### Disk scheduling

| Algorithm | Behaviour |
|---|---|
| FCFS | Requests in arrival order |
| SSTF | Nearest request first; may starve distant requests |
| SCAN (elevator) | Moves to one end, then reverses |
| C-SCAN | Moves to one end, jumps back to the start, serves in one direction only |
| LOOK, C-LOOK | Like SCAN and C-SCAN but turn at the last request |

Worked example: head at cylinder 53, queue 98, 183, 37, 122, 14, 124, 65, 67. FCFS head movement = 640 cylinders. SSTF order 65, 67, 37, 14, 98, 122, 124, 183 gives 236 cylinders.

### RAID

- RAID 0 is striping with no redundancy; RAID 1 mirroring; RAID 5 striping with distributed parity (survives one disk failure); RAID 6 double parity (survives two).

### Common traps

- Paging causes internal fragmentation; segmentation causes external fragmentation.
- Belady's anomaly affects FIFO, not LRU or optimal.
- Optimal replacement cannot be implemented in practice because it needs future knowledge.

## RRB JE Computer Science: DBMS Concepts, ER Model and Normalisation

### DBMS basics

- A DBMS reduces redundancy and inconsistency and provides sharing, security, integrity, concurrency control and recovery.
- **Three-schema architecture**: internal (physical storage), conceptual (logical structure) and external (user views).
- **Physical data independence**: changing storage without changing the conceptual schema. **Logical data independence**: changing the conceptual schema without changing views; harder to achieve.
- Data models: hierarchical, network, **relational** (proposed by E. F. Codd in 1970), object-oriented, NoSQL. **Metadata** (data about data) is kept in the **data dictionary**.

### SQL command groups

| Group | Commands |
|---|---|
| DDL | CREATE, ALTER, DROP, TRUNCATE, RENAME |
| DML | SELECT, INSERT, UPDATE, DELETE |
| DCL | GRANT, REVOKE |
| TCL | COMMIT, ROLLBACK, SAVEPOINT |

### ER model

- **Entity** (rectangle), **weak entity** (double rectangle; has no key of its own and depends on an owner entity), **attribute** (ellipse), **key attribute** (underlined), **multivalued attribute** (double ellipse), **derived attribute** (dashed ellipse), **relationship** (diamond), identifying relationship (double diamond).
- **Cardinality**: one-to-one, one-to-many, many-to-many. **Participation**: total (double line) or partial (single line).

### Relational model and keys

- Relation = table, tuple = row, attribute = column, **domain** = set of allowed values, **degree** = number of attributes, **cardinality** = number of tuples.
- **Super key**: any set of attributes that identifies tuples uniquely. **Candidate key**: a minimal super key. **Primary key**: the chosen candidate key (unique, not null). **Alternate key**: other candidate keys. **Foreign key**: refers to the primary key of another table. **Composite key**: has more than one attribute.
- Integrity rules: **domain**, **entity integrity** (primary key cannot be null) and **referential integrity** (a foreign key must match an existing key or be null).

Worked example: R(A, B, C, D) with candidate key A alone has 2³ = 8 super keys (A with any subset of B, C, D).

### Relational algebra

- Fundamental operations: **select** σ (rows), **project** π (columns), **union**, **set difference**, **Cartesian product** and **rename** ρ.
- Derived: intersection, natural join, theta join, outer joins and division.
- A Cartesian product of relations with m and n tuples has m × n tuples, and its degree is the sum of the two degrees.
- Union and difference need **union-compatible** relations (same degree and matching domains).

### Functional dependencies and normal forms

- X → Y means equal X values always give equal Y values.
- **Armstrong's axioms**: reflexivity, augmentation and transitivity; union, decomposition and pseudo-transitivity follow from them.
- **Attribute closure** X+ is the set of attributes determined by X. X is a super key if X+ contains all attributes.

| Normal form | Condition |
|---|---|
| 1NF | All values atomic; no repeating groups |
| 2NF | 1NF and no non-prime attribute depends on part of a candidate key (no partial dependency) |
| 3NF | 2NF and no transitive dependency; for every X → A, X is a super key or A is prime |
| BCNF | For every non-trivial X → A, X is a super key |
| 4NF | BCNF and no non-trivial multivalued dependency |
| 5NF | No join dependency that is not implied by candidate keys |

- Poor design causes **insertion, deletion and update anomalies**.
- A decomposition into R1 and R2 is **lossless** if their common attributes form a key of R1 or R2. 3NF decomposition can always be lossless and dependency preserving; BCNF is always lossless but not always dependency preserving.

Worked example: R(A, B, C, D) with A → B, B → C and C → D. A+ = ABCD, so A is the only candidate key. There is no partial dependency (the key has one attribute), so R is in 2NF, but B → C and C → D are transitive, so it is not in 3NF.

### Common traps

- Every candidate key is a super key, but not every super key is a candidate key.
- BCNF is stricter than 3NF.
- TRUNCATE is DDL; DELETE is DML.

## RRB JE Computer Science: SQL, Transactions and Indexing

### Query structure

- Clause order: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY. Logical evaluation order: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY.
- **WHERE** filters rows before grouping; **HAVING** filters groups after aggregation.
- Aggregates: COUNT, SUM, AVG, MIN, MAX. COUNT(\*) counts all rows; COUNT(column) and the other aggregates ignore NULLs.
- **BETWEEN** is inclusive of both ends. **LIKE** uses % (any string) and _ (exactly one character). Test NULL with IS NULL, never with an equals sign. DISTINCT removes duplicates. ORDER BY is ascending by default.
- **UNION** removes duplicates; **UNION ALL** keeps them.

### Joins and constraints

- **Inner join**: matching rows only. **Left outer join**: all rows of the left table, NULLs where no match. **Right outer** and **full outer** joins likewise. **Cross join**: Cartesian product. **Self join**: a table joined with itself.
- Constraints: PRIMARY KEY, FOREIGN KEY, UNIQUE (allows NULL in most systems), NOT NULL, CHECK, DEFAULT.
- **DELETE** removes chosen rows and can be rolled back; **TRUNCATE** removes all rows quickly, keeping the structure; **DROP** removes the table itself.
- A **view** is a stored query (virtual table). A **correlated subquery** refers to the outer query and runs once per outer row.

Worked example (query): the second highest salary is found by SELECT MAX(salary) FROM emp WHERE salary < (SELECT MAX(salary) FROM emp).

Worked example (grouping): table Emp has rows (A, HR, 30000), (B, HR, 40000), (C, IT, 50000), (D, IT, NULL), (E, Sales, 20000). SELECT dept, COUNT(salary), AVG(salary) FROM Emp GROUP BY dept gives HR 2 and 35000, IT 1 and 50000, Sales 1 and 20000. COUNT(\*) for IT would be 2. Adding HAVING COUNT(salary) > 1 leaves only HR.

### Transactions and ACID

- **Atomicity**: all or nothing (undo log). **Consistency**: the database moves between valid states. **Isolation**: concurrent transactions do not interfere. **Durability**: committed changes survive failures (redo log).
- Transaction states: active, partially committed, committed, failed, aborted.
- Concurrency problems: **lost update**, **dirty read** (reading uncommitted data), **unrepeatable read** and **phantom read**.
- **Isolation levels** from weakest: read uncommitted, read committed, repeatable read, serializable.
- **Serializability**: a schedule is **conflict serializable** if its precedence graph has no cycle. For n transactions there are n! serial schedules.

### Locking and recovery

- **Shared (S)** locks allow reading by many; **exclusive (X)** locks allow one writer.
- **Two-phase locking**: a growing phase (only acquire) then a shrinking phase (only release). It guarantees conflict serializability but not freedom from deadlock. **Strict 2PL** holds exclusive locks until commit, avoiding cascading rollback.
- **Write-ahead logging** writes the log record before the data; **checkpoints** shorten recovery.

### Indexing

- **Primary (clustered)** index follows the physical order of the file; **secondary** index does not. **Dense** index has an entry for every record; **sparse** index for some.
- **B+ tree**: all records (or pointers) at leaf level, leaves linked for range queries, balanced height; the usual DBMS index. **Hash index** suits equality searches only.

### Common traps

- Aggregate functions cannot be used in a WHERE condition; use HAVING.
- AVG ignores NULLs, so it divides by the count of non-null values.
- Two-phase locking can still deadlock.

## RRB JE Computer Science: Data Structures

### Arrays and linked lists

- Array element address (0-based): base + i × size. For an m × n array, row-major: base + (i × n + j) × size; column-major: base + (j × m + i) × size.
- Arrays give O(1) random access but costly insertion and deletion. **Linked lists** (singly, doubly, circular) give O(1) insertion at the head but O(n) search and no random access.

Worked example: an int array A[10][20] (4 bytes per element) at base 1000. A[3][5] row-major = 1000 + (3 × 20 + 5) × 4 = 1260; column-major = 1000 + (5 × 10 + 3) × 4 = 1212.

### Stacks

- **LIFO**. Operations push, pop and peek, all O(1). Errors: overflow (push on full) and underflow (pop on empty).
- Uses: function calls and recursion, expression evaluation, undo, parenthesis matching.
- Infix to postfix: A + B × C becomes A B C × +; (A + B) × C − D/E becomes A B + C × D E / −.

Worked example: evaluate postfix 2 3 4 × + 5 −. 3 × 4 = 12; 2 + 12 = 14; 14 − 5 = 9.

### Queues

- **FIFO**: insert at rear, delete from front. A **circular queue** of size n is full when (rear + 1) mod n = front. A **deque** allows both ends. A **priority queue** is usually a heap.
- Uses: CPU scheduling, breadth-first search, buffers.

### Trees

- In a binary tree: at most 2^i nodes at level i (root at level 0); at most 2^(h+1) − 1 nodes in a tree of height h; n nodes have n − 1 edges; leaves = nodes with two children + 1.
- **Traversals**: preorder (root, left, right), inorder (left, root, right), postorder (left, right, root), level order (breadth first).
- **Binary search tree**: left subtree smaller, right larger; inorder traversal gives sorted order. Search is O(log n) on average but O(n) when skewed.
- **AVL tree**: balance factor of every node is −1, 0 or +1, restored by LL, RR, LR and RL rotations; operations O(log n).
- **Heap**: complete binary tree; in a max-heap every parent is at least its children. In an array (0-based), children of i are at 2i + 1 and 2i + 2. Build heap O(n); insert and delete O(log n).

Worked example: a tree with root A, left child B (children D and E) and right child C gives preorder A B D E C, inorder D B E A C, postorder D E B C A.

### Graphs

- Representation: **adjacency matrix** (V² space, quick edge test) or **adjacency list** (V + E space, suits sparse graphs).
- An undirected simple graph has at most n(n − 1)/2 edges; the sum of degrees is 2E. A spanning tree has V − 1 edges.
- **BFS** uses a queue and finds shortest paths in unweighted graphs. **DFS** uses a stack or recursion and is used for topological sorting and cycle detection.
- **Minimum spanning tree**: Kruskal (sort edges, add if no cycle) and Prim (grow from a vertex).
- **Shortest paths**: Dijkstra (non-negative weights), Bellman-Ford (allows negative weights and detects negative cycles), Floyd-Warshall (all pairs, O(V³)).

### Hashing

- h(k) = k mod m is a common hash function. Collisions are handled by **chaining** or **open addressing** (linear probing, quadratic probing, double hashing). Load factor α = n/m.

Worked example: keys 23, 43, 13 and 27 into a table of size 10 with linear probing: 23 goes to slot 3, 43 to slot 4, 13 to slot 5 and 27 to slot 7.

### Common traps

- Inorder traversal of a BST, not preorder, gives sorted output.
- A heap is complete but not necessarily sorted.
- Dijkstra's algorithm fails with negative edge weights.

## RRB JE Computer Science: Algorithms, Sorting and Complexity

### Analysis

- **Big O** gives an upper bound, **Omega** a lower bound and **Theta** a tight bound.
- Growth order: 1 < log n < √n < n < n log n < n² < n³ < 2^n < n!.

### Sorting

| Algorithm | Best | Average | Worst | Stable | Extra space |
|---|---|---|---|---|---|
| Bubble | n (with swap flag) | n² | n² | Yes | O(1) |
| Selection | n² | n² | n² | No | O(1) |
| Insertion | n | n² | n² | Yes | O(1) |
| Merge | n log n | n log n | n log n | Yes | O(n) |
| Quick | n log n | n log n | n² | No | O(log n) stack |
| Heap | n log n | n log n | n log n | No | O(1) |

- Quick sort hits its worst case when the pivot is always the smallest or largest element, such as already sorted input with the first element as pivot.
- Selection sort makes at most n − 1 swaps. Insertion sort is best for nearly sorted data.
- Comparison sorts cannot beat n log n in the worst case; **counting** and **radix** sorts can be linear for restricted keys.

Worked example: one bubble sort pass on 5, 1, 4, 2, 8 gives 1, 4, 2, 5, 8.

### Searching

- **Linear search**: O(n), works on unsorted data.
- **Binary search**: O(log n) on sorted arrays; at most ⌊log₂ n⌋ + 1 comparisons.
- **Hashing**: O(1) on average.

Worked example: binary search in 1000 sorted elements needs at most ⌊log₂ 1000⌋ + 1 = 9 + 1 = 10 comparisons.

### Recurrences

| Recurrence | Solution | Example |
|---|---|---|
| T(n) = T(n/2) + c | O(log n) | Binary search |
| T(n) = 2T(n/2) + n | O(n log n) | Merge sort |
| T(n) = T(n − 1) + n | O(n²) | Quick sort worst case |
| T(n) = 2T(n − 1) + 1 | O(2^n) | Tower of Hanoi |

- Tower of Hanoi with n discs needs 2^n − 1 moves (7 for 3 discs).
- **Master theorem** for T(n) = aT(n/b) + f(n) compares f(n) with n^(log_b a).

### Design techniques

| Technique | Examples |
|---|---|
| Divide and conquer | Merge sort, quick sort, binary search, Strassen's matrix multiplication |
| Greedy | Kruskal, Prim, Dijkstra, Huffman coding, fractional knapsack, activity selection |
| Dynamic programming | 0/1 knapsack, longest common subsequence, matrix chain multiplication, Floyd-Warshall |
| Backtracking | N-queens, sudoku, subset sum |
| Branch and bound | Travelling salesman, 0/1 knapsack |

- Dynamic programming stores solutions of overlapping subproblems; naive recursive Fibonacci is exponential while the DP version is linear.

Worked example (fractional knapsack): capacity 50 with items (value 60, weight 10), (100, 20) and (120, 30). Value per weight is 6, 5 and 4. Take the first two fully (weight 30, value 160) and 20/30 of the third (value 80): total 240.

### Complexity classes

- **P**: solvable in polynomial time. **NP**: solutions checkable in polynomial time. **NP-complete**: in NP and as hard as any NP problem (SAT was the first). **NP-hard**: at least that hard, not necessarily in NP.
- The **halting problem** is undecidable.

### Common traps

- Merge sort needs O(n) extra space; heap sort does not.
- Quick sort's average is n log n but its worst case is n².
- 0/1 knapsack needs dynamic programming; the greedy method solves only the fractional version.

## RRB JE Computer Science: Programming in C, C++ and Java

### C basics

- Developed by Dennis Ritchie at Bell Labs in 1972; procedural and often called a middle-level language.
- Build stages: preprocessing (header inclusion and macros), compilation, assembly and linking. Execution starts at main().
- Typical sizes on modern compilers: char 1 byte, int 4, float 4, double 8 (sizes are compiler dependent; the sizeof operator gives them). Format specifiers: %d, %f, %c, %s, %x, %p.
- **Integer division** truncates: 7/2 = 3 and 7 % 2 = 1.
- **Increment**: with x = 5, y = x++ gives y = 5, x = 6; y = ++x gives both 6.
- **Bitwise**: 5 & 3 = 1, 5 | 3 = 7, 5 ^ 3 = 6, 5 left-shifted by 1 = 10.
- Precedence runs from unary, multiplicative and additive operators down through relational, logical AND, logical OR and conditional, to assignment and comma (lowest).
- **Loops**: for, while (entry controlled) and do-while (exit controlled, runs at least once). In a switch, a missing break makes control fall through to the next case.
- **Storage classes**: auto, register, static (keeps its value between calls, default 0) and extern.
- **Strings** end with the null character '\0'; strlen does not count it, so "RRB" needs 4 bytes.
- **Pointers**: & gives an address and the indirection operator reads the value at it. Adding 1 to a pointer moves it by the size of the pointed type. An array name acts as a pointer to its first element, so a[i] and the value at (a + i) are the same.
- **Call by value** copies arguments; **call by reference** (passing addresses) lets the function change the caller's variables.
- **Dynamic memory**: malloc (uninitialised), calloc (zero-filled), realloc, free. Forgetting free causes a **memory leak**; using freed memory is a **dangling pointer** error.
- **Structure** size is at least the sum of its members; **union** size equals its largest member because members share memory.

Worked examples: for (i = 0; i < 5; i += 2) prints 0 2 4. With int a[5] = {10, 20, 30, 40, 50}, a[2] is 30, and an int pointer to a[0] advanced by 2 points to 30.

### Object-oriented concepts

- **Class**: a blueprint. **Object**: an instance of a class.
- **Encapsulation**: data and methods bundled, with data hidden behind access control.
- **Abstraction**: showing only essential features (abstract classes, interfaces).
- **Inheritance**: a derived class reuses a base class ("is-a"). Types: single, multiple, multilevel, hierarchical, hybrid.
- **Polymorphism**: compile-time (function and operator overloading) and run-time (overriding through virtual functions).

### C++ points

- Created by Bjarne Stroustrup as "C with classes".
- **Constructors** (default, parameterised, copy) have the class name and no return type; the **destructor** has a tilde before the name and takes no arguments.
- Class members are private by default; struct members are public by default.
- **Virtual functions** enable run-time polymorphism; a pure virtual function makes a class abstract.
- The diamond problem of multiple inheritance is solved by **virtual base classes**.

### Java points

- Developed by James Gosling at Sun Microsystems, released in 1995. Source compiles to **bytecode** that runs on the **JVM**, hence "write once, run anywhere".
- **JDK** = JRE + development tools; **JRE** = JVM + class libraries.
- No explicit pointers; **automatic garbage collection**; multiple inheritance of classes is not allowed, but a class can implement several **interfaces**.
- Primitive types: byte 1, short 2, int 4, long 8, float 4, double 8, char 2 (Unicode), boolean.
- **String** objects are immutable; StringBuilder is mutable.
- Keywords: final (constant variable, method that cannot be overridden, class that cannot be inherited), static, abstract, extends, implements, super, this.
- Access modifiers from most to least restrictive: private, default (package), protected, public.
- Exceptions: try, catch, finally, throw, throws. **Checked** exceptions are checked at compile time (IOException); **unchecked** ones at run time (ArithmeticException, NullPointerException).

### Common traps

- A do-while loop always runs at least once.
- Java has no multiple inheritance of classes, only of interfaces.
- Overloading is compile-time polymorphism; overriding is run-time polymorphism.
- strlen excludes the terminating null character.

## RRB JE Computer Science: Computer Networks and IP Addressing

### Network types and topologies

- **LAN** (building or campus), **MAN** (city), **WAN** (country or world).
- Topologies: bus, star (most common; failure of the hub or switch stops the network), ring, mesh (n(n − 1)/2 links for n nodes, most reliable), tree and hybrid.

### OSI and TCP/IP models

| Layer | Function | Data unit | Examples |
|---|---|---|---|
| 7 Application | User services | Data | HTTP, FTP, SMTP, DNS |
| 6 Presentation | Translation, encryption, compression | Data | JPEG, TLS functions |
| 5 Session | Dialog control, synchronisation | Data | Session checkpoints |
| 4 Transport | End-to-end delivery, ports, flow control | Segment | TCP, UDP |
| 3 Network | Logical addressing, routing | Packet | IP, ICMP; routers |
| 2 Data link | Framing, MAC addressing, error detection | Frame | Ethernet, PPP; switches, bridges |
| 1 Physical | Bits on the medium | Bit | Cables, hubs, repeaters |

- Mnemonic from layer 1 up: "Please Do Not Throw Sausage Pizza Away".
- The **TCP/IP model** has four layers: network access (link), internet, transport and application.

### TCP and UDP

| Feature | TCP | UDP |
|---|---|---|
| Connection | Connection-oriented (three-way handshake: SYN, SYN-ACK, ACK) | Connectionless |
| Reliability | Acknowledgements, retransmission, ordering | No guarantee |
| Control | Flow control (sliding window) and congestion control | None |
| Header | 20 bytes minimum | 8 bytes |
| Uses | Web, email, file transfer | DNS queries, DHCP, streaming, VoIP, online games |

### Well-known ports

| Service | Port |
|---|---|
| FTP | 20 (data), 21 (control) |
| SSH | 22 |
| Telnet | 23 |
| SMTP | 25 |
| DNS | 53 |
| DHCP | 67, 68 |
| HTTP | 80 |
| POP3 | 110 |
| IMAP | 143 |
| HTTPS | 443 |

- Well-known ports are 0 to 1023.

### IPv4 addressing

| Class | First octet | Default mask | Leading bits |
|---|---|---|---|
| A | 1 to 126 | 255.0.0.0 (/8) | 0 |
| B | 128 to 191 | 255.255.0.0 (/16) | 10 |
| C | 192 to 223 | 255.255.255.0 (/24) | 110 |
| D | 224 to 239 | Multicast | 1110 |
| E | 240 to 255 | Reserved | 1111 |

- 127.x.x.x is the **loopback** range (127.0.0.1 is localhost).
- **Private ranges**: 10.0.0.0/8, 172.16.0.0/12 and 192.168.0.0/16. 169.254.x.x is used for automatic link-local addresses.
- **Network address** = IP AND mask. Usable hosts per subnet = 2^(32 − n) − 2 for a /n prefix; the all-zeros host part is the network address and the all-ones part is the broadcast address.

Worked example: 192.168.10.75/26. Mask 255.255.255.192; block size 64, so subnets start at .0, .64, .128 and .192. The host lies in 192.168.10.64, with broadcast 192.168.10.127 and usable hosts .65 to .126 (62 hosts). A /27 gives 30 hosts and a /30 gives 2.

### IPv6 and supporting protocols

- **IPv6**: 128-bit addresses written as eight groups of four hex digits separated by colons; one run of zero groups may be shortened to a double colon. No broadcast; uses multicast and anycast.
- **ARP** finds the MAC address for an IP address. **ICMP** carries error and diagnostic messages (ping, traceroute). **DHCP** assigns IP addresses automatically. **DNS** translates names into IP addresses. **NAT** maps private addresses to a public one.
- **Routing**: distance vector (**RIP**, hop count limit 15), link state (**OSPF**, uses Dijkstra), path vector (**BGP**, between autonomous systems).

### Data link layer and devices

- **MAC address**: 48 bits (6 bytes), written in hex, burned into the network card.
- Ethernet uses **CSMA/CD**; Wi-Fi uses **CSMA/CA**.
- Flow control: stop-and-wait, Go-Back-N and selective repeat. Error detection: parity, checksum, **CRC**.
- Devices: **hub** and repeater (physical layer; a hub sends to all ports), **switch** and bridge (data link; forward by MAC address), **router** (network layer; forwards by IP address), **gateway** (joins different protocols).
- Wireless standards: Wi-Fi IEEE 802.11, Bluetooth IEEE 802.15.1, WiMAX IEEE 802.16. Ethernet is IEEE 802.3.

Worked example: a 1000-byte packet at 1 Mbit/s takes 8000/10⁶ = 8 ms to transmit. Over 2000 km at 2 × 10⁸ m/s the propagation delay is 10 ms.

### Common traps

- A switch works at layer 2, a router at layer 3, a hub at layer 1.
- DNS mainly uses UDP port 53; HTTP uses TCP port 80.
- 127.0.0.1 is loopback, not a private LAN address.
- Usable hosts subtract 2 from the address count.

## RRB JE Computer Science: Internet and Web Technologies

### Internet basics

- The internet grew from **ARPANET** (1969). The **World Wide Web** was invented by Tim Berners-Lee at CERN in 1989; it is a service that runs on the internet.
- A **URL** has a scheme (https), a domain name, a path and optional query parameters.
- **DNS** hierarchy: root, top-level domains (.com, .org, .in), second-level domains. A **browser** is a client; a **web server** (Apache, Nginx, IIS) serves pages.
- **Email**: SMTP sends mail; POP3 downloads it; IMAP keeps it synchronised on the server. BCC recipients are hidden from others.

### HTTP

- HTTP is a **stateless** request-response protocol; **cookies** and **sessions** maintain state.
- Methods: **GET** (retrieve; parameters in the URL), **POST** (send data in the body), PUT, DELETE, HEAD, PATCH, OPTIONS.
- **HTTPS** is HTTP over TLS, on port 443.

| Status class | Meaning | Common codes |
|---|---|---|
| 1xx | Informational | 100 Continue |
| 2xx | Success | 200 OK, 201 Created |
| 3xx | Redirection | 301 Moved Permanently, 302 Found, 304 Not Modified |
| 4xx | Client error | 400 Bad Request, 401 Unauthorised, 403 Forbidden, 404 Not Found |
| 5xx | Server error | 500 Internal Server Error, 503 Service Unavailable |

### HTML

- **HTML** (HyperText Markup Language) describes page structure with **tags** written inside angle brackets; most tags come in opening and closing pairs, and **attributes** give extra information.
- A page has the html root element containing head (with title and meta information) and body (visible content). HTML5 pages start with a doctype declaration.
- Common tags: h1 to h6 (headings, h1 largest), p (paragraph), br (line break, empty tag), a (hyperlink, href attribute), img (image, src and alt attributes, empty tag), ul and ol (lists) with li items, table with tr (row), th and td (cells), form and input, div (block) and span (inline).
- HTML5 added semantic tags (header, nav, section, article, footer) and media tags (audio, video, canvas). HTML is a markup language, not a programming language.

### CSS, JavaScript and other technologies

- **CSS** styles pages. It can be inline (style attribute), internal (style element in the head) or external (separate .css file, best for whole sites). Selectors pick elements by tag, class (a dot before the name) or id (a hash before the name). When rules conflict, inline styles win over internal and external ones.
- The **box model**: content, padding, border and margin, from inside out.
- **JavaScript** runs in the browser (client side) and changes the page through the **DOM** (Document Object Model). It is different from Java.
- **XML** stores and carries data with user-defined tags and is strict about well-formedness. **JSON** is a lighter text format for data exchange.
- Server-side technologies: PHP, ASP.NET, JSP, Node.js. **Static** pages are the same for everyone; **dynamic** pages are built per request.
- **Cloud computing** service models: **IaaS** (infrastructure), **PaaS** (platform) and **SaaS** (software such as web mail).

### Common traps

- The internet is the network; the web is one service on it.
- GET shows parameters in the URL, so it should not carry passwords.
- 401 means not authenticated; 403 means authenticated but not allowed.
- SMTP sends mail; POP3 and IMAP retrieve it.

## RRB JE Computer Science: Software Engineering

### SDLC and process models

- Phases: requirement analysis (producing the **SRS**), design (high-level and low-level), coding, testing, deployment and maintenance.

| Model | Key idea | Best for |
|---|---|---|
| Waterfall | Strictly sequential phases | Small projects with fixed, clear requirements |
| V-model | A test phase for each development phase | Projects needing strong verification |
| Prototype | Build a working model first | Unclear user requirements |
| Incremental | Deliver in parts | Early partial delivery |
| Spiral (Boehm) | Iterations driven by risk analysis | Large, high-risk projects |
| RAD | Rapid development with reusable components | Short deadlines |
| Agile (Scrum, XP) | Short iterations (sprints), customer collaboration | Changing requirements |

- A good SRS is correct, unambiguous, complete, consistent and verifiable. **Functional requirements** state what the system does; **non-functional** ones state qualities such as performance and security.

### Design

- Aim for **high cohesion** (within a module) and **low coupling** (between modules).
- Cohesion from best to worst: functional, sequential, communicational, procedural, temporal, logical, coincidental.
- Coupling from best to worst: data, stamp, control, external, common, content.
- Tools: **DFD** (data flow diagram; the context diagram is level 0), ER diagram, data dictionary, flowchart, decision table, structure chart.
- **UML** diagrams include use case, class, sequence, activity, state chart and deployment diagrams.

### Estimation and metrics

- Size measures: lines of code (KLOC) and **function points**.
- **Basic COCOMO** (Boehm): effort E = a(KLOC)^b person-months; time D = 2.5 E^d months.

| Project type | a | b | d |
|---|---|---|---|
| Organic | 2.4 | 1.05 | 0.38 |
| Semi-detached | 3.0 | 1.12 | 0.35 |
| Embedded | 3.6 | 1.20 | 0.32 |

- **Cyclomatic complexity** V(G) = E − N + 2 (for one connected graph) = number of decision points + 1 = number of regions. It gives the number of independent paths to test.

Worked examples: an organic project of 32 KLOC needs E = 2.4 × 32^1.05 ≈ 91.3 person-months and D = 2.5 × 91.3^0.38 ≈ 13.9 months. A flow graph with 9 edges and 7 nodes has V(G) = 9 − 7 + 2 = 4.

### Testing

- Levels: **unit**, **integration** (top-down using stubs, bottom-up using drivers, or big bang), **system** and **acceptance** (**alpha** at the developer's site, **beta** at the user's site).
- **Black-box** testing checks behaviour without seeing code: equivalence partitioning, boundary value analysis, cause-effect graphing. **White-box** testing uses the code: statement, branch and path coverage.
- **Regression testing** re-runs tests after changes; stress and load testing check heavy use.
- **Verification**: "are we building the product right?" (reviews, inspections). **Validation**: "are we building the right product?" (testing against user needs).
- A human **error** introduces a **fault** (defect or bug) that may cause a **failure** when run.

Worked example: for an input valid from 1 to 100, boundary value analysis tests 0, 1, 2, 99, 100 and 101.

### Maintenance and quality

- Maintenance types: **corrective** (fix bugs), **adaptive** (suit a new environment), **perfective** (add or improve features; usually the largest share) and **preventive** (improve future maintainability).
- **CMMI** levels: initial, managed, defined, quantitatively managed, optimising.
- Reliability: MTBF = MTTF + MTTR; availability = MTTF/(MTTF + MTTR).

Worked example: MTTF = 950 hours and MTTR = 50 hours give MTBF = 1000 hours and availability = 95%.

### Common traps

- High cohesion and low coupling are desirable, not the reverse.
- Stubs are used in top-down integration; drivers in bottom-up.
- The spiral model is risk-driven; waterfall does not allow going back easily.

## RRB JE Computer Science: Information Security Basics

### Goals and terms

- **CIA triad**: **confidentiality** (only authorised people can read), **integrity** (data is not altered improperly) and **availability** (systems are usable when needed).
- Further goals: **authentication** (who you are), **authorisation** (what you may do), **accounting or auditing**, and **non-repudiation** (a sender cannot deny sending).

### Malware

| Type | Behaviour |
|---|---|
| Virus | Attaches to a host file and spreads when it is run |
| Worm | Self-replicates across networks without a host file |
| Trojan horse | Looks useful but carries a hidden harmful function |
| Ransomware | Encrypts data and demands payment |
| Spyware, keylogger | Secretly records activity or keystrokes |
| Adware | Shows unwanted advertisements |
| Rootkit | Hides deep in the system to keep privileged access |
| Logic bomb | Triggers on a date or condition |
| Botnet | Network of infected "zombie" machines, often used for DDoS |

### Attacks

- **Phishing** (fake emails or sites), **vishing** (voice calls), **smishing** (SMS), **pharming** (redirecting traffic, for example by DNS poisoning).
- **DoS** and **DDoS** flood a service. **Man-in-the-middle** intercepts communication. **Spoofing** fakes an identity. **Sniffing** captures traffic.
- **SQL injection** inserts SQL through input fields; it is prevented by parameterised queries and input validation. **Cross-site scripting (XSS)** injects scripts into web pages.
- **Brute force** tries every password; a **dictionary attack** tries common words. **Social engineering** manipulates people. A **zero-day** exploit uses a flaw before a fix exists.

### Cryptography

- **Symmetric** encryption uses one shared key: **DES** (56-bit key, 64-bit block, now insecure), 3DES, **AES** (128-bit block; 128, 192 or 256-bit keys).
- **Asymmetric** encryption uses a public and private key pair: **RSA** (security rests on factoring large numbers), **Diffie-Hellman** (key exchange), **ECC**.
- Encrypting with the receiver's public key gives confidentiality. A **digital signature** is a hash signed with the sender's private key and checked with the sender's public key; it gives authenticity, integrity and non-repudiation.
- **Hash functions** give a fixed-size digest: MD5 (128-bit, broken), SHA-1 (160-bit, deprecated), SHA-256 (256-bit).
- A **digital certificate** (X.509), issued by a **Certificate Authority**, binds a public key to an identity; together these form a **PKI**.
- With symmetric keys, n users need n(n − 1)/2 keys; with public keys, 2n keys.

Worked examples: a Caesar cipher with shift 3 turns HELLO into KHOOR. Ten users need 45 symmetric keys but only 20 public-private keys. Toy RSA: p = 3, q = 11, n = 33, φ = 20, e = 3, d = 7 (since 3 × 7 = 21 leaves remainder 1 when divided by 20). Message 4 encrypts to 4³ mod 33 = 64 mod 33 = 31, and 31⁷ mod 33 = 4 recovers it.

### Defences

- **Firewall**: packet filtering, stateful inspection or application-level (proxy) filtering between networks. A **DMZ** holds public-facing servers.
- **IDS** detects and alerts; **IPS** detects and blocks.
- **VPN**: an encrypted tunnel over a public network (IPsec or SSL/TLS).
- **Authentication factors**: something you know (password, PIN), something you have (OTP token, smart card) and something you are (fingerprint, iris). Using two different factors is two-factor authentication.
- Access control: DAC (owner decides), MAC (system labels), RBAC (roles); the **principle of least privilege** gives each user only what is needed.
- **Backups**: full, incremental (changes since the last backup of any kind) and differential (changes since the last full backup).
- In India, the **Information Technology Act, 2000** (amended in 2008) governs cyber offences and electronic records.

### Common traps

- A worm needs no host file; a virus does.
- A digital signature uses the sender's private key; encryption for secrecy uses the receiver's public key.
- Hashing is one-way and is not encryption.
- Restoring from incremental backups needs the last full backup plus every incremental since.
