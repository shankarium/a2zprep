# GATE CS: Computer Science and IT Revision Notes

These notes cover the subject part of the GATE Computer Science and Information Technology (CS) paper, one section per area of the official syllabus. The subject part carries 85 marks over 55 questions, and roughly 13 of those marks come from Engineering and Discrete Mathematics. Multiple-choice questions lose one third of their marks for a wrong answer (−1/3 for a 1-mark question, −2/3 for a 2-mark question); numerical-answer (NAT) questions have no negative marking, so always attempt them. Each section gives the key results, the formulas worth memorising, a short worked example and the usual traps.

## GATE CS: Engineering and Discrete Mathematics

### Propositional and first-order logic
- p → q is equivalent to ¬p ∨ q and to its contrapositive ¬q → ¬p. The converse q → p and the inverse ¬p → ¬q are not equivalent to it.
- A tautology is true in every row of the truth table; a contradiction is false in every row; a formula that is true in at least one row is satisfiable.
- Quantifiers: ¬∀x P(x) ≡ ∃x ¬P(x). ∃y ∀x P(x,y) implies ∀x ∃y P(x,y), but not the other way round. ∀ distributes over ∧, and ∃ distributes over ∨.

### Sets, relations, functions, groups
- On a set of n elements: number of relations 2^(n²); reflexive relations 2^(n²−n); symmetric relations 2^(n(n+1)/2); reflexive and symmetric 2^(n(n−1)/2); antisymmetric 2^n · 3^(n(n−1)/2).
- An equivalence relation is reflexive, symmetric and transitive; equivalence relations on n elements correspond to partitions (Bell numbers 1, 2, 5, 15, 52 for n = 1 to 5).
- A partial order is reflexive, antisymmetric and transitive. A lattice is a poset in which every pair has a least upper bound and a greatest lower bound.
- Functions from an m-set to an n-set: n^m in all; one-to-one ones n!/(n−m)! when m ≤ n.
- A cyclic group of order n has φ(n) generators. By Lagrange's theorem the order of a subgroup divides the order of the group.

### Combinatorics and graph theory
- Non-negative integer solutions of x₁ + … + x_k = n: C(n + k − 1, k − 1). Handle a lower bound by substitution and an upper bound by subtracting the cases that break it.
- Handshake lemma: sum of degrees = 2|E|, so the number of odd-degree vertices is even.
- A tree on n vertices has n − 1 edges. K_n has n^(n−2) labelled spanning trees (Cayley).
- Connected planar graph: V − E + F = 2; for a simple planar graph with V ≥ 3, E ≤ 3V − 6.
- Chromatic number: bipartite graphs (no odd cycle) need 2 colours; an odd cycle needs 3; a vertex joined to every vertex of a graph G raises χ by one.

### Linear algebra, calculus, probability
- det(A) = product of eigenvalues; trace(A) = sum of eigenvalues. If λ is an eigenvalue of A, then p(λ) is an eigenvalue of the polynomial p(A), and 1/λ is an eigenvalue of A⁻¹.
- For Ax = b with n unknowns: rank(A) ≠ rank([A|b]) means no solution; equal ranks = n means a unique solution; equal ranks < n means infinitely many.
- Local extrema occur where f′(x) = 0; on a closed interval always compare the endpoints as well.
- Bayes: P(Aᵢ|B) = P(B|Aᵢ)P(Aᵢ) / Σ P(B|Aⱼ)P(Aⱼ). Independence means P(A∩B) = P(A)P(B). For a binomial distribution the mean is np and the variance np(1 − p); for a Poisson distribution the mean equals the variance.

**Worked example.** A 3 × 3 matrix has eigenvalues 1, 2 and 4. The eigenvalues of A² + A are 2, 6 and 20, so det(A² + A) = 240 and its trace is 28.

**Traps.** "p only if q" means p → q. A relation that is both symmetric and antisymmetric can still be non-empty (it may contain only pairs (a, a)).

