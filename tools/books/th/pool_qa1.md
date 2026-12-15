# Arithmetic in Depth I: Interest, Averages and Work

These three topics appear in almost every government and bank exam: SSC, Railway, Bank, Police, Defence and state PSC papers each carry one to four questions from them. This chapter builds each topic from the definition up, gives the formulas and the shortcuts that save time, and works through examples at three levels: basic (Group D, Constable, MTS), standard (CGL, CHSL, NTPC, Clerk) and advanced (PO, CGL Tier 2, CDS). Every example uses fresh numbers, so practise the method, not the answer.

## Simple and Compound Interest

### The idea

When you borrow money, you pay back the **principal** (P) plus **interest** for the use of it. The **rate** (R) is the interest on ₹100 for one year, and the **time** (T) is counted in years. The total paid back is the **amount** (A = P + interest).

- **Simple interest (SI):** interest is charged only on the original principal, so it is the same every year.
- **Compound interest (CI):** each year's interest is added to the principal, and the next year's interest is charged on this larger sum: "interest on interest".

### Simple interest

**SI = P × R × T ÷ 100**, and **A = P + SI = P(1 + RT/100)**.

Rearranging gives the other three quantities:

| To find | Formula |
|---|---|
| Principal | P = 100 × SI ÷ (R × T) |
| Rate | R = 100 × SI ÷ (P × T) |
| Time | T = 100 × SI ÷ (P × R) |

**Time in months or days.** Convert to years first: 9 months = 9/12 year; 73 days = 73/365 = 1/5 year. In bank-style questions, count the days excluding the first day and including the last.

**"A sum becomes n times itself."** The interest equals (n − 1) times the principal, so **R × T = 100(n − 1)**. A sum that doubles in 8 years has R = 100 ÷ 8 = 12.5%. At the same rate, it becomes three times itself when RT = 200, that is, in 16 years.

**Instalments under SI.** If a debt is cleared in equal yearly instalments x, each instalment earns simple interest from its payment date to the end. A common form: the sum P due in n years at r% is paid in n equal instalments; then P + interest on P = n·x + interest on the instalments. Write it out year by year rather than memorising a formula.

### Compound interest

Compounded yearly: **A = P(1 + R/100)ᵀ**, and **CI = A − P**.

| Compounding | Rate per period | Number of periods |
|---|---|---|
| Yearly | R | T |
| Half-yearly | R/2 | 2T |
| Quarterly | R/4 | 4T |

**Different rates in different years:** A = P(1 + R₁/100)(1 + R₂/100)(1 + R₃/100).

**Fraction of a year:** for 2½ years at 10% yearly compounding, A = P × 1.1² × (1 + 5/100). The half-year uses half the rate as simple interest.

### Shortcuts that save time

1. **Two-year difference.** For the same P, R and 2 years: **CI − SI = P(R/100)²**. For 3 years: CI − SI = P(R/100)²(3 + R/100).
2. **Effective rate for 2 years** at R% compound: 2R + R²/100. At 10%, the effective two-year rate is 21%; at 15%, 32.25%.
3. **Successive amounts.** If a sum amounts to A₁ after n years and A₂ after n + 1 years at CI, then **R = (A₂ − A₁)/A₁ × 100**. If it amounts to A₁ after 2 years and A₂ after 4 years, then (1 + R/100)² = A₂/A₁.
4. **Doubling under CI.** If a sum doubles in t years at CI, it becomes 4 times in 2t years and 8 times in 3t years, because the factor (1 + R/100)ᵗ = 2 multiplies.
5. **Rule of 72 (estimate only).** Money doubles under CI in about 72 ÷ R years. Useful for checking options, not for exact answers.

### Worked examples

**Basic.** Find the simple interest on ₹6,400 at 7.5% a year for 4 years.
SI = 6,400 × 7.5 × 4 ÷ 100 = ₹1,920.

**Basic.** At what rate will ₹3,500 earn ₹630 in 3 years at simple interest?
R = 100 × 630 ÷ (3,500 × 3) = 63,000 ÷ 10,500 = 6%.

**Standard.** ₹12,000 is lent at 10% a year compounded half-yearly for 1 year. Find the amount.
Rate per half-year 5%, two periods: 12,000 × 1.05² = 12,000 × 1.1025 = ₹13,230.

