## Reasoning: Model Problems from Recent Papers, Explained

!!! example "1. Coding by position"
    If DELHI is coded as 73541 and CALCUTTA as 82589662, how is CALICUT coded?

    **Solution.** From DELHI: D7 E3 L5 H4 I1. From CALCUTTA: C8 A2 L5 U9 T6. CALICUT = C8 A2 L5 I1 C8 U9 T6 → **8251896**.

!!! example "2. Ranking with interchange"
    In a row, A is 10th from the left and B is 15th from the right. When they swap places, A becomes 20th from the left. How many people are in the row?

    **Solution.** After the swap, A is in B's old place, which is 20th from the left and 15th from the right. Total = 20 + 15 − 1 = **34**.

!!! example "3. Blood relation puzzle"
    A + B means A is the mother of B; A × B means A is the husband of B; A − B means A is the brother of B. What does P × Q + R − S mean for P and S?

    **Solution.** P is the husband of Q; Q is the mother of R; R is the brother of S. So S is Q's child and P is S's **father**.

!!! example "4. Direction with turns"
    Facing east, Mohan turns 90° clockwise, then 180° anticlockwise, then 45° clockwise. Which direction does he face now?

    **Solution.** East → (90° clockwise) South → (180° anticlockwise) North → (45° clockwise) **North-east**.

!!! example "5. Syllogism with 'only a few'"
    Statements: Only a few pens are blue. All blue things are bright.
    Conclusions: I. Some pens are bright. II. All pens are blue.

    **Solution.** "Only a few pens are blue" means some pens are blue and some are not. Those blue pens are bright, so I follows. II contradicts "only a few". **Only I follows.**

!!! example "6. Calendar"
    What day of the week was 15 August 1947?

    **Solution.** Odd days up to 1946: 1600 years → 0; 300 years → 1; 46 years with 11 leap years → 46 + 11 = 57 → 1. Total 2. In 1947: Jan 3, Feb 0, Mar 3, Apr 2, May 3, Jun 2, Jul 3, Aug 15 → 1. Sum = 2 + 3 + 0 + 3 + 2 + 3 + 2 + 3 + 1 = 19 → 5 odd days. **Friday**.

!!! example "7. Missing number in a grid"
    Rows: (4, 5, 41), (6, 2, 40), (3, 7, ?).

    **Solution.** 4² + 5² = 41; 6² + 2² = 40; so 3² + 7² = **58**.

!!! example "8. Floor puzzle (seven floors)"
    Seven people J, K, L, M, N, O, P live on floors 1 to 7 (1 = lowest), one each. M lives on an odd floor above floor 4. Exactly two people live between M and K. L lives just above K. N lives on floor 1. O lives below P but above J. P lives on an even floor. Who lives on floor 2?

    **Solution.** M is on 5 or 7. **Case M = 7:** K = 4, L = 5. Floors 2, 3, 6 remain for J < O < P, so J = 2, O = 3, P = 6 (even ✓). **Case M = 5:** K = 2, L = 3. Floors 4, 6, 7 remain, giving J = 4, O = 6, P = 7, but P must be on an even floor ✗. Only the first case works: floor 2 is **J**.

!!! tip "Lesson from Example 8"
    In puzzles, test every case. A case is rejected only when it breaks a clue; if two cases survive, look for a clue you have not used yet.

!!! example "9. Statement and course of action"
    Statement: Many passengers miss trains because platform numbers are announced late.
    Courses of action: I. Display platform numbers on screens at least 30 minutes in advance. II. Ban passengers from entering platforms early.

    **Solution.** I solves the problem directly. II is impractical and does not address late announcements. **Only I follows.**

!!! example "10. Dice"
    Two positions of a die show (top 1, front 2, right 3) and (top 1, front 4, right 2). Which number is opposite 3?

    **Solution.** Face 1 is on top in both views, so look at the four side faces around it. In both views, going from the front face to the right face is the same turning direction. View 1 gives 2 → 3 and view 2 gives 4 → 2, so the side faces in order are 4, 2, 3 and one more. Faces two steps apart are opposite each other, so 3 is opposite **4**.