## GATE CS: Digital Logic

### Boolean algebra and minimisation
- De Morgan: (A + B)′ = A′B′ and (AB)′ = A′ + B′. Absorption: A + AB = A. Consensus: AB + A′C + BC = AB + A′C.
- In a K-map group 1, 2, 4, 8 adjacent cells (wrapping round the edges). Each group of 2^k cells removes k variables. Don't-care cells may be used to enlarge a group but need not be covered.
- NAND alone and NOR alone are each functionally complete.
- An n-variable function has 2^n rows, so there are 2^(2^n) distinct Boolean functions of n variables.

### Combinational and sequential circuits
- A multiplexer with n select lines (2^n inputs) can realise any function of n + 1 variables. A decoder with n inputs has 2^n outputs, one per minterm.
- A half adder gives S = A ⊕ B and C = AB; a full adder gives S = A ⊕ B ⊕ Cᵢₙ and Cₒᵤₜ = AB + Cᵢₙ(A ⊕ B).
- Flip-flop characteristic equations: D gives Q⁺ = D; T gives Q⁺ = T ⊕ Q; JK gives Q⁺ = JQ′ + K′Q.
- An n-bit ring counter has n states. An n-bit Johnson (twisted-ring) counter feeds the complement of the last bit back to the first and has 2n states. An n-bit ripple or synchronous binary counter has 2^n states.

### Number representation
- n-bit 2's complement range: −2^(n−1) to 2^(n−1) − 1. The pattern for −x is 2^n − x when read as unsigned.
- Overflow in 2's complement addition happens only when both operands have the same sign and the result has the other sign.
- IEEE 754 single precision: 1 sign bit, 8 exponent bits (bias 127), 23 fraction bits; value = (−1)^s × 1.f × 2^(e−127) for a normalised number. Double precision uses 11 exponent bits (bias 1023) and 52 fraction bits.

**Worked example.** 0x40A00000 in single precision: sign 0, exponent 1000 0001 = 129, so the power is 2²; fraction .01 gives 1.25. The value is 1.25 × 4 = 5.0.

**Traps.** A Johnson counter's state sequence is not binary counting. In a K-map the variable order along each side is Gray code (00, 01, 11, 10).

## GATE CS: Computer Organization and Architecture

### Instructions and addressing
- Immediate: the operand is in the instruction. Direct: the instruction holds the address. Indirect: the instruction holds the address of the address. Register indirect: a register holds the address. Indexed or base-displacement: effective address = register + constant (used for arrays and structures). PC-relative: used for branches.
- Instruction encoding: with 2^k opcodes you need k opcode bits; a field that names one of R registers needs ⌈log₂R⌉ bits; whatever remains can hold an immediate. A b-bit 2's complement field ranges from −2^(b−1) to 2^(b−1) − 1.

### Memory hierarchy
- Address split for a cache: offset bits = log₂(block size); index bits = log₂(number of sets); tag = the rest. Number of sets = cache size / (block size × associativity).
- Direct mapped: set = block number mod lines. Fully associative: a single set. With LRU replacement the block evicted is the one unused for longest; FIFO evicts the oldest arrival.
- Average memory access time (AMAT) = hit time + miss rate × miss penalty. For two levels: AMAT = h₁ + m₁(h₂ + m₂ × penalty₂).
- Misses are classified as compulsory (first reference), capacity and conflict.

### I/O
- Programmed I/O: the CPU polls a status flag. Interrupt-driven I/O: the device signals the CPU when it is ready. DMA: a controller moves a whole block between device and memory, interrupting the CPU only at the end. In cycle stealing the DMA controller takes the bus for one word at a time.

### Pipelining
- With k stages, clock = largest stage delay + latch delay. Time for n instructions without stalls = (k + n − 1) × clock.
- Speedup over the non-pipelined machine = (n × total stage time) / ((k + n − 1) × clock), which tends to the ratio of instruction time to clock time for large n.
- Hazards: structural (a resource conflict), data (RAW is true dependence; WAR and WAW arise with out-of-order execution), and control (branches). Operand forwarding removes most RAW stalls; a load followed immediately by a use still costs a one-cycle stall in the classic 5-stage pipeline.

