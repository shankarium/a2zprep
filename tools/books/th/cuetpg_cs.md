# CUET PG Computer Science (SCQP09): Complete Notes

CUET PG paper SCQP09 (Computer Science / Information Technology) is the entrance test used by many central and state universities for MCA and M.Sc Computer Science admissions. The paper has 75 multiple-choice questions with four options each, to be answered in 90 minutes; a correct answer earns +4 and a wrong one costs −1, so a blind guess has an expected value of zero and an educated guess that removes even one option pays off. NTA's syllabus has six areas: Thinking and Decision Making, Mathematics, Operating Systems, Computer Networks, Database Management Systems and Data Structures. These notes take each area in turn: the core ideas, the formulas and rules worth memorising, a worked example and the traps that cost marks. With 72 seconds a question, speed on routine items (series, sets, SQL output, traversals) buys time for the longer ones (scheduling, banker's algorithm, normal forms).

## CUET PG CS: Thinking and Decision Making

This area tests general reasoning rather than computing. Expect number and letter series, odd one out, analogies, syllogisms, coding-decoding, direction and arrangement puzzles.

### Series and patterns
Check, in this order: the differences (first, then second), ratios, squares and cubes nearby (n² ± 1, n³ − n), alternating series (two series interleaved), and operations like ×2 + 1. For letter series convert to positions (A = 1 … Z = 26) and look for gaps that grow or alternate.

Worked example: 3, 8, 15, 24, 35, ? The differences are 5, 7, 9, 11, so the next difference is 13 and the answer is 48. Equivalently the terms are n² − 1 for n = 2 to 7.

### Odd one out and analogies
Find the property shared by three items: all primes, all perfect squares, all input devices, all protocols at one layer. In analogies the relation (tool : user, part : whole, cause : effect) must be the same on both sides, not just the topic.

### Syllogisms
Draw the smallest Venn picture that makes every statement true, then test each conclusion: a conclusion follows only if it holds in every possible picture. "All A are B" plus "Some B are C" does not give "Some A are C". "Some A are B" converts to "Some B are A"; "All A are B" converts only to "Some B are A". With "No A is B" both directions hold.

### Coding, directions and arrangements
In letter-shift codes compare the first letter of the word with its code to find the shift, then confirm on a second letter. In direction problems keep a running (x, y) position; the shortest distance is √(x² + y²). For linear or circular seating fix the most definite clue first (an end seat, "immediately right of") and place the rest around it; in a circle with everyone facing the centre, a person's right is the anticlockwise neighbour.

Traps: answering from general knowledge instead of the given statements in syllogisms; forgetting that "between" may be exclusive; assuming one series rule after checking just two terms.

## CUET PG CS: Mathematics

Mathematics carries a large share of the paper. The syllabus covers sets and counting, probability and statistics, algebra (including matrices and determinants), coordinate geometry and calculus.

### Sets, permutations and combinations
- n(A ∪ B) = n(A) + n(B) − n(A ∩ B); for three sets add back n(A ∩ B ∩ C) after subtracting the pairwise intersections.
- A set with n elements has 2ⁿ subsets and 2ⁿ − 1 proper subsets; the number of relations from A (m elements) to B (n elements) is 2^(mn).
- Arrangements of n distinct objects: n!. With repeats: n!/(p! q! …). ⁿPᵣ = n!/(n − r)!, ⁿCᵣ = n!/(r!(n − r)!). Circular arrangements: (n − 1)!.

### Probability and statistics
- P(A ∪ B) = P(A) + P(B) − P(A ∩ B); independent events: P(A ∩ B) = P(A)P(B); conditional: P(A | B) = P(A ∩ B)/P(B).
- Mean = Σx/n; median is the middle value of sorted data; mode is the most frequent value. Empirical relation: Mode ≈ 3 Median − 2 Mean.
- Variance σ² = Σx²/n − (mean)²; standard deviation is its square root. Adding a constant to every value leaves σ unchanged; multiplying every value by k multiplies σ by |k|.

### Algebra, matrices and determinants
- Logarithms: log(ab) = log a + log b, log aⁿ = n log a, change of base logₐb = log b / log a.
- AP: nth term a + (n − 1)d, sum n/2 × (2a + (n − 1)d). GP: nth term arⁿ⁻¹, sum a(rⁿ − 1)/(r − 1); infinite sum a/(1 − r) for |r| < 1.
- For a 2 × 2 matrix [[a, b], [c, d]] the determinant is ad − bc and the inverse is (1/det) [[d, −b], [−c, a]]. det(AB) = det A × det B; det(kA) = kⁿ det A for an n × n matrix; det(Aᵀ) = det A. A matrix is invertible only when its determinant is non-zero.
- Simultaneous linear equations have a unique solution when the coefficient determinant is non-zero.

