# Reasoning in Depth I: Syllogism, Blood Relations, Clocks and Calendars

Syllogism, blood relations and clock-and-calendar questions appear in SSC, Railway, Bank, Police and state exams almost every year. They reward a fixed method more than talent: once you draw the right diagram or apply the right rule, the answer follows in under a minute. This chapter gives that method for each topic, the rules behind it, and graded worked examples.

## Syllogism

### What is being tested

You are given two or more **statements** and some **conclusions**. You must decide which conclusions follow *for certain* from the statements, assuming the statements are true even if they sound odd ("All cats are rivers"). Ignore real-world knowledge.

### The four statement types

| Type | Form | Diagram |
|---|---|---|
| Universal positive | All A are B | Circle A inside circle B |
| Universal negative | No A is B | Circles A and B apart |
| Particular positive | Some A are B | Circles A and B overlap |
| Particular negative | Some A are not B | Part of A lies outside B |

"Some" means "at least one, possibly all". So "Some A are B" does not rule out "All A are B".

### The Venn-diagram method

1. Draw the statements in the **least overlapping** way that still makes them true.
2. Test each conclusion: if you can draw a valid diagram where the conclusion is false, it does **not** follow.
3. A conclusion follows only if it is true in **every** valid diagram.

### Rules that settle most questions quickly

- **All A are B** → Some A are B, and Some B are A (both definite).
- **Some A are B** → Some B are A (definite). It never gives "All".
- **No A is B** → No B is A, Some A are not B, Some B are not A (all definite).
- **All A are B + All B are C** → All A are C.
- **All A are B + No B is C** → No A is C.
- **Some A are B + All B are C** → Some A are C.
- **Some A are B + No B is C** → Some A are not C.
- **Two particular statements** ("Some A are B, Some B are C") give **no** definite link between A and C.
- **All A are B + Some B are C** gives no definite link between A and C, because the C's may lie in the part of B outside A.

### "Either–or" (complementary pair)

When neither of two conclusions follows on its own, but together they cover every possibility, the answer is "either I or II follows". The pair must be about the **same two terms** and be of the types:

- Some A are B / No A is B, or
- All A are B / Some A are not B.

### "Possibility" questions

Bank exams ask "conclusion: All A being B is a possibility". A possibility follows if you can draw **at least one** valid diagram where it is true, and it does not contradict a definite statement. "No A is B" makes "Some A are B is a possibility" false.

### Worked examples

**Basic.** Statements: All roses are flowers. All flowers are plants. Conclusion: All roses are plants.
Follows: roses ⊂ flowers ⊂ plants.

**Standard.** Statements: Some pens are pencils. No pencil is an eraser. Conclusions: I. Some pens are not erasers. II. Some erasers are pens.
I follows (the pens that are pencils cannot be erasers). II does not follow: erasers and pens may not overlap at all.

**Standard.** Statements: All chairs are tables. Some tables are desks. Conclusions: I. Some chairs are desks. II. No chair is a desk.
Neither follows alone, but I and II form a complementary pair on the same terms (chairs, desks), so "either I or II follows".

**Advanced.** Statements: Only a few bags are boxes. All boxes are cartons. No carton is a crate. Conclusions: I. Some bags are not crates. II. All bags being cartons is a possibility.
"Only a few bags are boxes" means some bags are boxes and some bags are not boxes. Bags that are boxes are cartons, and cartons are not crates, so I follows. II: the bags that are not boxes could still be cartons, so "all bags being cartons" is possible and does not contradict anything. Both follow.

### Common traps

- Treating "Some A are B" as "Some A are not B". The first does not imply the second.
- Using real-world sense ("but roses are not plants?"). Only the statements count.
- "Only a few A are B" is stronger than "Some A are B": it also means some A are not B.

## Blood Relations

### The method: draw a family tree

Use a fixed notation and draw as you read:

- **+** for male, **−** for female (or squares and circles).
- A horizontal line (or =) for a married couple.
- A vertical line from a couple to their children.
- A short horizontal line between siblings.

Write each person once and connect relations; then read the answer off the tree.

### Relation vocabulary

| Relation | Meaning |
|---|---|
| Paternal / maternal | On the father's / mother's side |
| Uncle | Father's or mother's brother; also an aunt's husband |
| Aunt | Father's or mother's sister; also an uncle's wife |
| Cousin | Child of an uncle or aunt |
| Nephew / niece | Son / daughter of one's brother or sister |
| Brother-in-law | Spouse's brother, or sister's husband |
| Sister-in-law | Spouse's sister, or brother's wife |
| Grandson / granddaughter | Son's or daughter's son / daughter |

"Only son of my father" and "only son of my mother" mean the speaker himself if the speaker is male. "Only daughter of my mother", said by a woman, means herself.

### Question types

1. **Pointing or introducing:** "Pointing to a man, Ravi said, 'His sister is my mother's only daughter.'" Work from the speaker outwards: the speaker's mother's only daughter is the speaker's sister (or the speaker, if female).
2. **Coded relations:** "P × Q means P is the brother of Q, P + Q means P is the mother of Q." Translate each symbol into a link and draw the chain in order.
3. **Puzzle sets:** a family of 6–8 people with clues on generations, gender and marriages. Use a three-row tree for grandparents, parents and children.