**Worked example.** A 64 KB direct-mapped cache with 16-byte blocks and 32-bit addresses has 4096 lines: offset 4 bits, index 12 bits, tag 16 bits.

**Traps.** In set-associative caches count the sets, not the lines, for the index. Include the latch delay in the pipeline clock.

## GATE CS: Programming and Data Structures

### C programming
- Pre-increment ++x changes x and then gives the new value; post-increment x++ gives the old value and then changes x.
- A static local variable is initialised once and keeps its value between calls; an automatic local is created afresh on every call.
- For an int array a, a + i points to a[i], and *(a + i) is a[i]. Pointer arithmetic moves in units of the element size.
- Arguments are passed by value; a function can change the caller's variable only through a pointer.
- Trace recursion by writing each call with its arguments and returning values bottom-up.

### Stacks, queues, linked lists
- A stack (LIFO) is used for function calls, expression evaluation and conversion, and DFS. A queue (FIFO) is used for BFS and scheduling.
- Postfix evaluation: push operands; on an operator pop b, then a, and push a op b.
- Linked-list insertion and deletion at a known node take O(1); searching takes O(n).

### Trees and heaps
- A binary tree with n₂ nodes of degree two has n₂ + 1 leaves. A binary tree of height h (root at height 0) has at most 2^(h+1) − 1 nodes.
- BST inorder traversal gives the sorted order. Deleting a node with two children replaces its key with its inorder successor (the smallest key in the right subtree) and deletes that successor.
- AVL trees keep balance factors in {−1, 0, 1}. Minimum nodes for height h: N(h) = N(h−1) + N(h−2) + 1 with N(0) = 1 and N(1) = 2, giving 1, 2, 4, 7, 12, 20, …
- Binary heap in an array (1-based): children of i are 2i and 2i + 1, parent ⌊i/2⌋. Insert and delete take O(log n); building a heap from n keys bottom-up takes O(n).

### Graph representation
- An adjacency matrix uses Θ(V²) space; adjacency lists use Θ(V + E).

**Worked example.** Postfix 5 1 2 + 4 * + 3 −: 1 + 2 = 3, 3 × 4 = 12, 5 + 12 = 17, 17 − 3 = 14.

**Traps.** In an expression like y = (*p)++ the value stored in y is the old value. Integer division in C truncates toward zero.

## GATE CS: Algorithms

### Analysis
- Master theorem for T(n) = aT(n/b) + f(n), with c = log_b a: if f(n) = O(n^(c−ε)) then T = Θ(n^c); if f(n) = Θ(n^c) then T = Θ(n^c log n); if f(n) = Ω(n^(c+ε)) and the regularity condition holds, then T = Θ(f(n)).
- Common results: binary search Θ(log n); merge sort Θ(n log n) in every case; quicksort Θ(n log n) on average and Θ(n²) in the worst case; heap sort Θ(n log n); comparison sorting needs Ω(n log n) comparisons.
- Stable sorts: insertion, merge, bubble, counting. Heap sort, selection sort and the usual quicksort are not stable.

### Hashing
- Linear probing tries h(k), h(k) + 1, … mod m; it suffers primary clustering. Quadratic probing and double hashing reduce clustering. With chaining, the expected search cost is Θ(1 + α), where α = n/m is the load factor.

### Design techniques
- Greedy: activity selection, Huffman coding, fractional knapsack, Kruskal, Prim, Dijkstra.
- Dynamic programming: optimal substructure plus overlapping subproblems. LCS: L[i][j] = L[i−1][j−1] + 1 if the characters match, else max(L[i−1][j], L[i][j−1]); time Θ(mn). 0/1 knapsack takes Θ(nW). Matrix-chain order takes Θ(n³).
- Divide and conquer: merge sort, quicksort, binary search, Strassen (Θ(n^2.81)).