### Coordinate geometry
- Distance √((x₂ − x₁)² + (y₂ − y₁)²); internal section point ((mx₂ + nx₁)/(m + n), (my₂ + ny₁)/(m + n)).
- Line through two points has slope (y₂ − y₁)/(x₂ − x₁); parallel lines have equal slopes; perpendicular lines have slopes multiplying to −1. Distance of (x₁, y₁) from ax + by + c = 0 is |ax₁ + by₁ + c|/√(a² + b²).
- Circle x² + y² + 2gx + 2fy + c = 0 has centre (−g, −f) and radius √(g² + f² − c).
- Parabola y² = 4ax: focus (a, 0), latus rectum 4a. Ellipse x²/a² + y²/b² = 1 (a > b): e = √(1 − b²/a²). Hyperbola x²/a² − y²/b² = 1: e = √(1 + b²/a²).

### Calculus
- Standard limits: (sin x)/x → 1 and (eˣ − 1)/x → 1 as x → 0; (1 + 1/n)ⁿ → e.
- A function is continuous at a when the left limit, the right limit and f(a) are all equal.
- Derivatives: d(xⁿ) = nxⁿ⁻¹, d(sin x) = cos x, d(eˣ) = eˣ, d(ln x) = 1/x; product rule (uv)′ = u′v + uv′; chain rule.
- Tangent slope at a point is f′(x) there. Maxima/minima: f′(x) = 0 with f″ < 0 for a maximum and f″ > 0 for a minimum.
- Integration by parts: ∫u dv = uv − ∫v du. Area between a curve and the x-axis from a to b is ∫ₐᵇ |f(x)| dx.

Worked example: the area enclosed by y = x² and y = 2x. They meet at x = 0 and x = 2, so area = ∫₀² (2x − x²) dx = 4 − 8/3 = 4/3.

Traps: using ⁿPᵣ when order does not matter; treating events as independent without being told; forgetting the absolute value when an area dips below the axis.

## CUET PG CS: Operating Systems

### Processes and threads
A process is a program in execution with its own address space; its states are new, ready, running, waiting (blocked) and terminated, and the kernel keeps its details in a process control block (PCB). A context switch saves one PCB and loads another. Threads of one process share code, data and open files but each has its own stack, registers and program counter, so creating and switching threads is cheaper. fork() in UNIX creates a child that is a copy of the parent; it returns 0 in the child and the child's PID in the parent, so n successive fork() calls with no conditions produce 2ⁿ processes in all.

### CPU scheduling
Turnaround time = completion − arrival; waiting time = turnaround − burst; response time = first run − arrival.

| Algorithm | Pre-emptive? | Note |
|---|---|---|
| FCFS | No | Convoy effect behind a long job |
| SJF | No | Minimum average waiting time among non-pre-emptive policies |
| SRTF | Yes | Pre-emptive SJF; long jobs may starve |
| Priority | Either | Starvation, cured by ageing |
| Round Robin | Yes | Time quantum; very large quantum behaves like FCFS |

Worked example: jobs P1 (burst 5), P2 (burst 2), P3 (burst 1) all arrive at time 0. Under SJF they run P3, P2, P1 with waiting times 0, 1 and 3, average 4/3. Under FCFS in the order P1, P2, P3 the waiting times are 0, 5 and 7, average 4.

### Synchronisation
A critical-section solution needs mutual exclusion, progress and bounded waiting. A semaphore is an integer accessed by wait (P, decrement, block if negative) and signal (V, increment, wake a waiter). With a counting semaphore initialised to k, k processes can be inside at once; after a sequence of operations the value is the initial value minus the number of waits plus the number of signals. Classic problems: producer-consumer (bounded buffer), readers-writers, dining philosophers.

