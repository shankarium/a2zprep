# Bank Reasoning II: Inequality, Syllogism, Coding and Other Types

After puzzles, bank reasoning sections have 10 to 15 short questions from these types. Each takes 20 to 40 seconds with the right method, so they are the fastest marks in the paper.

## Inequality: Direct and Coded

- **Direct inequality:** statements like A ≥ B > C = D < E. To compare two elements, follow the chain between them:
    - If all signs point the same way (> and ≥ together), the conclusion follows with the stronger sign (> if any > appears; ≥ only if all are ≥ or =).
    - If the chain has opposite signs (> and <), **no relation** can be derived.
- **Either–or:** when two conclusions are A > B and A = B, and neither follows alone but the statement shows A ≥ B, then "either I or II follows". The pair must involve the same two elements and together make ≥ (or ≤).
- **Coded inequality:** symbols stand for relations (e.g. P @ Q means P > Q; P # Q means P ≤ Q). Decode each statement first, then solve as direct inequality.
- **Combined statements:** "A > B ≤ C; D ≥ C = E" — join on the common element.

**A solved statement.** P > Q ≥ R = S < T ≤ U

| Conclusion | Path | Result |
|---|---|---|
| P > S | P > Q ≥ R = S | Follows |
| Q ≥ S | Q ≥ R = S | Follows |
| Q > S | Same path, but no ">" in it | Does not follow |
| R < U | R = S < T ≤ U | Follows |
| P > T | S lies between with "<" on the other side | No relation |

The rule in one line: walk from one letter to the other. If you meet only >, ≥ and =, the first is greater. One ">" on the way is enough to drop the "or equal". If you meet both > and <, stop.

**An either–or case.** From Q ≥ S, take the two conclusions "Q > S" and "Q = S". Neither is sure, but one of the two must be true. So the answer is "either I or II". If the statement had given no relation at all, three things would be possible (>, <, =), and two conclusions could not cover them.

**Coded: solved.** Let @ mean ≥, # mean ≤, $ mean >, % mean < and & mean =. The statement is M $ N, N @ K, K & T. Decode it to M > N ≥ K = T.

- M $ T (M > T): follows.
- N @ T (N ≥ T): follows.
- T % M (T < M): follows, since it is the first one read backwards.
- N $ K (N > K): does not follow.

Write the decoded line once at the top and never go back to the symbols.

**Filling the blanks.** "Which signs make A > C certain in A __ B __ C?" At least one must be > and the other >, ≥ or =. So "≥, >" works and "≥, ≥" does not.

**Common slips.** Reading "≤" as "<", using a conclusion as if it were a statement, and joining two statements that share no letter. If the letters do not meet, there is no relation.

!!! note "Asked in past papers"
    IBPS Clerk and RRB prelims give 3–5 inequality questions, often with three statements and two conclusions including an either–or case.

## Syllogism: Venn Method, "Only a Few" and Possibilities

- **Draw the least-overlap Venn diagram** that satisfies every statement, then test each conclusion:
    - **Definite conclusions** must be true in every possible diagram.
    - **Possibility conclusions** ("some A can be B", "all A being B is a possibility") are true if at least one valid diagram allows them.
- **Statement types:** All A are B (A inside B); Some A are B (overlap); No A is B (separate); Some A are not B (part of A outside B).
- **"Only a few A are B"** means some A are B and some A are not B (so "all A are B" is false).
- **"Only A are B"** means all B are A.
- **Complementary pair (either–or):** "Some A are B" and "No A is B", when neither is definite, form an either–or pair.
- **Common traps:** "All A are B" does not mean "All B are A"; "Some A are not B" never follows from a statement about "some A are B".

**A solved set.** Statements: Only a few cats are dogs. All dogs are cows. No cow is a hen.

| Conclusion | Result | Why |
|---|---|---|
| Some cats are cows | Follows | The cats that are dogs are cows |
| Some cats are not hens | Follows | Those same cats are cows, and no cow is a hen |
| All cats being dogs is a possibility | Does not follow | "Only a few" says that some cats are not dogs |
| All cows being cats is a possibility | Follows | Nothing in the statements goes against it |
| Some dogs are hens | Does not follow | All dogs are cows, and no cow is a hen |

**What the key words mean.**

| Words | Read as |
|---|---|
| Only a few A are B | Some A are B, and some A are not B |
| A few A are B; some A are B | Some A are B |
| Only A are B | All B are A |
| No A is B | No B is A as well |
| At least some A are B | Some A are B |
| Each, every, any A is B | All A are B |

**Two separate questions.** For a definite conclusion ask, "Can I draw a correct picture in which this is false?" If you can, it does not follow. For a possibility ask, "Can I draw a correct picture in which this is true?" If you can, it follows.

**One more point about possibility.** If a thing is already certain, some exam keys do not accept it as a "possibility". For example, when "All dogs are cows" is given, "Some dogs being cows is a possibility" may be marked wrong. Follow the key of the exam you are taking and check its past papers.

**"Only a few" in both directions.** "Only a few A are B" tells you about A and not about B. All B may still be A. This is a favourite trap.

**Order of work.** Draw the "all" statements first, then "no", then "some" and "only a few". Mark a cross in any region that must stay empty.

!!! note "Asked in past papers"
    Syllogism with "only a few" and possibility conclusions is a fixed 3–5-question block in IBPS PO, SBI PO and Clerk prelims.

## Coding–Decoding: New Pattern

- **Word coding:** sentences coded as groups of symbols ("sky is blue" = "ka pa ta"); find common words between sentences to fix codes.
- **Letter coding:** each letter shifted by a rule (+1, −1, opposite letter: A↔Z, B↔Y; position values A = 1… Z = 26; reverse letters ↔ numbers).
- **Bank-style new pattern:** a word is coded by several steps — for example, vowels are replaced by the next letter, consonants by the previous letter, then the word is reversed. Find the rule from the example and apply each step carefully.
- **Conditional coding:** digits and symbols coded by conditions ("if the first element is even and the last is odd, interchange their codes").
- Remember the **EJOTY** positions: E = 5, J = 10, O = 15, T = 20, Y = 25.

**A solved word code.**

- "open the main gate" = "ze ko li pa"
- "main road is closed" = "mi li so ru"
- "the road to gate" = "ko so pa tu"
- "shut the door" = "pa ne vu"

1. *main* is common to the first two, and so is *li*. So main = li.
2. *road* is common to the second and third: road = so.
3. *the* and *gate* are both in the first and third: they are *ko* and *pa*, in some order.
4. The fourth has *the* but not *gate*, and it has *pa*. So the = pa and gate = ko.
5. In the first only *open* is left: open = ze.

*is* and *closed* are mi and ru, but which is which cannot be known. The right option for "is" may be "either mi or ru".

**A solved step code.** Rule: change each vowel to the next letter and each consonant to the letter before it, then write the word backwards. For PLANE: P → O, L → K, A → B, N → M, E → F. This gives OKBMF. Written backwards it is **FMBKO**.

Do one step for the full word before you start the next. Do not mix the steps letter by letter.

**A solved condition code.** Codes: B = 5, 7 = @, K = 2, 4 = #, 9 = &. Condition: if the first is a letter and the last is a digit, change the codes of these two.

For "B 7 K 4", the plain code is 5 @ 2 #. The first is a letter and the last is a digit, so 5 and # change places: **# @ 2 5**.

Check the conditions one by one and mark the one that applies. If none applies, use the plain code.

**Finding the rule when it is not given.** Write the positions of the letters above the word and its code. Look at the last letter first, because a reversal shows up there. Then check if vowels and consonants move in different ways.

!!! note "Asked in past papers"
    Clerk prelims usually have a 3–5-question word-coding set; PO mains use multi-step letter and number coding.

## Alphanumeric and Word Series

- **Alphanumeric series:** a string of letters, digits and symbols. Typical questions: "how many symbols are immediately followed by a digit and preceded by a letter", "which element is 7th to the right of the 14th from the left" (convert to a single position: 14 + 7 = 21st from the left).
- **Number-based series:** a list of three-digit numbers with operations ("if 1 is added to the first digit of each number, how many numbers become even").
- **Word series:** five or six words; questions on letters after rearranging alphabetically, letters between in the alphabet, words formed.
- **Alphabet tips:** position from the left = n; from the right = 27 − n. Opposite letter pairs sum to 27.

!!! note "Asked in past papers"
    1–3 questions per prelims; number-based three-digit series are frequent in IBPS RRB and Clerk.

## Blood Relations: Direct and Coded

- **Draw the family tree:** + or square for male, − or circle for female, horizontal line for siblings, double line for spouses, vertical line for generations.
- **Pointing statements:** "Pointing to a man, A said, 'His mother is the only daughter of my father'" → his mother is A's sister (or A herself if A is female).
- **Coded relations:** "A $ B means A is the father of B; A # B means A is the sister of B" — decode, draw, answer.
- **Gender is often unknown;** do not assume it from the name. Answer "cannot be determined" when it truly is.

**A solved code.** P @ Q: P is the mother of Q. P # Q: P is the husband of Q. P & Q: P is the sister of Q. P % Q: P is the son of Q.

Take A # B @ C & D.

1. A is the husband of B.
2. B is the mother of C.
3. C is the sister of D, so B is the mother of D too.
4. A is the father of C and D. C is his daughter. D may be a son or a daughter, because no sign tells D's sex.

To say "D is the son of A" we would also need a sign that makes D male, such as D % A.

**A solved family.** J is married to K. L is the daughter of K. M is the brother of L. N is married to M and has a son P. How is J related to P?

- L and M are children of J and K. M and N are the parents of P.
- So J is a grandparent of P.
- J may be the husband or the wife, since "married to" does not tell. The answer is "cannot be determined" if the options are only grandfather and grandmother.

**Three generations on paper.** Draw three lines, one below the other. Put grandparents on the top line, parents in the middle and children at the bottom. Each clue then moves you up, down or along a line.

**In-laws.** The husband's or wife's parents are father-in-law and mother-in-law. A son's wife is a daughter-in-law. The brother of a wife, the brother of a husband and the husband of a sister are all called brother-in-law.

**Who is a couple?** In a set of eight people with three married couples, find first the two people who have no partner. In most sets they are in the youngest generation, or one is a widowed grandparent.

**Mixed puzzles.** Bank papers join family relations with seating or ages. Solve the family tree first and keep it beside the seating plan. A clue such as "the wife of R sits second to the left of her son" then gives you two names.

!!! note "Asked in past papers"
    One or two direct questions plus coded blood relations inside puzzles appear in every bank prelims.

## Direction and Distance (Including Coded Directions)

- **Draw** north up; turn right = clockwise. Shadows: in the morning the Sun is in the east, shadows fall to the west; in the evening, to the east.
- **Shortest distance** by Pythagoras (3-4-5, 5-12-13, 6-8-10, 8-15-17 triples save time).
- **Coded directions:** "P # Q means P is 5 m north of Q; P @ Q means P is 3 m east of Q" — draw each step.
- **Point-based direction sets:** several points with distances; questions ask the direction of one point from another, or the shortest distance.
- **Direction after turns:** count right turns as +90° and left as −90°.

!!! note "Asked in past papers"
    Coded direction sets of 3 questions are common in IBPS PO and SBI Clerk prelims.

## Order and Ranking in Bank Exams

- **Total** = rank from top + rank from bottom − 1.
- **Interchange:** if A and B swap positions and A's rank changes from 10th to 18th from the left, B moves by the same number of places in the other direction.
- **Persons between two people:** (rank from one end of the second) − (rank of the first) − 1, after converting both to the same end.
- **Ranking within puzzles:** combine with comparison (heights, marks).

!!! note "Asked in past papers"
    Usually 1–2 questions, often merged with letter or number series.

## Input–Output (Machine Input)

- A machine rearranges a line of words and/or numbers step by step. Find the rule by comparing each step with the previous one:
    - **Sorting rules:** words arranged in alphabetical order from the left, numbers in ascending order from the right, one element per step.
    - **Operation rules:** numbers changed by an operation (subtract the sum of digits; multiply by 2) at each step.
- **Questions:** "in which step does this arrangement appear", "what is the 4th element from the right in step III", "how many steps are needed".
- **Method:** note the number of steps in the example; identify which element moves in step I; check step II to confirm; then apply to the new input.

!!! note "Asked in past papers"
    A 5-question input–output set appears in SBI PO and IBPS PO mains; SBI Clerk mains also uses it.

## Data Sufficiency in Reasoning

- Decide whether the statements (I, II, sometimes III) are sufficient to answer; **do not solve fully**.
- Standard answer options: I alone sufficient; II alone sufficient; either I or II alone sufficient; I and II together needed; even together not sufficient.
- **Common topics:** seating ("who sits to the immediate right of P"), blood relations, ranking, coding, direction.
- **Trap:** a statement that gives two possible answers is not sufficient.

!!! note "Asked in past papers"
    Mains papers carry 3–5 data sufficiency questions (reasoning and quant both use this format).

## Critical and Analytical Reasoning

- **Statement–assumption:** an assumption is implicit and necessary for the statement to make sense. Advice, advertisements and appeals assume people will respond.
- **Statement–inference:** what follows from the passage (definitely true, probably true, data inadequate, probably false, definitely false).
- **Courses of action:** practical, feasible steps that solve or reduce the problem; reject extreme or impractical ones.
- **Strengthen and weaken:** find the option that supports or undermines the argument's central claim; irrelevant facts do neither.
- **Cause and effect:** identify which statement causes the other, or whether both have a common cause.
- **Conclusions and arguments:** strong arguments are relevant and important; weak ones are trivial or emotional.

!!! note "Asked in past papers"
    SBI PO and IBPS PO mains include 3–6 critical reasoning questions based on short passages; RBI Assistant and SBI Clerk mains include simpler assumption and course-of-action questions.