### Graph algorithms
- BFS and DFS take Θ(V + E) with adjacency lists. DFS gives topological order (reverse finishing order) and finds strongly connected components.
- Kruskal sorts edges and adds each edge that joins two different components (union-find), in O(E log E). Prim grows one tree, in O(E log V) with a binary heap. With distinct edge weights the MST is unique.
- Dijkstra works only with non-negative edge weights, in O((V + E) log V) with a binary heap. Bellman–Ford allows negative edges, detects negative cycles and runs in O(VE). Floyd–Warshall finds all-pairs shortest paths in Θ(V³).

**Worked example.** T(n) = 3T(n/3) + n: c = log₃3 = 1 and f(n) = n = Θ(n¹), so T(n) = Θ(n log n).

**Traps.** Dijkstra finalises vertices in order of distance, not in order of discovery. A recurrence like T(n) = 2T(n/2) + n log n falls outside the basic three cases; its answer is Θ(n log² n).

## GATE CS: Theory of Computation

### Regular languages
- DFA, NFA, ε-NFA and regular expressions describe exactly the regular languages. The subset construction can turn an n-state NFA into a DFA with up to 2^n states.
- Minimal DFA: the number of states equals the number of Myhill–Nerode classes. Example counts: strings containing a fixed substring of length k need k + 1 states; binary numbers divisible by n need n states (when n is odd).
- Regular languages are closed under union, intersection, complement, concatenation, Kleene star, reversal, homomorphism and difference.
- Pumping lemma for regular languages (used to prove non-regularity): {aⁿbⁿ}, {w : #a(w) = #b(w)} and {a^p : p prime} are not regular. A language that needs only a bounded count, such as a count modulo k, is regular.

### Context-free languages
- PDAs accept exactly the CFLs. Deterministic CFLs are a proper subset.
- CFLs are closed under union, concatenation, star, reversal and intersection with a regular language. They are not closed under intersection or complement. DCFLs are closed under complement but not under union.
- {aⁿbⁿcⁿ} is not context-free; {aⁿbⁿ} and palindromes are.

### Turing machines and decidability
- Recursive (decidable) languages are closed under complement; recursively enumerable languages are not. If both L and its complement are RE, then L is recursive.
- Decidable: membership and emptiness for CFGs; emptiness, finiteness and equivalence for DFAs.
- Undecidable: the halting problem; whether a CFG generates Σ*; whether two CFGs are equivalent; whether a CFG is ambiguous; any non-trivial property of the language of a Turing machine (Rice's theorem).

**Worked example.** Strings over {a, b} that end in ab: the states remember "nothing useful", "last symbol a", and "last two symbols ab", so the minimal DFA has 3 states.

**Traps.** The intersection of two CFLs need not be context-free, but the intersection of a CFL with a regular language always is. A subset of a regular language need not be regular.

## GATE CS: Compiler Design

### Phases
- Lexical analysis turns characters into tokens (keywords, identifiers, constants, operators, punctuation) and removes white space and comments. Syntax analysis builds the parse tree. Semantic analysis checks types and declarations. Then come intermediate code generation, optimisation and code generation.
- Each multi-character operator such as >=, ++ or += is a single token.

### Parsing
- FIRST(α) is the set of terminals that can begin a string derived from α (plus ε if α ⇒* ε). FOLLOW(A) is the set of terminals that can appear immediately after A in some sentential form; $ is in FOLLOW of the start symbol.
- LL(1) needs no left recursion and no common prefixes; for each pair A → α | β, FIRST(α) and FIRST(β) must be disjoint, and if β ⇒* ε then FIRST(α) and FOLLOW(A) must be disjoint.
- Power of the bottom-up parsers: LR(0) < SLR(1) < LALR(1) < CLR(1). LALR(1) has the same number of states as SLR(1) and LR(0), and it can introduce reduce–reduce conflicts (never new shift–reduce conflicts) when it merges CLR(1) states.
- Every LL(1) grammar is LR(1). An ambiguous grammar is never LL(1) or LR(1).

### Syntax-directed translation and runtime
- S-attributed definitions use only synthesized attributes and are evaluated bottom-up. L-attributed definitions also allow inherited attributes taken from the parent or from siblings to the left.
- In a grammar, operators lower in the derivation chain have higher precedence; left recursion gives left associativity.
- Activation records hold parameters, local variables, return address, saved registers and the control link; static scoping needs an access link.

### Intermediate code and optimisation
- Three-address code; a basic block starts at a leader (the first instruction, any jump target, and any instruction right after a jump).
- Local optimisations: constant folding, common subexpression elimination, dead code elimination, strength reduction. Data-flow analyses: live variables (backward), reaching definitions (forward), available expressions (forward).

**Worked example.** For S → aSb | ε, FIRST(S) = {a, ε} and FOLLOW(S) = {b, $}.

**Traps.** FOLLOW sets never contain ε. Undeclared variables and type mismatches are semantic errors, not syntax errors.

## GATE CS: Operating System

### Processes and threads
- System calls move control from user mode to kernel mode. fork() returns 0 to the child and the child's PID to the parent; n consecutive fork() calls create 2^n − 1 new processes.
- Threads of one process share code, global data, the heap and open files; each thread has its own stack, registers and program counter.

### CPU scheduling
- Turnaround time = completion − arrival; waiting time = turnaround − burst; response time = first run − arrival.
- FCFS suffers the convoy effect. SJF minimises the average waiting time among non-preemptive schedules; SRTF is its preemptive form. Round robin's behaviour depends on the quantum. Priority scheduling can starve low-priority jobs; aging fixes this.

### Synchronisation and deadlock
- A solution to the critical-section problem needs mutual exclusion, progress and bounded waiting. Semaphore wait (P) decrements and blocks when the value is negative; signal (V) increments.
- A counting semaphore with initial value s after p waits and v signals (all completing) has value s − p + v.
- Coffman's four necessary conditions for deadlock: mutual exclusion, hold and wait, no preemption, circular wait.
- Banker's algorithm: Need = Max − Allocation. Repeatedly pick a process with Need ≤ Work, then set Work = Work + its Allocation. The state is safe if every process can finish.

### Memory management
- Paging: logical address = page number + offset. Page-table size = number of pages × entry size. With a TLB, effective access time = h(t + m) + (1 − h)(t + 2m) for a one-level table.
- Page replacement: FIFO (subject to Belady's anomaly), LRU and Optimal (the minimum possible faults; neither LRU nor Optimal shows Belady's anomaly).
- Thrashing: too little memory for the working set, so the page-fault rate soars.

### File systems and disks
- Allocation methods: contiguous, linked (FAT is a variant) and indexed (inodes with direct, single, double and triple indirect pointers).
- Disk scheduling: FCFS, SSTF, SCAN, C-SCAN, LOOK.

**Worked example.** With a 36-bit logical address, 8 KB pages and 4-byte entries there are 2³⁶/2¹³ = 2²³ pages, so a one-level page table needs 2²³ × 4 B = 32 MB.

**Traps.** Waiting time excludes the process's own burst time. Starvation and deadlock are different: a starved process could run in principle but keeps being passed over.

## GATE CS: Databases

### ER and relational model
- Strong and weak entities; a weak entity is identified through its owner and a partial key. A 1 : N relationship is usually represented by putting the key of the "1" side into the "N" side.
- Relational algebra: σ (select), π (project), ⋈ (join), ∪, −, ×, ρ, ÷ (division answers "for all" queries). Tuple relational calculus is equivalent in power for safe expressions.

### SQL
- WHERE filters rows before grouping; HAVING filters groups after aggregation.
- COUNT(*) counts rows; COUNT(col) ignores NULLs; COUNT(DISTINCT col) ignores NULLs and duplicates. Other aggregates (SUM, AVG, MIN, MAX) also ignore NULLs.
- Comparison with NULL gives UNKNOWN, so a WHERE condition on NULL fails unless IS NULL is used.

### Functional dependencies and normal forms
- Closure X⁺: add the right side of every FD whose left side lies inside the current set, until nothing changes. X is a superkey if X⁺ contains every attribute; a candidate key is a minimal superkey.
- An attribute that never appears on any right side must be in every key.
- 2NF: no non-prime attribute depends on part of a candidate key. 3NF: for every FD X → A, X is a superkey or A is prime. BCNF: for every non-trivial FD X → A, X is a superkey.
- BCNF decomposition is always lossless but may not preserve dependencies; a 3NF decomposition can always be made both lossless and dependency-preserving.

### Indexing and transactions
- B+ tree internal node of order p: p·P + (p − 1)·K ≤ block size, where P is the pointer size and K the key size. Leaves hold the keys and record pointers and are linked together.
- ACID properties. A schedule is conflict serializable if its precedence graph (an edge Tᵢ → Tⱼ for each conflicting pair — same item, at least one write — with Tᵢ's operation first) has no cycle; a topological order gives an equivalent serial schedule.
- Two-phase locking guarantees conflict serializability; strict 2PL also avoids cascading aborts. Timestamp ordering and the Thomas write rule are alternatives.

**Worked example.** R(P, Q, S, T) with P → Q and Q → S, T. P⁺ = PQST, so P is the only candidate key. Q → S is a transitive dependency, so R is in 2NF but not in 3NF.

**Traps.** A single-attribute key makes 2NF automatic, but not 3NF. Two reads of the same item never conflict.

## GATE CS: Computer Networks

### Layering and switching
- OSI has 7 layers, TCP/IP has 4–5. Data link frames, network packets, transport segments.
- Circuit switching reserves a path; packet switching shares links. Transmission delay = L/R; propagation delay = d/v.

### Data link layer
- Stop-and-wait efficiency = 1/(1 + 2a), where a = Tp/Tt. For full utilisation the window must be at least 1 + 2a.
- With k-bit sequence numbers, Go-Back-N allows a window of 2^k − 1 and Selective Repeat allows 2^(k−1).
- CRC: append r zeros (r = degree of the generator), divide modulo 2 and append the remainder. The receiver gets remainder 0 for an error-free frame.
- CSMA/CD: minimum frame size = 2 × Tp × bandwidth, so that a collision is detected before transmission ends.
- ARP maps an IPv4 address to a MAC address on the local network.

### Network layer
- IPv4: a /n prefix leaves 32 − n host bits, giving 2^(32−n) − 2 usable hosts. The network address has all host bits 0 and the broadcast address has all host bits 1.
- Fragmentation: every fragment except the last carries data in a multiple of 8 bytes; the offset field counts 8-byte units.
- Routing: distance vector (Bellman–Ford, count-to-infinity problem, as in RIP) and link state (Dijkstra, flooded link-state packets, as in OSPF).

### Transport and application layers
- TCP is connection-oriented and reliable with a three-way handshake, flow control (receiver window) and congestion control (slow start doubles cwnd each RTT up to ssthresh, then additive increase; a timeout sets ssthresh to half of cwnd and cwnd to 1 MSS). UDP is connectionless.
- Well-known ports: HTTP 80, HTTPS 443, DNS 53, SMTP 25, FTP 20/21, SSH 22, Telnet 23. DNS mostly uses UDP; HTTP runs over TCP.

**Worked example.** For 10.20.30.130/25 the host part is the last 7 bits. The network is 10.20.30.128, the broadcast address is 10.20.30.255, and there are 126 usable hosts.

**Traps.** Selective Repeat's window limit is half the sequence space, not one less than it. Measure frame sizes in bits before comparing them with bandwidth × time.