**Standard.** The difference between CI and SI on a sum for 2 years at 8% a year is ₹96. Find the sum.
P(8/100)² = 96, so P × 0.0064 = 96 and P = ₹15,000.

**Advanced.** A sum amounts to ₹13,310 in 3 years and ₹14,641 in 4 years at CI. Find the rate and the principal.
R = (14,641 − 13,310)/13,310 × 100 = 1,331/13,310 × 100 = 10%. Then P = 13,310 ÷ 1.1³ = 13,310 ÷ 1.331 = ₹10,000.

**Advanced.** Two equal sums are lent, one at 8% simple interest for 5 years and the other at 10% simple interest for 3 years. The difference in interest is ₹1,500. Find each sum.
Interest per ₹100: 40 and 30, difference 10 per ₹100. So P × 10/100 = 1,500 and P = ₹15,000.

### Common traps

- Using annual rate with half-yearly periods: always halve the rate and double the periods together.
- Reading "amount" as "interest". Amount includes the principal.
- In CI − SI shortcuts, the formula P(R/100)² is only for exactly 2 years.
- Rounding too early in CI: keep fractions such as 1.1³ = 1.331 exact.

## Average and Ages

### Average

The **average (arithmetic mean)** of n values is their sum divided by n: **average = sum ÷ n**, so **sum = average × n**. Almost every average question is solved by converting averages back into sums.

**Key facts**

- Adding the same number k to every value raises the average by k; multiplying every value by k multiplies the average by k.
- Average of consecutive numbers (or any equally spaced list) = (first + last) ÷ 2.
- Average of the first n natural numbers = (n + 1)/2; of the first n even numbers = n + 1; of the first n odd numbers = n.
- **Weighted average:** if groups of sizes n₁ and n₂ have averages a₁ and a₂, the combined average is (n₁a₁ + n₂a₂) ÷ (n₁ + n₂). It always lies between a₁ and a₂, closer to the larger group.

### Replacement and inclusion

- **One value replaced:** new value = old value + (change in average × number of values). If the average weight of 10 people rises by 1.2 kg when one person of 55 kg is replaced, the newcomer weighs 55 + 12 = 67 kg.
- **One value added:** new value = new average + (new average − old average) × old count. If the average of 24 students is 15 years and including the teacher makes it 16, the teacher is 16 + 1 × 24 = 40 years.
- **One value removed:** removed value = old sum − new sum.

### Cricket and marks problems

- Batting average = runs ÷ innings. To raise an average from a to b in the next innings after n innings, the runs needed = b(n + 1) − an.
- When a marks total is misread (a 64 written as 46), the sum changes by the difference (18), so the average changes by 18 ÷ n.

### Ages

Age questions are linear equations in disguise. Two rules:

1. **Everyone ages equally.** In t years, every person's age rises by t, so the **difference** between two ages never changes.
2. **Write the present ages first.** Let the present ages be x and y (or a ratio such as 3k and 5k), then shift by "t years ago" or "after t years".

| Statement | Equation |
|---|---|
| A is twice as old as B | A = 2B |
| 5 years ago, A was three times B | A − 5 = 3(B − 5) |
| The ratio of their ages after 6 years will be 4 : 5 | (A + 6)/(B + 6) = 4/5 |
| The sum of their ages is 50 | A + B = 50 |

### Worked examples

**Basic.** The average of 8 numbers is 26. What is their sum?
Sum = 8 × 26 = 208.

**Basic.** The average of 6, 11, 16, 21, 26 and 31 is:
Equally spaced, so (6 + 31) ÷ 2 = 18.5.

**Standard.** The average of 15 results is 42. The average of the first 8 is 40 and of the last 8 is 45. Find the 8th result.
First 8 total 320, last 8 total 360, all 15 total 630. The 8th result is counted twice: 320 + 360 − 630 = 50.

**Standard.** The present ages of a mother and daughter are in the ratio 9 : 4. After 8 years the ratio will be 13 : 8. Find the daughter's age now.
(9k + 8)/(4k + 8) = 13/8 → 72k + 64 = 52k + 104 → k = 2. Daughter = 8 years.

**Advanced.** A batsman scores 92 runs in his 17th innings and raises his average by 3. What is his average after the 17th innings?
Let the average after 16 innings be a. Then 16a + 92 = 17(a + 3), so a = 41 and the new average is 44.