### Deadlock
The four Coffman conditions must all hold: mutual exclusion, hold and wait, no pre-emption and circular wait. Strategies are prevention (break one condition), avoidance (banker's algorithm), detection with recovery, and ignoring it (the ostrich approach). In the banker's algorithm Need = Max − Allocation; a state is safe if some order lets every process obtain its Need from the Available pool and then release everything it holds. If n processes each need at most m units of one resource type, deadlock is impossible when the total is at least n(m − 1) + 1.

### Memory management and virtual memory
Paging splits logical memory into pages and physical memory into equal-size frames, removing external fragmentation but leaving internal fragmentation in the last page. Logical address bits = page-number bits + offset bits, with offset bits = log₂(page size). Segmentation uses variable-size logical units and suffers external fragmentation. A TLB caches page-table entries; effective access time = h × (TLB + memory) + (1 − h) × (TLB + 2 × memory) for a single-level table.

Page replacement: FIFO (can show Belady's anomaly, more frames giving more faults), Optimal (replace the page used farthest in future; lowest possible faults, used as a benchmark) and LRU (replace the least recently used; no Belady's anomaly). Thrashing is when the system spends more time paging than executing because processes lack enough frames.

### File systems, disks and the three operating systems
Allocation methods: contiguous (fast, external fragmentation), linked (no random access), indexed (an index block per file, as in UNIX inodes). Disk scheduling: FCFS, SSTF, SCAN (elevator), C-SCAN and LOOK; total head movement is the sum of the distances travelled. DOS is a single-user, single-tasking system whose command interpreter is COMMAND.COM; UNIX is multi-user and multitasking with a hierarchical file system and commands such as ls, chmod, ps and grep; Windows is a GUI-based multitasking system using NTFS. In UNIX permissions rwx = 4 + 2 + 1, so chmod 754 gives owner rwx, group r-x, others r--.

Traps: computing waiting time from time 0 when jobs arrive later; forgetting that LRU and Optimal never show Belady's anomaly; mixing up the number of child processes (2ⁿ − 1) with total processes (2ⁿ).

## CUET PG CS: Computer Networks

### Layered models
| OSI layer | Data unit | Examples |
|---|---|---|
| 7 Application | Data | HTTP, FTP, SMTP, DNS |
| 6 Presentation | Data | Encryption, compression, encoding |
| 5 Session | Data | Dialogue control, checkpoints |
| 4 Transport | Segment | TCP, UDP |
| 3 Network | Packet | IP, ICMP, routing |
| 2 Data link | Frame | Ethernet, MAC addressing, error detection |
| 1 Physical | Bits | Cables, signals, hubs |

TCP/IP merges the top three OSI layers into one application layer and has transport, internet and link layers beneath it. Devices: a hub works at layer 1, a switch and a bridge at layer 2, a router at layer 3, a gateway can work up to layer 7.

### LANs and media
Ethernet uses CSMA/CD; its minimum frame size ensures a sender is still transmitting when a collision returns (frame transmission time ≥ 2 × propagation delay). Token ring passes a token around a ring, so there are no collisions. Media: twisted pair, coaxial cable and optical fibre (highest bandwidth, immune to electromagnetic interference), plus wireless.

### Flow and error control
Stop-and-wait efficiency = 1/(1 + 2a) where a = propagation delay / transmission time. In a sliding window with window size W, efficiency = W/(1 + 2a), capped at 1. With k-bit sequence numbers Go-Back-N allows a sender window of 2ᵏ − 1 and Selective Repeat allows 2ᵏ⁻¹. Error detection: parity detects any odd number of bit errors, CRC uses polynomial division, and Hamming codes can correct single-bit errors; Hamming distance d detects d − 1 errors and corrects ⌊(d − 1)/2⌋.

### IPv4, routing and congestion
An IPv4 address has 32 bits. Classful ranges by first octet: A 1–126, B 128–191, C 192–223, D 224–239 (multicast), E 240–255. In CIDR notation /n leaves 32 − n host bits, giving 2^(32 − n) addresses and 2^(32 − n) − 2 usable hosts. The network address is the IP ANDed with the mask; the broadcast address has all host bits 1. Private ranges: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.

Worked example: host 172.20.45.200/20. The third octet 45 lies in the block 32–47 (blocks of 16), so the network is 172.20.32.0 and the broadcast is 172.20.47.255.

Routing: distance vector (RIP, Bellman-Ford, count-to-infinity problem) and link state (OSPF, Dijkstra). Congestion control in TCP: slow start doubles the congestion window every round trip until the threshold, then congestion avoidance adds one segment per round trip; on timeout the threshold becomes half the current window and the window restarts at 1. Leaky bucket gives a constant output rate; token bucket allows bursts.

### Application layer and security
Well-known ports: FTP 20/21, SSH 22, Telnet 23, SMTP 25, DNS 53, HTTP 80, POP3 110, IMAP 143, HTTPS 443. DNS maps names to IP addresses and mainly uses UDP; SMTP pushes mail between servers while POP3 and IMAP let a client fetch it; ICMP carries error and diagnostic messages (ping uses echo request/reply). A firewall filters traffic by rules (packet filter, stateful inspection or application proxy). In symmetric cryptography (DES, AES) both sides share one key; in public-key cryptography (RSA) a message encrypted with the receiver's public key is decrypted with the receiver's private key, while a digital signature is made with the sender's private key and checked with the sender's public key. For n users, symmetric schemes need n(n − 1)/2 keys while public-key schemes need 2n.

Traps: counting network and broadcast addresses as usable hosts; using 2ᵏ instead of 2ᵏ − 1 for the Go-Back-N window; thinking a switch routes between networks.

## CUET PG CS: Database Management Systems

### Architecture and models
The three-schema (ANSI/SPARC) architecture has an external level (user views), a conceptual level (the logical structure of the whole database) and an internal level (storage). Logical data independence lets the conceptual schema change without changing external views; physical data independence lets storage change without changing the conceptual schema, and is easier to achieve. Languages: DDL (CREATE, ALTER, DROP), DML (SELECT, INSERT, UPDATE, DELETE), DCL (GRANT, REVOKE) and TCL (COMMIT, ROLLBACK). Client/server systems may be two-tier or three-tier (with an application server in the middle).

### ER model and relational model
Entities become tables, attributes become columns. A weak entity has no key of its own and depends on an identifying owner. Multivalued attributes go into a separate table. In mapping a binary 1:N relationship, the key of the "1" side goes into the "N" side table; an M:N relationship needs its own table. Keys: a super key identifies tuples uniquely; a candidate key is a minimal super key; one candidate key is chosen as the primary key; a foreign key refers to a key in another table. Codd gave 12 rules (numbered 0 to 12, thirteen in all), for example the information rule (all data stored as values in tables) and guaranteed access by table name, primary key and column name.

### Relational algebra and calculus
Selection σ picks rows, projection π picks columns and removes duplicates, ∪, − and ∩ need union-compatible relations, × gives every pair of rows (m × n rows for tables of m and n rows), ⋈ joins on matching attributes, and ÷ (division) answers "for all" queries. Tuple relational calculus writes queries as {t | P(t)}; safe calculus expressions have the same power as relational algebra.

### Functional dependencies and normalisation
X → Y means equal X values force equal Y values. The closure X⁺ is everything X determines using Armstrong's axioms (reflexivity, augmentation, transitivity). X is a candidate key when X⁺ contains every attribute and no proper subset of X does.

| Normal form | Condition |
|---|---|
| 1NF | Atomic values only |
| 2NF | 1NF and no partial dependency of a non-prime attribute on part of a candidate key |
| 3NF | For every X → A, X is a super key or A is prime |
| BCNF | For every non-trivial X → A, X is a super key |

Worked example: R(P, Q, R, S) with P → Q, Q → R, R → S. P⁺ = {P, Q, R, S}, so P is the only candidate key. Q → R has a non-key determinant and non-prime right side, so R is in 2NF but not 3NF. A decomposition into 3NF can always be lossless and dependency preserving; BCNF is always lossless but may lose dependencies.

### SQL, query processing and optimisation
Logical order of a query: FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY. WHERE filters rows before grouping; HAVING filters groups. COUNT(*) counts rows, COUNT(column) skips NULLs, and aggregates other than COUNT(*) ignore NULLs. Any comparison with NULL is unknown, so use IS NULL. The optimiser rewrites the query tree: push selections and projections down, and join small results first.

### Transactions, concurrency and recovery
ACID: atomicity, consistency, isolation, durability. A schedule is conflict serialisable if its precedence graph (an edge Ti → Tj when an operation of Ti conflicts with a later operation of Tj on the same item, at least one being a write) has no cycle. Two-phase locking (a growing phase then a shrinking phase) guarantees conflict serialisability but not freedom from deadlock; strict 2PL holds exclusive locks until commit, avoiding cascading rollbacks. Timestamp ordering uses transaction ages instead of locks. Recovery uses a log: with immediate update, on restart committed transactions are redone and uncommitted ones undone; checkpoints limit how far back the log must be read.

### Object-relational databases and security
Object databases store objects with identity, inheritance and methods; object-relational systems add user-defined types, nested tables and methods to SQL tables. Security covers authentication, authorisation with GRANT and REVOKE (WITH GRANT OPTION lets a user pass a privilege on), views to hide columns, and protection against SQL injection.

Traps: calling a key "candidate" without checking minimality; using WHERE with an aggregate; assuming 2PL prevents deadlock.

## CUET PG CS: Data Structures

### Arrays and sparse matrices
Row-major address of A[i][j] in an array with base address B, n columns, element size w and lower bounds 0: B + (i × n + j) × w. Column-major with m rows: B + (j × m + i) × w. A sparse matrix with mostly zeros is stored as (row, column, value) triples. A lower-triangular n × n matrix has n(n + 1)/2 non-zero positions.

### Stacks, queues and linked lists
A stack is LIFO (push, pop at the top) and is used for function calls, recursion, undo and expression evaluation. To evaluate a postfix expression scan left to right, push operands and on an operator pop two (the second popped is the left operand). A queue is FIFO; a circular queue of size n is full when (rear + 1) mod n = front in the version that keeps one slot empty. A deque allows both ends; a priority queue removes the highest-priority item and is usually built on a heap. Linked lists give O(1) insertion at a known node but O(n) search; a doubly linked list allows deletion of a given node in O(1).

### Trees
A binary tree of height h (root at height 0) has at most 2^(h + 1) − 1 nodes; a tree with n nodes has n − 1 edges; in any binary tree the number of leaves is one more than the number of nodes with two children. Traversals: preorder (root, left, right), inorder (left, root, right) and postorder (left, right, root). Inorder of a binary search tree is sorted. Preorder plus inorder (or postorder plus inorder) fixes a binary tree uniquely. Threaded binary trees reuse null pointers to point to inorder predecessor or successor.

An AVL tree keeps the heights of every node's subtrees within 1 of each other, using LL, RR, LR and RL rotations, so search is O(log n). A B-tree of order m keeps every node except the root between ⌈m/2⌉ and m children and stores keys in all nodes; a B+ tree keeps all keys in linked leaves, making range queries fast, which is why databases index with it; a B* tree keeps nodes at least two-thirds full.

A binary heap is a complete binary tree stored in an array: for index i (from 0) the children are 2i + 1 and 2i + 2. Building a heap takes O(n); each insert or delete-root takes O(log n).

Worked example: inserting 40, 20, 60, 10, 30, 50 into an empty BST gives root 40 with 20 (children 10, 30) on the left and 60 (left child 50) on the right; the postorder is 10, 30, 20, 50, 60, 40.

### Graphs and sets
Graphs are stored as an adjacency matrix (O(V²) space, O(1) edge test) or adjacency lists (O(V + E) space). BFS uses a queue and finds shortest paths by edge count; DFS uses a stack or recursion and finds cycles and topological orders. A simple undirected graph on n vertices has at most n(n − 1)/2 edges; the sum of the degrees is twice the number of edges. Disjoint sets are kept with union-find, where union by rank and path compression make operations nearly constant time.

### Sorting, searching and hashing
| Algorithm | Best | Average | Worst | Stable? |
|---|---|---|---|---|
| Bubble (with early exit) | n | n² | n² | Yes |
| Insertion | n | n² | n² | Yes |
| Selection | n² | n² | n² | No |
| Merge | n log n | n log n | n log n | Yes |
| Quick | n log n | n log n | n² | No |
| Heap | n log n | n log n | n log n | No |

Binary search needs a sorted array and makes at most ⌊log₂ n⌋ + 1 comparisons. Hashing maps a key to h(k); collisions are handled by chaining or open addressing (linear probing h(k) + i, quadratic probing h(k) + i², double hashing). The load factor is α = n/m; with chaining the expected length of a chain is α.

### Functions, recursion and parameter passing
Every recursive function needs a base case; each call takes a new stack frame. Call by value passes a copy (changes do not reach the caller), call by reference passes the address (changes do reach the caller), call by value-result copies in and copies back at the end, and call by name substitutes the argument expression textually. Recurrences: T(n) = 2T(n/2) + n gives O(n log n); T(n) = T(n − 1) + 1 gives O(n); T(n) = 2T(n − 1) + 1 with T(0) = 0 gives 2ⁿ − 1, the Tower of Hanoi move count.

Traps: forgetting that quicksort's worst case is O(n²) on already sorted input with a first-element pivot; mixing up heap index formulas for 0-based and 1-based arrays; popping postfix operands in the wrong order.