### Worked examples

**Basic.** Pointing to a girl, Arun says, "She is the daughter of my father's only son." How is the girl related to Arun?
Arun's father's only son is Arun himself, so she is Arun's daughter.

**Standard.** A is the brother of B. B is the daughter of C. D is the husband of C. How is A related to D?
B is C's daughter, D is C's husband, so B and A are D's children. A is male (brother), so A is D's son.

**Standard (coded).** P $ Q means P is the father of Q; P # Q means P is the sister of Q; P @ Q means P is the wife of Q. What does M @ N $ O # R mean?
M is N's wife; N is O's father; O is R's sister. So N is the father of O and R, and M, N's wife, is their mother. M is the mother of R.

**Advanced (puzzle).** In a family of six — J, K, L, M, N, O — there are two married couples and three generations. K is the only grandchild. L is the mother of K. J is the father-in-law of L and has only one son. N is J's wife. M is L's husband, and O is L's mother. Who is K's paternal grandmother?
J has one son, and L is J's daughter-in-law, so L's husband M is J's son. K's father is M, so K's paternal grandparents are J and N. N is the paternal grandmother; O is the maternal grandmother.

### Common traps

- Assuming gender from a name. Use only words such as "son", "sister", "he".
- Confusing "brother-in-law" directions: your sister's husband and your wife's brother are both your brothers-in-law.
- In coded chains, reading the symbols in the wrong order. Always read left to right, one pair at a time.

## Clocks and Calendars

### Clocks: the core numbers

- The minute hand moves **6° per minute**; the hour hand moves **0.5° per minute** (30° per hour).
- The minute hand gains **5.5° per minute** on the hour hand, or 55 minute-spaces in 60 minutes.
- **Angle at H hours and M minutes = |30H − 5.5M|.** If the result is over 180°, subtract it from 360° for the smaller angle.

### When do the hands meet, oppose or form a right angle?

Between H and H + 1 o'clock:

| Position | Minutes past H |
|---|---|
| Together (0°) | 60H ÷ 11 |
| Opposite (180°) | 2(30H ± 180) ÷ 11 |
| Right angle (90°) | 2(30H ± 90) ÷ 11 |

In general, the hands are θ degrees apart at **M = 2(30H ± θ) ÷ 11** minutes past H; take the values that fall between 0 and 60.

**Counts in a day.** In 12 hours the hands coincide 11 times, are opposite 11 times and are at right angles 22 times. In 24 hours: 22, 22 and 44.

### Gaining and losing clocks

If a clock gains g minutes per hour, then in t true hours it shows t × (60 + g)/60 hours. If it is correct at one time, it is correct again when the total gain reaches 12 hours (720 minutes) for a 12-hour dial.

### Mirror images of clocks

For a mirror placed beside the clock (vertical mirror), the mirror time is **11:60 − actual time** (for times other than 12:00 and 6:00). For a water image (horizontal mirror), use **18:30 − actual time**, adjusting past 12 as needed.

### Calendars: odd days

**Odd days** are the days left over after complete weeks. They tell you how far the day of the week shifts.

| Period | Odd days |
|---|---|
| Ordinary year (365 days) | 1 |
| Leap year (366 days) | 2 |
| 100 years | 5 |
| 200 years | 3 |
| 300 years | 1 |
| 400 years | 0 |

**Leap years:** divisible by 4, except century years, which must be divisible by 400. So 2000 was a leap year; 1900 and 2100 are not.

**Months:** 31-day months give 3 odd days; 30-day months give 2; February gives 0 (or 1 in a leap year).

### Finding the day of a date

1. Count odd days from a known reference date to the target date.
2. Add the odd days to the known day.

**Same calendar.** Two years have the same calendar if they are of the same type (both leap or both ordinary) and the total odd days between them is a multiple of 7. An ordinary year repeats after 6 or 11 years in most cases; a leap year usually repeats after 28 years.

### Worked examples

**Basic.** Find the angle between the hands at 5:20.
|30 × 5 − 5.5 × 20| = |150 − 110| = 40°.

**Standard.** At what time between 7 and 8 o'clock are the hands together?
60 × 7 ÷ 11 = 38 2/11 minutes past 7.

**Standard.** If 9 March 2026 is a Monday, what day is 9 August 2026?
Days from 9 March to 9 August: March 22 (10–31), April 30, May 31, June 30, July 31, August 9 = 153 days. 153 = 21 weeks + 6 days. Monday + 6 = Sunday.

**Advanced.** A clock is set right at 8 a.m. on Monday. It loses 12 minutes in every 24 hours. What is the true time when it shows 8 p.m. on Thursday?
From 8 a.m. Monday to 8 p.m. Thursday is 3½ days = 84 hours on the faulty clock. The clock shows 23 hours 48 minutes for every 24 true hours, a ratio of 1428/1440. True time elapsed = 84 × 1440 ÷ 1428 = 84.706 hours ≈ 84 hours 42.35 minutes. So the true time is about 8:42 p.m.

### Common traps

- Forgetting that the hour hand moves between hours (at 3:30 it is halfway between 3 and 4).
- Treating every century year as a leap year.
- Counting the starting date as a day when finding odd days between two dates.