**Advanced.** In a class, the average marks of 30 boys are 62 and of 20 girls are 72. Five boys with an average of 50 leave. Find the new class average.
Total = 1,860 + 1,440 = 3,300. After removing 250, the total is 3,050 for 45 students, so the average is 67.78 (to two decimals).

### Common traps

- In "the 8th result counted twice" questions, add both partial sums before subtracting.
- In ages, forgetting to add the same years to both people.
- Treating a ratio of ages as the ages themselves: 3 : 5 means 3k and 5k.

## Time and Work, Pipes and Cisterns

### The work model

If a person finishes a job in n days, he does **1/n of the job per day**. Work rates add when people work together. The **LCM method** avoids fractions: take the total work as the LCM of the days, then each person's daily output is a whole number.

**Example of the LCM method.** A takes 12 days and B takes 18 days. Take total work = 36 units. A does 3 units a day, B does 2. Together 5 units a day, so they need 36 ÷ 5 = 7.2 days.

### Core formulas

| Situation | Result |
|---|---|
| A in a days, B in b days, together | ab ÷ (a + b) days |
| A, B, C together | 1 ÷ (1/a + 1/b + 1/c) days |
| A and B together in t days, A alone in a days | B alone: at ÷ (a − t) days |
| M₁ men in D₁ days for W₁ work, and M₂ men in D₂ days for W₂ | M₁D₁/W₁ = M₂D₂/W₂ (add hours per day H if given: M₁D₁H₁/W₁ = M₂D₂H₂/W₂) |

**Efficiency.** If A is 50% more efficient than B, A's rate is 1.5 times B's, so A takes 1/1.5 = 2/3 of B's time.

**Wages.** Wages are shared in the ratio of work done. If A and B work for the same days, that is the ratio of their daily rates.

**Leaving and joining.** Write the work done in each phase: "A and B work for 4 days, then A leaves" means (A + B) × 4 + B × (remaining days) = total.

### Pipes and cisterns

A pipe that fills a tank in n hours fills 1/n per hour; a pipe (or leak) that empties it in m hours removes 1/m per hour. **Treat filling as positive and emptying as negative**, then add.

- Two inlets a and b, one outlet c: net rate = 1/a + 1/b − 1/c.
- A leak makes a tank that normally fills in a hours fill in b hours (b > a). The leak alone empties the full tank in ab ÷ (b − a) hours.
- Alternate hours (A one hour, B the next): find the work in one two-hour cycle, run whole cycles, then finish the remainder hour by hour. Check whether the tank fills partway through a cycle.

### Worked examples

**Basic.** A can paint a wall in 10 days and B in 15 days. How long together?
10 × 15 ÷ 25 = 6 days.

**Basic.** 18 workers finish a road in 20 days. How many days will 24 workers take?
18 × 20 = 360 worker-days; 360 ÷ 24 = 15 days.

**Standard.** A and B together finish a job in 8 days; A alone takes 12 days. How long does B take alone?
8 × 12 ÷ (12 − 8) = 24 days.

**Standard.** Pipe A fills a tank in 6 hours and pipe B in 9 hours. A leak empties it in 18 hours. All three are opened. How long to fill?
Total = 18 units. A: 3, B: 2, leak: −1. Net 4 units an hour, so 18 ÷ 4 = 4.5 hours.

**Advanced.** 12 men working 8 hours a day build a 240 m wall in 10 days. How many days will 15 men working 6 hours a day take to build a 300 m wall?
12 × 10 × 8 ÷ 240 = 15 × D × 6 ÷ 300 → 4 = 90D ÷ 300 → D = 13⅓ days.

**Advanced.** A can do a job in 20 days. B is 25% more efficient than A. They start together, but A leaves 3 days before the job is finished. How long does the job take?
A's rate 1/20; B's rate 1.25/20 = 1/16. Let the job take t days. A works t − 3 days: (t − 3)/20 + t/16 = 1 → 4(t − 3) + 5t = 80 → 9t = 92 → t = 10²/₉ days.

### Common traps

- Adding days instead of rates: 6 days + 9 days never gives the time together.
- Forgetting that efficiency and time are inversely related.
- In alternate-hour problems, assuming the tank fills only at the end of a full cycle.
