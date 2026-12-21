# Programming in C

This paper (often called Programming for Problem Solving in the first year of B.Tech) teaches you to turn a problem into an algorithm and then into a working C program. The notes follow the five units most engineering colleges share: problem solving and C basics, control statements, arrays and strings, functions and pointers, and structures, files and dynamic memory. Every unit has short notes with tested programs, five exam questions with model answers (2, 5 and 10 marks), and a six-question quiz. All programs here were compiled with `gcc -Wall` and the outputs shown are what they actually print.

## Unit 1: Introduction to Problem Solving and C Basics

### From problem to program

A computer cannot guess what we want; we must give it exact steps. Programming therefore starts on paper.

- **Algorithm:** a finite, ordered set of clear steps that solves a problem. A good algorithm has input, output, definiteness (each step is unambiguous), finiteness (it stops) and effectiveness (each step can actually be carried out).
- **Flowchart:** a diagram of an algorithm drawn with standard symbols connected by arrows.
- **Pseudocode:** an algorithm written in structured English, close to program form but without strict syntax.

| Flowchart symbol | Shape | Used for |
|---|---|---|
| Terminal | Oval | Start and Stop |
| Input/Output | Parallelogram | Read or print data |
| Process | Rectangle | Calculation or assignment |
| Decision | Diamond | A yes/no condition |
| Flow line | Arrow | Direction of flow |
| Connector | Small circle | Joining parts of a chart |

**Example:** Write an algorithm and describe the flowchart to convert a temperature from Celsius to Fahrenheit.

**Solution:** Algorithm: Step 1 Start. Step 2 Read C. Step 3 Compute F = C × 9/5 + 32. Step 4 Print F. Step 5 Stop. The flowchart is a straight sequence: an oval "Start", a parallelogram "Read C", a rectangle "F = C × 9/5 + 32", a parallelogram "Print F" and an oval "Stop", joined top to bottom by arrows. For C = 37, F = 37 × 1.8 + 32 = 98.6.

```c
#include <stdio.h>

int main(void)
{
    float c, f;

    printf("Enter temperature in Celsius: ");
    scanf("%f", &c);
    f = c * 9 / 5 + 32;
    printf("%.2f C = %.2f F\n", c, f);
    return 0;
}
```

Sample run:

```
Enter temperature in Celsius: 37
37.00 C = 98.60 F
```

### Structure of a C program

C was developed by Dennis Ritchie at Bell Laboratories in the early 1970s. A C program has these sections:

1. **Documentation** – comments such as `/* ... */` that explain the program.
2. **Preprocessor directives** – lines starting with `#`, for example `#include <stdio.h>` (header for input/output functions) and `#define PI 3.14159`.
3. **Global declarations** – variables and function prototypes used by the whole program.
4. **main() function** – execution always begins here. It has a declaration part and an executable part.
5. **User-defined functions** – other functions called from `main()`.

The source file (`prog.c`) is preprocessed, compiled, assembled and linked into an executable. With gcc: `gcc -Wall prog.c -o prog`, then run `./prog`.

### Tokens, variables and data types

The smallest units of a program are **tokens**: keywords (`int`, `if`, `return`; ANSI C89 has 32), identifiers, constants, string literals, operators and special symbols. An **identifier** may contain letters, digits and underscore, must not start with a digit and must not be a keyword. C is case-sensitive, so `total` and `Total` differ.

| Type | Typical size (gcc, 64-bit) | Format specifier | Example |
|---|---|---|---|
| char | 1 byte | %c | 'A' |
| int | 4 bytes | %d | 250 |
| float | 4 bytes (about 6–7 significant digits) | %f | 3.14 |
| double | 8 bytes (about 15–16 significant digits) | %lf in scanf, %f or %lf in printf | 2.718281828 |

Sizes depend on the compiler, which is why the `sizeof` operator exists. A 4-byte `int` holds −2,147,483,648 to 2,147,483,647. Qualifiers `short`, `long`, `signed` and `unsigned` change the range.

### Operators

- **Arithmetic:** `+ - * / %`. Integer division drops the fraction: `17 / 5` is 3 and `17 % 5` is 2, but `17.0 / 5` is 3.4.
- **Relational:** `< <= > >= == !=` give 1 (true) or 0 (false).
- **Logical:** `&&` (AND), `||` (OR), `!` (NOT).
- **Assignment:** `=`, and shorthand `+= -= *= /= %=`.
- **Increment/decrement:** `x++` uses the old value then adds 1; `++x` adds 1 first.
- **Conditional:** `condition ? a : b`.
- **Bitwise:** `& | ^ ~ << >>`.
- **Special:** `sizeof`, comma, `&` (address of), `*` (value at address).

Precedence decides which operator acts first: `2 + 3 * 4` is 14 because `*` is higher than `+`. Use brackets when in doubt.

### Input and output

`printf()` prints formatted output and `scanf()` reads formatted input; both are declared in `stdio.h`. `scanf` needs the address of each variable, hence `&a`. Useful escape sequences are `\n` (new line), `\t` (tab), `\\` (backslash) and `\"` (double quote). Character functions `getchar()` and `putchar()` read and write one character.

**Key points to remember**

- Plan with an algorithm or flowchart before coding; the diamond is the decision symbol.
- Every C program must have exactly one `main()`, where execution begins.
- Identifiers cannot start with a digit or be keywords; C is case-sensitive.
- Integer division truncates; `%` works only on integers.
- `x++` and `++x` differ only when the value is used in the same expression.
- `scanf` needs `&` before ordinary variables; use `%lf` to read a `double`.

### Exam questions

#### Q1 (2 marks): Define an algorithm. List any two of its characteristics.
An algorithm is a finite, ordered sequence of well-defined steps that takes some input and produces the required output to solve a problem. Two characteristics are finiteness (it must end after a limited number of steps) and definiteness (every step must be clear and unambiguous). It must also be effective, meaning each step can actually be performed.

#### Q2 (2 marks): What will `printf("%d %d", 17 / 5, 17 % 5);` print? Justify.
It prints `3 2`. Both operands are integers, so `/` performs integer division and discards the fraction (17 ÷ 5 = 3.4 becomes 3). The `%` operator gives the remainder of the division, which is 17 − 5 × 3 = 2.

#### Q3 (5 marks): Explain the structure of a C program with a suitable example.
**Sections of a C program**

1. **Documentation section:** comments that state the purpose, author and date. The compiler ignores them.
2. **Link/preprocessor section:** `#include` directives bring in header files; `#define` creates symbolic constants.
3. **Global declaration section:** variables and function prototypes visible to all functions.
4. **main() function:** compulsory; execution starts here. It contains declarations followed by executable statements, enclosed in braces.
5. **Subprogram section:** user-defined functions.

**Example:**

```c
/* Program to find the sum and average of two numbers */
#include <stdio.h>          /* preprocessor directive: header for printf, scanf */

int main(void)              /* every C program starts executing at main() */
{
    int a, b, sum;          /* declaration section */
    float avg;

    printf("Enter two integers: ");
    scanf("%d %d", &a, &b); /* & gives the address of the variable */

    sum = a + b;            /* executable statements */
    avg = sum / 2.0f;

    printf("Sum = %d\n", sum);
    printf("Average = %.2f\n", avg);
    return 0;               /* 0 tells the operating system: success */
}
```

Sample run:

```
Enter two integers: 12 7
Sum = 19
Average = 9.50
```

Here the comment is the documentation, `#include` is the link section, and `main()` holds declarations and statements. Dividing by `2.0f` instead of 2 avoids integer division, so the average keeps its decimal part.

#### Q4 (5 marks): Write an algorithm, describe the flowchart and write a C program to find the largest of three numbers.
**Algorithm**

1. Start.
2. Read a, b, c.
3. Set big = a.
4. If b > big, set big = b.
5. If c > big, set big = c.
6. Print big.
7. Stop.

**Flowchart (in words):** Oval "Start" → parallelogram "Read a, b, c" → rectangle "big = a" → diamond "b > big?"; the Yes arrow goes to rectangle "big = b" and both paths rejoin → diamond "c > big?"; Yes leads to rectangle "big = c" and the paths rejoin → parallelogram "Print big" → oval "Stop".

**Program**

```c
#include <stdio.h>

int main(void)
{
    int a, b, c, big;

    printf("Enter three numbers: ");
    scanf("%d %d %d", &a, &b, &c);

    big = a;
    if (b > big)
        big = b;
    if (c > big)
        big = c;

    printf("Largest = %d\n", big);
    return 0;
}
```

Sample run:

```
Enter three numbers: 45 82 67
Largest = 82
```

The method needs only two comparisons and works even when two numbers are equal.

#### Q5 (10 marks): Explain the different types of operators in C with examples. Discuss precedence and associativity and write a program to demonstrate them.
**Introduction:** An operator is a symbol that tells the compiler to perform a specific operation on operands. C has a rich set of operators, grouped as follows.

**1. Arithmetic operators:** `+`, `-`, `*`, `/`, `%`. With integers, `/` truncates (17 / 5 = 3) and `%` gives the remainder (17 % 5 = 2). If either operand is real, the result is real (17.0 / 5 = 3.4).

**2. Relational operators:** `<`, `<=`, `>`, `>=`, `==`, `!=`. They compare values and return 1 for true and 0 for false. Note that `==` tests equality while `=` assigns.

**3. Logical operators:** `&&` is true only if both conditions are true, `||` is true if at least one is true, and `!` reverses the result. They use short-circuit evaluation: in `a && b`, `b` is not evaluated if `a` is false.

**4. Assignment operators:** `=` and compound forms `+=`, `-=`, `*=`, `/=`, `%=`; `x += 5` means `x = x + 5`.

**5. Increment and decrement:** `++` and `--`. In `y = x++`, y gets the old value; in `z = ++x`, x is increased first.

**6. Conditional (ternary) operator:** `exp1 ? exp2 : exp3` gives exp2 if exp1 is true, otherwise exp3.

**7. Bitwise operators:** `&`, `|`, `^`, `~`, `<<`, `>>` work on individual bits. With a = 12 (1100) and b = 10 (1010): a & b = 8 (1000), a ^ b = 6 (0110), a << 1 = 24.

**8. Special operators:** `sizeof` (size in bytes), comma, `&` (address), `*` (indirection), `.` and `->` (member access).

**Precedence and associativity**

| Level (high to low) | Operators | Associativity |
|---|---|---|
| 1 | () [] -> . postfix ++ -- | Left to right |
| 2 | unary ! ~ ++ -- + - * & sizeof (type) | Right to left |
| 3 | * / % | Left to right |
| 4 | + - | Left to right |
| 5 | << >> | Left to right |
| 6 | < <= > >= | Left to right |
| 7 | == != | Left to right |
| 8 | & then ^ then bitwise OR | Left to right |
| 9 | && then logical OR | Left to right |
| 10 | ?: | Right to left |
| 11 | = += -= etc. | Right to left |
| 12 | , | Left to right |

Precedence decides which operator is applied first; associativity decides the order when operators of the same level appear together. For example, `2 + 3 * 4` = 14, and `a = b = 5` assigns right to left.

**Program**

```c
#include <stdio.h>

int main(void)
{
    int a = 17, b = 5;
    int x = 5, y, z;

    printf("a / b = %d\n", a / b);
    printf("a %% b = %d\n", a % b);
    printf("17.0 / 5 = %.1f\n", 17.0 / 5);
    printf("2 + 3 * 4 = %d\n", 2 + 3 * 4);
    printf("(a > b) && (b > 10) = %d\n", (a > b) && (b > 10));
    printf("larger = %d\n", a > b ? a : b);

    y = x++;        /* y gets 5, then x becomes 6 */
    z = ++x;        /* x becomes 7, then z gets 7 */
    printf("x = %d, y = %d, z = %d\n", x, y, z);
    return 0;
}
```

Output:

```
a / b = 3
a % b = 2
17.0 / 5 = 3.4
2 + 3 * 4 = 14
(a > b) && (b > 10) = 0
larger = 17
x = 7, y = 5, z = 7
```

`%%` is needed inside `printf` to print a single `%` sign.

**Conclusion:** Knowing each operator, and the order in which C applies them, prevents logical errors. Brackets make complex expressions clear and safe.

### Quiz

Q: What does `printf("%d", 7 / 2 * 2);` print?
A) 7
B) 6
C) 7.0
D) 8
ANS: B
EXP: 7 / 2 is integer division giving 3, and 3 * 2 is 6.

Q: Which of the following is NOT a valid identifier in C?
A) total_2
B) _total
C) Total
D) 2total
ANS: D
EXP: An identifier cannot begin with a digit.

Q: Which flowchart symbol is used for a decision?
A) Diamond
B) Rectangle
C) Parallelogram
D) Oval
ANS: A
EXP: A diamond holds a yes/no condition with two outgoing paths.

Q: After `int a = 5, b; b = a++ * 2;` what are the values of a and b?
A) 5 and 10
B) 6 and 12
C) 6 and 10
D) 5 and 12
ANS: C
EXP: Post-increment uses the old value 5 in the multiplication (b = 10), then a becomes 6.

Q: Which format specifier reads a double value with scanf?
A) %d
B) %f
C) %c
D) %lf
ANS: D
EXP: scanf needs %lf for double; %f is for float.

Q: What does `printf("%d", 12 & 10);` print?
A) 14
B) 6
C) 8
D) 22
ANS: C
EXP: 1100 AND 1010 is 1000 in binary, which is 8.

## Unit 2: Control Statements

### Why control statements?

Statements normally run one after another (sequential flow). **Control statements** change this order so that a program can choose between actions (selection), repeat actions (iteration) or jump out of a block (jump statements).

| Category | Statements |
|---|---|
| Selection (decision making) | if, if-else, nested if, else-if ladder, switch |
| Iteration (loops) | while, do-while, for |
| Jump | break, continue, goto, return |

### The if family

- **Simple if:** `if (condition) statement;` runs the statement only when the condition is true (non-zero).
- **if-else:** chooses one of two blocks.
- **Nested if:** an if inside another if.
- **else-if ladder:** tests several conditions in order and runs the first block whose condition is true.

**Example:** Write a program to check whether a year is a leap year.

**Solution:** A year is a leap year if it is divisible by 4 but not by 100, or if it is divisible by 400. So 2024 is a leap year, 1900 is not (divisible by 100 but not 400), and 2000 is.

```c
#include <stdio.h>

int main(void)
{
    int year;

    printf("Enter a year: ");
    scanf("%d", &year);

    if ((year % 4 == 0 && year % 100 != 0) || year % 400 == 0)
        printf("%d is a leap year\n", year);
    else
        printf("%d is not a leap year\n", year);
    return 0;
}
```

Sample runs:

```
Enter a year: 2024
2024 is a leap year
Enter a year: 1900
1900 is not a leap year
```

An else-if ladder suits grading. With marks = 82, the program below skips the first two tests and prints "Grade A".

```c
if (marks < 0 || marks > 100)
    printf("Invalid marks\n");
else if (marks >= 90)
    printf("Grade O\n");
else if (marks >= 75)
    printf("Grade A\n");
else if (marks >= 60)
    printf("Grade B\n");
else if (marks >= 40)
    printf("Grade C\n");
else
    printf("Fail\n");
```

A common mistake is writing `if (x = 5)`, which assigns 5 and is always true; the comparison is `if (x == 5)`.

### The switch statement

`switch` compares one integer or character expression with constant `case` labels. Control jumps to the matching case and continues until a `break`. Without `break`, execution "falls through" into the next case. The optional `default` runs when no case matches. Case labels must be constant integer expressions (such as `3`, `'+'` or `'A' + 1`); a float like `2.5` or a variable is not allowed, and two labels cannot have the same value.

### Loops

| Loop | Type | Condition checked | Runs at least once? |
|---|---|---|---|
| while | Entry-controlled | Before each iteration | No |
| for | Entry-controlled | Before each iteration | No |
| do-while | Exit-controlled | After each iteration | Yes |

Every loop needs an initialisation, a condition and an update; forgetting the update gives an infinite loop.

```c
for (initialisation; condition; update)
    statement;
```

The program below shows the difference between `while` and `do-while`. The condition `i < 5` is false from the start, so the while body never runs but the do-while body runs once.

```c
#include <stdio.h>

int main(void)
{
    int i = 10;

    while (i < 5) {
        printf("while: %d\n", i);
        i++;
    }

    i = 10;
    do {
        printf("do-while: %d\n", i);
        i++;
    } while (i < 5);
    return 0;
}
```

Output:

```
do-while: 10
```

**Nested loops** place one loop inside another. The outer loop below controls rows and the inner loop prints stars, giving a right-angled triangle:

```c
for (i = 1; i <= 4; i++) {
    for (j = 1; j <= i; j++)
        printf("* ");
    printf("\n");
}
```

Output:

```
*
* *
* * *
* * * *
```

### break and continue

- **break** ends the nearest loop or switch immediately.
- **continue** skips the rest of the current iteration and moves to the next one (in a `for` loop, the update runs next).

```c
#include <stdio.h>

int main(void)
{
    int i;

    for (i = 1; i <= 10; i++) {
        if (i % 3 == 0)
            continue;   /* skip multiples of 3 */
        if (i > 8)
            break;      /* leave the loop completely */
        printf("%d ", i);
    }
    printf("\n");
    return 0;
}
```

Output:

```
1 2 4 5 7 8
```

3, 6 and 9 are skipped by `continue`; at i = 10 the `break` ends the loop. `goto` jumps to a label but makes programs hard to follow, so it is rarely used.

**Key points to remember**

- Any non-zero value is true in C; zero is false.
- Use `==` for comparison inside conditions, not `=`.
- In `switch`, forget `break` and control falls through to the next case.
- Case labels must be integer or character constants and must be unique.
- `while` and `for` are entry-controlled; `do-while` is exit-controlled and runs at least once.
- `break` leaves the loop; `continue` only skips to the next iteration.

### Exam questions

#### Q1 (2 marks): Differentiate between while and do-while loops.
The `while` loop is entry-controlled: the condition is tested before the body, so the body may not run at all. The `do-while` loop is exit-controlled: the body runs first and the condition is tested afterwards, so it executes at least once. Also, `do-while` ends with a semicolon after `while (condition)`.

#### Q2 (2 marks): What is the role of break in a switch statement?
`break` ends the switch as soon as the statements of the matching case have run. Without it, control falls through and executes the statements of all the following cases too. For example, if case 2 has no break, the statements of case 3 also run when the value is 2.

#### Q3 (5 marks): Write a C program to find the sum of digits and the reverse of a number, and check whether it is a palindrome.
**Logic:** `n % 10` gives the last digit and `n / 10` removes it. Repeat until the number becomes 0, adding each digit to `sum` and building the reverse with `rev = rev * 10 + digit`. If the reverse equals the original, the number is a palindrome.

```c
#include <stdio.h>

int main(void)
{
    int n, temp, digit, sum = 0, rev = 0;

    printf("Enter a positive integer: ");
    scanf("%d", &n);

    temp = n;
    while (temp > 0) {
        digit = temp % 10;      /* last digit */
        sum = sum + digit;
        rev = rev * 10 + digit;
        temp = temp / 10;       /* drop the last digit */
    }

    printf("Sum of digits = %d\n", sum);
    printf("Reverse = %d\n", rev);
    if (rev == n)
        printf("%d is a palindrome\n", n);
    else
        printf("%d is not a palindrome\n", n);
    return 0;
}
```

**Trace for 4721:** digits taken are 1, 2, 7, 4; sum = 1 + 2 + 7 + 4 = 14; rev goes 1, 12, 127, 1274.

```
Enter a positive integer: 4721
Sum of digits = 14
Reverse = 1274
4721 is not a palindrome
```

For input 1221 the output is sum 6, reverse 1221, and "1221 is a palindrome". A copy `temp` is used so that the original `n` is kept for the comparison.

#### Q4 (5 marks): Explain the switch statement with its syntax and rules. Write a menu-driven calculator using switch.
**Syntax**

```c
switch (expression) {
case constant1:
    statements;
    break;
case constant2:
    statements;
    break;
default:
    statements;
}
```

**Rules:** the expression must give an integer or character value; case labels must be unique constants; `break` stops fall-through; `default` is optional and may appear anywhere but is usually last.

**Program**

```c
#include <stdio.h>

int main(void)
{
    double a, b;
    char op;

    printf("Enter expression (e.g. 8 * 5): ");
    scanf("%lf %c %lf", &a, &op, &b);

    switch (op) {
    case '+':
        printf("Result = %.2f\n", a + b);
        break;
    case '-':
        printf("Result = %.2f\n", a - b);
        break;
    case '*':
        printf("Result = %.2f\n", a * b);
        break;
    case '/':
        if (b != 0)
            printf("Result = %.2f\n", a / b);
        else
            printf("Error: division by zero\n");
        break;
    default:
        printf("Invalid operator\n");
    }
    return 0;
}
```

Sample runs:

```
Enter expression (e.g. 8 * 5): 8 * 5
Result = 40.00
Enter expression (e.g. 8 * 5): 9 / 0
Error: division by zero
```

switch is cleaner than a long else-if ladder when one variable is compared with many fixed values.

#### Q5 (10 marks): Explain the three loop statements of C with syntax and examples. Compare them and write a program that uses all three.
**Introduction:** A loop repeats a block of statements while a condition is true. Every loop has three parts: initialisation of a control variable, a test condition and an update. C provides `while`, `for` and `do-while`.

**1. while loop (entry-controlled)**

```c
initialisation;
while (condition) {
    body;
    update;
}
```

The condition is checked first; if it is false at the start, the body never runs. It suits cases where the number of repetitions is not known in advance, such as reading digits of a number.

**2. for loop (entry-controlled)**

```c
for (initialisation; condition; update) {
    body;
}
```

All three parts are written in one line, which makes it ideal for counting loops. Order of execution: initialisation once, then condition → body → update, repeated until the condition is false. Any part may be left empty; `for (;;)` is an infinite loop.

**3. do-while loop (exit-controlled)**

```c
do {
    body;
} while (condition);
```

The body runs first and the condition is checked afterwards, so it runs at least once. It suits menus, where the menu must be shown before the user chooses to exit.

**Comparison**

| Point | while | for | do-while |
|---|---|---|---|
| Control | Entry | Entry | Exit |
| Minimum runs | 0 | 0 | 1 |
| Parts written | Separately | Together in one line | Separately |
| Semicolon after condition | No | No | Yes |
| Best for | Unknown count | Known count | Menus, input validation |

**Program using all three loops**

```c
#include <stdio.h>

int main(void)
{
    int n, i, sum = 0, choice;
    unsigned long long fact = 1;

    /* 1. while loop: sum of first n natural numbers */
    printf("Enter n: ");
    scanf("%d", &n);
    i = 1;
    while (i <= n) {
        sum += i;
        i++;
    }
    printf("Sum of 1 to %d = %d\n", n, sum);

    /* 2. for loop: factorial of n */
    for (i = 1; i <= n; i++)
        fact *= i;
    printf("%d! = %llu\n", n, fact);

    /* 3. do-while loop: menu shown at least once */
    do {
        printf("1. Square  2. Cube  0. Exit\nChoice: ");
        scanf("%d", &choice);
        if (choice == 1)
            printf("Square = %d\n", n * n);
        else if (choice == 2)
            printf("Cube = %d\n", n * n * n);
    } while (choice != 0);
    return 0;
}
```

**Sample run** (inputs 5, then choices 1, 2 and 0):

```
Enter n: 5
Sum of 1 to 5 = 15
5! = 120
1. Square  2. Cube  0. Exit
Choice: 1
Square = 25
1. Square  2. Cube  0. Exit
Choice: 2
Cube = 125
1. Square  2. Cube  0. Exit
Choice: 0
```

**Working:** the while loop adds 1 + 2 + 3 + 4 + 5 = 15; the for loop multiplies 1 × 2 × 3 × 4 × 5 = 120 (an `unsigned long long` is used because factorials grow very fast); the do-while loop displays the menu until 0 is entered.

**Conclusion:** All three loops can solve the same problems, but choosing the right one makes a program clearer: `for` for counting, `while` for an unknown number of repetitions, and `do-while` when the body must run at least once.

### Quiz

Q: What is printed by `for (i = 0; i < 10; i += 3) printf("%d ", i);`?
A) 0 3 6 9
B) 0 3 6
C) 3 6 9
D) 0 3 6 9 12
ANS: A
EXP: i takes 0, 3, 6, 9; at 12 the condition i < 10 fails.

Q: With `int n = 2;`, what does `switch (n) { case 1: printf("A"); case 2: printf("B"); case 3: printf("C"); break; default: printf("D"); }` print?
A) B
B) BC
C) BCD
D) ABC
ANS: B
EXP: Control enters at case 2, falls through to case 3 because there is no break, and stops at the break after C.

Q: Which loop executes its body at least once even if the condition is false?
A) for
B) while
C) do-while
D) None of these
ANS: C
EXP: do-while tests the condition after the body, so the body always runs once.

Q: How many times does `count++` run in `for (i = 1; i <= 3; i++) for (j = 1; j <= 4; j++) count++;`?
A) 7
B) 3
C) 4
D) 12
ANS: D
EXP: The inner loop runs 4 times for each of the 3 outer iterations, so 3 × 4 = 12.

Q: Which of these cannot be used as a case label in a switch?
A) 'A'
B) 10
C) 2.5
D) 'A' + 1
ANS: C
EXP: Case labels must be integer constant expressions; 2.5 is a floating-point constant.

Q: What is printed by `int i = 0; while (i < 5) i++; printf("%d", i);`?
A) 4
B) 5
C) 6
D) 0
ANS: B
EXP: The loop stops when i becomes 5, the first value for which i < 5 is false.

## Unit 3: Arrays and Strings

### What is an array?

An **array** is a collection of elements of the same data type stored in consecutive memory locations under one name. Each element is reached by an **index** (subscript) that starts at 0. Instead of 50 separate variables for 50 students' marks, one array `int marks[50];` is enough.

```c
int marks[5] = {78, 92, 65, 88, 71};
```

| Element | marks[0] | marks[1] | marks[2] | marks[3] | marks[4] |
|---|---|---|---|---|---|
| Value | 78 | 92 | 65 | 88 | 71 |

- The size must be a positive integer constant in a normal declaration (C99 also allows variable-length arrays, but many syllabi do not use them).
- If an `int` takes 4 bytes, `int marks[5]` occupies 5 × 4 = 20 bytes.
- In a partial initialisation such as `int a[5] = {1, 2};`, the remaining elements become 0.
- C does no bounds checking: using `marks[5]` here is an error that the compiler may not catch.

**Example:** Find the total, average, highest and lowest of five marks.

**Solution:**

```c
#include <stdio.h>

int main(void)
{
    int marks[5] = {78, 92, 65, 88, 71};
    int i, sum = 0, max, min;

    max = min = marks[0];
    for (i = 0; i < 5; i++) {
        sum += marks[i];
        if (marks[i] > max)
            max = marks[i];
        if (marks[i] < min)
            min = marks[i];
    }

    printf("Total = %d\n", sum);
    printf("Average = %.2f\n", sum / 5.0);
    printf("Highest = %d, Lowest = %d\n", max, min);
    return 0;
}
```

Output:

```
Total = 394
Average = 78.80
Highest = 92, Lowest = 65
```

Check: 78 + 92 + 65 + 88 + 71 = 394 and 394 ÷ 5 = 78.8.

### Searching and sorting

- **Linear search** checks each element in turn until the key is found or the array ends. It works on unsorted data and needs up to n comparisons.
- **Binary search** works only on a sorted array; it compares the key with the middle element and halves the search range each time, needing about log₂ n comparisons.
- **Bubble sort** compares neighbouring elements and swaps them if they are in the wrong order. After each pass the largest remaining element "bubbles" to the end, so n − 1 passes are enough.

### Two-dimensional arrays

A 2-D array stores a table in rows and columns: `int m[3][4];` has 3 × 4 = 12 elements, stored row by row (row-major order). Element `m[i][j]` is in row i, column j. Two nested loops process it.

**Example:** Multiply a 2 × 3 matrix A by a 3 × 2 matrix B.

**Solution:** Multiplication is possible because the columns of A (3) equal the rows of B (3); the product is 2 × 2. Each element is c[i][j] = Σ a[i][k] × b[k][j] for k = 0 to 2. With A = [1 2 3; 4 5 6] and B = [7 8; 9 10; 11 12]: c[0][0] = 1×7 + 2×9 + 3×11 = 58, c[0][1] = 1×8 + 2×10 + 3×12 = 64, c[1][0] = 4×7 + 5×9 + 6×11 = 139, c[1][1] = 4×8 + 5×10 + 6×12 = 154.

```c
#include <stdio.h>

int main(void)
{
    int a[2][3] = {{1, 2, 3}, {4, 5, 6}};
    int b[3][2] = {{7, 8}, {9, 10}, {11, 12}};
    int c[2][2];
    int i, j, k;

    for (i = 0; i < 2; i++) {
        for (j = 0; j < 2; j++) {
            c[i][j] = 0;
            for (k = 0; k < 3; k++)
                c[i][j] += a[i][k] * b[k][j];
        }
    }

    printf("Product matrix:\n");
    for (i = 0; i < 2; i++) {
        for (j = 0; j < 2; j++)
            printf("%5d", c[i][j]);
        printf("\n");
    }
    return 0;
}
```

Output:

```
Product matrix:
   58   64
  139  154
```

### Strings

A **string** in C is an array of characters ending with the null character `'\0'`. The declaration `char city[] = "INDIA";` stores the five letters plus `'\0'`, so it occupies 6 bytes. The null character is how every string function knows where the string ends.

- Read a single word with `scanf("%49s", s)` (no `&`, because an array name is already an address; the width 49 prevents overflow of a 50-byte array).
- Read a whole line, spaces included, with `fgets(s, sizeof s, stdin)`. Never use `gets()`; it was removed from the C standard (C11) because it cannot limit input length.
- Print with `printf("%s", s)` or `puts(s)`.

| Function (string.h) | Purpose | Example result |
|---|---|---|
| strlen(s) | Length, not counting '\0' | strlen("Good Morning") is 12 |
| strcpy(d, s) | Copies s into d | d becomes "Good" |
| strcat(d, s) | Joins s to the end of d | "Good " + "Morning" |
| strcmp(s1, s2) | Compares; 0 if equal, negative if s1 comes first, positive otherwise | strcmp("Good", "Morning") is negative |
| strrev(s) | Reverses a string (non-standard; not available with gcc on Linux) | – |

The destination array must be large enough for `strcpy` and `strcat`; otherwise memory beyond the array is overwritten.

**Key points to remember**

- Array indices run from 0 to size − 1; C does not check bounds.
- Elements not given in an initialiser list become 0.
- A 2-D array `int m[r][c]` has r × c elements stored row by row.
- Matrix product A (m × n) × B (n × p) is possible only when the inner sizes match; the result is m × p.
- A string ends with `'\0'`, so `char s[] = "hello"` needs 6 bytes while `strlen(s)` is 5.
- Use `fgets` to read lines; `gets` is unsafe and no longer part of standard C.

### Exam questions

#### Q1 (2 marks): How is a one-dimensional array declared and initialised in C? Give an example.
An array is declared as `data_type name[size];`, for example `int a[5];`, which reserves five consecutive integers. It can be initialised at declaration with a list in braces, such as `int a[5] = {10, 20, 30, 40, 50};`, where `a[0]` is 10 and `a[4]` is 50. If fewer values are given, the remaining elements are set to 0.

#### Q2 (2 marks): Why does `char s[] = "INDIA";` occupy 6 bytes?
A string constant is stored with a terminating null character `'\0'` after its last character. "INDIA" has five characters, and the compiler adds `'\0'`, so the array needs 5 + 1 = 6 bytes. String functions such as `strlen` and `printf("%s")` use this null character to find the end of the string.

#### Q3 (5 marks): Write a C program to search for an element in an array using linear search. Explain its working.
**Working:** Linear search compares the key with each element from the first to the last. When a match is found, its position is reported and the loop stops with `break`. If the loop ends without a match, the key is not present. In the worst case n comparisons are needed, so its time complexity is O(n). It works on unsorted arrays.

```c
#include <stdio.h>

int main(void)
{
    int a[8] = {34, 7, 23, 88, 15, 42, 9, 61};
    int n = 8, key, i, pos = -1;

    printf("Enter number to search: ");
    scanf("%d", &key);

    for (i = 0; i < n; i++) {
        if (a[i] == key) {
            pos = i;
            break;
        }
    }

    if (pos != -1)
        printf("%d found at position %d (index %d)\n", key, pos + 1, pos);
    else
        printf("%d not found\n", key);
    return 0;
}
```

Sample runs:

```
Enter number to search: 88
88 found at position 4 (index 3)
Enter number to search: 50
50 not found
```

`pos` starts at −1, a value that can never be a valid index, so it works as a "not found" flag.

#### Q4 (5 marks): Explain any four string handling functions with examples.
The functions are declared in `string.h`.

1. **strlen(s):** returns the number of characters before `'\0'`. `strlen("Good Morning")` is 12 (the space counts).
2. **strcpy(dest, src):** copies `src`, including `'\0'`, into `dest`. Arrays cannot be assigned with `=`, so `strcpy` is used.
3. **strcat(dest, src):** appends `src` to the end of `dest`; `dest` must have room for both.
4. **strcmp(s1, s2):** compares character by character using character codes. It returns 0 if the strings are equal, a negative value if `s1` comes first and a positive value if `s2` comes first.

```c
#include <stdio.h>
#include <string.h>

int main(void)
{
    char a[30] = "Good", b[] = "Morning", c[30];

    strcpy(c, a);               /* c = "Good" */
    strcat(a, " ");
    strcat(a, b);               /* a = "Good Morning" */

    printf("a = %s\n", a);
    printf("c = %s\n", c);
    printf("Length of a = %zu\n", strlen(a));

    if (strcmp(c, b) < 0)
        printf("%s comes before %s\n", c, b);
    else
        printf("%s comes before %s\n", b, c);
    return 0;
}
```

Output:

```
a = Good Morning
c = Good
Length of a = 12
Good comes before Morning
```

`strlen` returns a value of type `size_t`, printed with `%zu`. 'G' (code 71) is less than 'M' (code 77), so `strcmp` returns a negative value.

#### Q5 (10 marks): Explain bubble sort with an algorithm. Trace it for the list 64, 25, 12, 22, 11 and write a C program.
**Introduction:** Sorting arranges data in ascending or descending order. Bubble sort is the simplest method: it repeatedly compares adjacent elements and swaps them if they are out of order. In each pass the largest unsorted element moves to its correct place at the end, like a bubble rising to the surface.

**Algorithm (ascending order, n elements)**

1. Start.
2. Repeat for pass i = 0 to n − 2:
3. Repeat for j = 0 to n − 2 − i:
4. If a[j] > a[j + 1], swap a[j] and a[j + 1].
5. End of inner and outer loops.
6. Print the sorted array.
7. Stop.

The inner loop shrinks by one each pass because the last i elements are already in place.

**Trace for 64, 25, 12, 22, 11 (n = 5, so 4 passes)**

| Pass | Swaps made | Array after the pass |
|---|---|---|
| 1 | 64↔25, 64↔12, 64↔22, 64↔11 | 25 12 22 11 64 |
| 2 | 25↔12, 25↔22, 25↔11 | 12 22 11 25 64 |
| 3 | 22↔11 (12 and 22 already in order) | 12 11 22 25 64 |
| 4 | 12↔11 | 11 12 22 25 64 |

**Program**

```c
#include <stdio.h>

int main(void)
{
    int a[5] = {64, 25, 12, 22, 11};
    int n = 5, i, j, k, temp;

    for (i = 0; i < n - 1; i++) {           /* n-1 passes */
        for (j = 0; j < n - 1 - i; j++) {   /* compare neighbours */
            if (a[j] > a[j + 1]) {
                temp = a[j];
                a[j] = a[j + 1];
                a[j + 1] = temp;
            }
        }
        printf("After pass %d: ", i + 1);
        for (k = 0; k < n; k++)
            printf("%d ", a[k]);
        printf("\n");
    }
    return 0;
}
```

Output:

```
After pass 1: 25 12 22 11 64
After pass 2: 12 22 11 25 64
After pass 3: 12 11 22 25 64
After pass 4: 11 12 22 25 64
```

**Analysis**

- Comparisons: (n − 1) + (n − 2) + … + 1 = n(n − 1)/2; for n = 5 that is 10.
- Time complexity: O(n²) in the worst and average cases.
- It needs only one extra variable (`temp`), so it sorts in place.
- An improvement is to keep a flag: if a pass makes no swap, the array is already sorted and the loop can stop early, giving O(n) for an already sorted list.
- Bubble sort is stable: equal elements keep their original order.

**Conclusion:** Bubble sort is easy to understand and code, which makes it a good teaching example, but for large data faster methods such as quick sort or merge sort are used.

### Quiz

Q: After `int a[5] = {1, 2};`, what is the value of a[3]?
A) A garbage value
B) 2
C) 0
D) Compilation error
ANS: C
EXP: Elements not given in the initialiser list are set to 0.

Q: What does `char s[] = "hello"; printf("%zu %zu", sizeof(s), strlen(s));` print?
A) 5 5
B) 6 5
C) 5 6
D) 6 6
ANS: B
EXP: sizeof counts the terminating '\0' (6 bytes) while strlen counts only the 5 characters.

Q: What is the index of the last element of `int a[10];`?
A) 10
B) 11
C) 1
D) 9
ANS: D
EXP: Indices start at 0, so the last one is size − 1 = 9.

Q: What does `int a[] = {5, 10, 15, 20}; printf("%d", a[1] + a[3]);` print?
A) 30
B) 20
C) 25
D) 35
ANS: A
EXP: a[1] is 10 and a[3] is 20, so the sum is 30.

Q: What does `strcmp("abc", "abc")` return?
A) 1
B) -1
C) 3
D) 0
ANS: D
EXP: strcmp returns 0 when both strings are identical.

Q: Which header file must be included to use strlen() and strcpy()?
A) stdio.h
B) string.h
C) stdlib.h
D) math.h
ANS: B
EXP: The string handling functions are declared in string.h.

## Unit 4: Functions, Recursion, Storage Classes and Pointers

### Functions

A **function** is a named, self-contained block of code that performs one task. Library functions such as `printf()` and `strlen()` come with the compiler; **user-defined functions** are written by the programmer. Functions avoid repeating code, make large programs easier to read and test, and allow a team to divide work.

A user-defined function involves three things:

1. **Prototype (declaration):** tells the compiler the name, return type and parameter types, e.g. `long power(int base, int exp);`. It is written before `main()` when the definition comes later.
2. **Definition:** the actual body of the function.
3. **Call:** using the function, e.g. `power(2, 10)`.

The values written in the call are **actual arguments**; the variables in the definition that receive them are **formal parameters**. `return` sends one value back; a function that returns nothing has return type `void`.

**Example:** Write a function to compute base raised to a power.

**Solution:**

```c
#include <stdio.h>

long power(int base, int exp);          /* function prototype */

int main(void)
{
    int b = 2, e = 10;
    long result;

    result = power(b, e);               /* function call */
    printf("%d raised to %d = %ld\n", b, e, result);
    printf("3 raised to 4 = %ld\n", power(3, 4));
    return 0;
}

long power(int base, int exp)           /* function definition */
{
    long p = 1;
    int i;

    for (i = 1; i <= exp; i++)
        p = p * base;
    return p;
}
```

Output:

```
2 raised to 10 = 1024
3 raised to 4 = 81
```

Functions can be grouped by arguments and return value: no arguments and no return value, arguments but no return value, arguments with a return value, and no arguments with a return value.

### Parameter passing

- **Call by value:** a copy of the actual argument is passed. Changes inside the function do not affect the caller's variable. This is C's default.
- **Call by reference (using pointers):** the address of the variable is passed, and the function changes the original through that address.

An array is passed by giving its name, which is the address of its first element, so a function can change the caller's array. The size is usually passed as a separate argument: `int largest(int arr[], int n)`.

### Recursion

A function that calls itself is **recursive**. Every recursive function needs a **base case** that stops the calls and a **recursive case** that moves towards the base case. Without a base case the calls never end and the program crashes with a stack overflow.

```c
long factorial(int n)
{
    if (n <= 1)                     /* base case */
        return 1;
    return n * factorial(n - 1);    /* recursive case */
}
```

Other classic recursive functions are Fibonacci (fib(n) = fib(n − 1) + fib(n − 2) with fib(0) = 0, fib(1) = 1) and GCD by Euclid's method: gcd(a, b) = gcd(b, a % b), with gcd(a, 0) = a. For example, gcd(48, 18) → gcd(18, 12) → gcd(12, 6) → gcd(6, 0) = 6. Recursion gives short, elegant code, but each call uses stack memory, so a loop is usually faster.

### Storage classes

A **storage class** decides where a variable is stored, its default initial value, its scope (where it can be used) and its lifetime (how long it exists).

| Storage class | Storage | Default value | Scope | Lifetime |
|---|---|---|---|---|
| auto | Memory (stack) | Garbage (indeterminate) | Block in which it is declared | Until the block ends |
| register | CPU register, if one is free | Garbage | Block | Until the block ends |
| static | Memory (data area) | Zero | Block (or file, if global) | Whole program run |
| extern | Memory (data area) | Zero | Global, across files | Whole program run |

- Local variables are `auto` by default.
- The address of a `register` variable cannot be taken with `&`.
- A `static` local variable is initialised only once and keeps its value between calls.
- `extern` declares a global variable defined elsewhere (later in the file or in another file) without allocating memory again.

### Pointers

A **pointer** is a variable that stores the address of another variable. `&` (address-of) gives an address and `*` (indirection or dereference) gives the value stored at an address.

```c
#include <stdio.h>

int main(void)
{
    int x = 25;
    int *p = &x;                /* p holds the address of x */
    int a[4] = {10, 20, 30, 40};
    int *q = a;                 /* same as q = &a[0] */
    int i, sum = 0;

    printf("x = %d, *p = %d\n", x, *p);
    *p = 40;                    /* changes x through the pointer */
    printf("After *p = 40, x = %d\n", x);

    printf("*(q + 2) = %d\n", *(q + 2));
    q++;                        /* moves to the next int */
    printf("After q++, *q = %d\n", *q);

    for (i = 0; i < 4; i++)
        sum += *(a + i);        /* a[i] is the same as *(a + i) */
    printf("Sum = %d\n", sum);
    return 0;
}
```

Output:

```
x = 25, *p = 25
After *p = 40, x = 40
*(q + 2) = 30
After q++, *q = 20
Sum = 100
```

**Pointer arithmetic** moves in units of the pointed type: if `q` points to an `int` (4 bytes), `q + 1` is 4 bytes further on. A pointer that points nowhere should be set to `NULL`. A **dangling pointer** points to memory that is no longer valid, and an uninitialised (wild) pointer holds a random address; dereferencing either is a serious bug. A pointer to a pointer is declared as `int **pp;`.

**Key points to remember**

- Write a prototype when a function is defined after it is called.
- C passes arguments by value; use pointers to let a function change the caller's variables.
- Every recursive function needs a base case.
- `static` locals keep their value between calls and default to 0; `auto` locals start with garbage.
- `&` gives an address, `*` gives the value at an address; `a[i]` equals `*(a + i)`.
- Pointer arithmetic is scaled by the size of the pointed type.

### Exam questions

#### Q1 (2 marks): What is a function prototype? Give an example.
A function prototype is a declaration that tells the compiler a function's name, return type and the number and types of its parameters before the function is used. It lets the compiler check every call for correct arguments. Example: `float area(float radius);` declares a function that takes one float and returns a float.

#### Q2 (2 marks): What is a pointer? How is it declared and initialised?
A pointer is a variable that holds the memory address of another variable. It is declared with `*`, as in `int *p;`, and initialised with the address-of operator: `int x = 10; int *p = &x;`. Now `*p` gives 10, the value stored at that address.

#### Q3 (5 marks): What is recursion? Write a recursive function to find the factorial of a number and explain how it works for 4!.
**Recursion** is a technique in which a function calls itself to solve a smaller instance of the same problem. It has two parts: a **base case**, which returns an answer directly and stops the recursion, and a **recursive case**, which calls the function with a smaller value.

```c
long factorial(int n)
{
    if (n <= 1)                     /* base case */
        return 1;
    return n * factorial(n - 1);    /* recursive case */
}
```

**Working for factorial(4)**

- factorial(4) waits for 4 × factorial(3)
- factorial(3) waits for 3 × factorial(2)
- factorial(2) waits for 2 × factorial(1)
- factorial(1) hits the base case and returns 1

Each call is placed on the stack. The calls then return in reverse order: factorial(2) = 2 × 1 = 2, factorial(3) = 3 × 2 = 6, factorial(4) = 4 × 6 = 24.

**Advantages:** short, natural code for problems defined recursively (factorial, Fibonacci, GCD, tree traversal). **Disadvantages:** extra memory and time for each call; a missing base case causes a stack overflow. Calling `factorial(5)` in a program prints 120.

#### Q4 (5 marks): Explain the storage classes in C with a program showing the difference between auto and static.
A storage class tells four things about a variable: storage location, default value, scope and lifetime.

1. **auto:** default for local variables; stored on the stack; garbage initial value; exists only while its block runs.
2. **register:** asks the compiler to keep the variable in a CPU register for speed; same scope and lifetime as auto; its address cannot be taken.
3. **static:** initialised once, default 0, keeps its value for the whole run; a static local is still visible only inside its block.
4. **extern:** refers to a global variable defined elsewhere; default 0; lives for the whole program.

```c
#include <stdio.h>

void counter(void)
{
    int a = 0;          /* auto: created afresh on every call */
    static int s = 0;   /* static: initialised once, keeps its value */

    a++;
    s++;
    printf("auto a = %d, static s = %d\n", a, s);
}

int main(void)
{
    counter();
    counter();
    counter();
    return 0;
}
```

Output:

```
auto a = 1, static s = 1
auto a = 1, static s = 2
auto a = 1, static s = 3
```

`a` is recreated and set to 0 on every call, so it always prints 1, while `s` remembers its previous value and counts the calls.

#### Q5 (10 marks): Explain call by value and call by reference with suitable programs. Compare the two methods.
**Introduction:** When a function is called, data passes from the actual arguments to the formal parameters. C supports two ways of doing this: passing the value itself, or passing the address of the variable using pointers.

**1. Call by value**

The value of each actual argument is copied into the corresponding formal parameter. The function works on its own copies in separate memory, so any change it makes is lost when it returns. The caller's variables stay unchanged.

**2. Call by reference**

The address of each variable is passed (using `&` in the call), and the formal parameters are pointers. Through `*`, the function reads and changes the original variables, so the changes remain after the function returns. This is how a function can "return" more than one result.

**Program showing both methods**

```c
#include <stdio.h>

void swapByValue(int x, int y)
{
    int t = x;
    x = y;
    y = t;
}

void swapByReference(int *x, int *y)
{
    int t = *x;
    *x = *y;
    *y = t;
}

int main(void)
{
    int a = 10, b = 20;

    printf("Before: a = %d, b = %d\n", a, b);
    swapByValue(a, b);
    printf("After swapByValue: a = %d, b = %d\n", a, b);
    swapByReference(&a, &b);
    printf("After swapByReference: a = %d, b = %d\n", a, b);
    return 0;
}
```

Output:

```
Before: a = 10, b = 20
After swapByValue: a = 10, b = 20
After swapByReference: a = 20, b = 10
```

**Explanation**

- In `swapByValue(a, b)`, x gets 10 and y gets 20. The function swaps x and y, but these are copies; a and b in `main()` are untouched.
- In `swapByReference(&a, &b)`, x holds the address of a and y holds the address of b. `*x` and `*y` are a and b themselves, so swapping them swaps the originals.

**Comparison**

| Point | Call by value | Call by reference |
|---|---|---|
| What is passed | Copy of the value | Address of the variable |
| Formal parameters | Ordinary variables | Pointers |
| Effect on actual arguments | None | Can be changed |
| Memory | Separate copies are made | No copy of the data; only addresses |
| Safety | Original data protected | Original data can be changed by mistake |
| Call syntax | swap(a, b) | swap(&a, &b) |
| Typical use | Calculations returning one value | Swapping, returning several results, large data |

**Conclusion:** Call by value is safer and is C's default. Call by reference, done with pointers, is needed when a function must modify the caller's variables or work on large data without copying it; arrays are always passed this way because an array name is an address.

### Quiz

Q: What does the following print when called three times: `void cnt(void) { static int k = 0; k++; printf("%d ", k); }`?
A) 1 1 1
B) 0 1 2
C) 1 2 3
D) 3 3 3
ANS: C
EXP: A static local is initialised only once and keeps its value, so it prints 1, 2 and 3.

Q: What does `int a[] = {10, 20, 30}; int *p = a + 1; printf("%d", *p + 1);` print?
A) 21
B) 30
C) 11
D) 31
ANS: A
EXP: p points to a[1], which is 20; *p + 1 adds 1 to that value, giving 21.

Q: What is the default storage class of a variable declared inside a function?
A) static
B) auto
C) extern
D) register
ANS: B
EXP: Local variables are auto unless another storage class is given.

Q: For `int f(int n) { return n == 0 ? 0 : n + f(n - 1); }`, what is f(4)?
A) 24
B) 4
C) 0
D) 10
ANS: D
EXP: f(4) = 4 + 3 + 2 + 1 + 0 = 10.

Q: What return type is used for a function that returns no value?
A) int
B) null
C) void
D) empty
ANS: C
EXP: void means the function does not return a value.

Q: Which operator gives the address of a variable?
A) *
B) &
C) ->
D) .
ANS: B
EXP: & is the address-of operator; * gives the value at an address.

## Unit 5: Structures, Unions, File Handling and Dynamic Memory Allocation

### Structures

An array holds items of one type only. A **structure** groups related items of different types under one name, for example a student's roll number (int), name (char array) and marks (float). Each item is a **member**.

```c
struct Student {
    int roll;
    char name[30];
    float marks;
};
```

This defines a new type; no memory is reserved until a variable is declared: `struct Student s1;`. Members are reached with the **dot operator**, `s1.roll`. A structure can be initialised with braces, assigned to another variable of the same type with `=`, passed to functions and returned from them. Two structures cannot be compared with `==`; members must be compared one by one.

- **Array of structures:** `struct Student s[60];` stores a whole class.
- **Nested structure:** a structure member that is itself a structure, e.g. a `struct Date` inside `struct Employee`.
- **Pointer to structure:** `struct Student *p = &s1;` and members are reached with the **arrow operator**, `p->marks`, which means `(*p).marks`.
- **typedef** gives a short name: `typedef struct Student Student;`.

The size of a structure is at least the sum of its members' sizes; the compiler may add padding bytes for alignment, so always use `sizeof`.

**Example:** Store three students' records and find the topper.

**Solution:**

```c
#include <stdio.h>

struct Student {
    int roll;
    char name[30];
    float marks;
};

int main(void)
{
    struct Student s[3] = {
        {101, "Ananya", 86.5f},
        {102, "Rahul", 91.0f},
        {103, "Meera", 78.25f}
    };
    int i, top = 0;

    printf("Roll  Name      Marks\n");
    for (i = 0; i < 3; i++) {
        printf("%-5d %-9s %.2f\n", s[i].roll, s[i].name, s[i].marks);
        if (s[i].marks > s[top].marks)
            top = i;
    }
    printf("Topper: %s (%.2f)\n", s[top].name, s[top].marks);
    return 0;
}
```

Output:

```
Roll  Name      Marks
101   Ananya    86.50
102   Rahul     91.00
103   Meera     78.25
Topper: Rahul (91.00)
```

### Unions

A **union** is declared like a structure, but all members share the same memory. Its size equals the size of its largest member (rounded up for alignment), and only one member holds a valid value at a time; storing into one member overwrites the others. Unions save memory when only one of several values is needed at a time.

```c
struct SData { int i; float f; char str[20]; };   /* 4 + 4 + 20 = 28 bytes */
union  UData { int i; float f; char str[20]; };   /* largest member: 20 bytes */
```

On gcc (64-bit Linux) `sizeof(struct SData)` prints 28 and `sizeof(union UData)` prints 20.

| Point | Structure | Union |
|---|---|---|
| Keyword | struct | union |
| Memory | Separate memory for each member | One shared memory area |
| Size | Sum of members (plus any padding) | Size of the largest member (plus any padding) |
| Members valid at a time | All | Only the last one assigned |
| Use | Records such as student details | Saving memory, one-of-many values |

### File handling

Data in variables is lost when a program ends. **Files** store data permanently on disk. C handles files through a pointer of type `FILE *`, declared in `stdio.h`.

| Mode | Meaning | If the file does not exist |
|---|---|---|
| "r" | Read only | fopen returns NULL |
| "w" | Write; old contents are erased | A new file is created |
| "a" | Append; writing starts at the end | A new file is created |
| "r+" | Read and write | fopen returns NULL |
| "w+" | Read and write; old contents erased | A new file is created |
| "a+" | Read and append | A new file is created |

Adding `b` (as in `"rb"` or `"wb"`) opens a binary file.

Main functions: `fopen()` and `fclose()`; `fgetc()`/`fputc()` for characters; `fgets()`/`fputs()` for lines; `fprintf()`/`fscanf()` for formatted data; `fread()`/`fwrite()` for binary blocks such as whole structures; `fseek()`, `ftell()` and `rewind()` for moving within a file; `feof()` to test for end of file. `fgetc()` returns `EOF` at the end of the file. Always check whether `fopen()` returned `NULL` before using the file, and close every file you open.

### Dynamic memory allocation

An array declared as `int a[100]` has a fixed size chosen at compile time. **Dynamic memory allocation** reserves memory while the program runs, from an area called the heap. The functions are declared in `stdlib.h`.

| Function | Syntax | What it does |
|---|---|---|
| malloc | p = malloc(n * sizeof(int)); | Allocates a block; contents are garbage |
| calloc | p = calloc(n, sizeof(int)); | Allocates n elements and sets every byte to zero |
| realloc | p = realloc(p, newsize); | Changes the size of an earlier block, keeping its contents |
| free | free(p); | Returns the block to the system |

Each allocation function returns `NULL` if memory is not available, so check the result. Forgetting `free()` causes a **memory leak**; using a pointer after `free()` is a dangling-pointer error, so set it to `NULL` afterwards. In C the cast in `(int *) malloc(...)` is optional because `void *` converts automatically.

**Key points to remember**

- Use `.` with a structure variable and `->` with a pointer to a structure.
- A union's size is that of its largest member; only one member is valid at a time.
- Check `fopen()` for `NULL`; "w" erases an existing file, "a" adds to its end.
- `fgetc()` returns `EOF` at the end of a file; store its result in an `int`.
- `malloc` leaves memory uninitialised; `calloc` fills it with zeros.
- Every successful `malloc`, `calloc` or `realloc` must be matched by one `free`.

### Exam questions

#### Q1 (2 marks): State two differences between a structure and a union.
In a structure each member has its own memory, so the size is at least the sum of the members' sizes; in a union all members share one memory area, so the size equals the largest member. In a structure all members can hold values at the same time, while in a union only the member assigned last holds a valid value.

#### Q2 (2 marks): What is the difference between the "w" and "a" modes of fopen()?
Both modes open a file for writing and create it if it does not exist. Mode "w" erases the existing contents of the file before writing, whereas mode "a" keeps the existing contents and adds new data at the end of the file.

#### Q3 (5 marks): Explain malloc(), calloc(), realloc() and free() with syntax and an example.
These functions, declared in `stdlib.h`, manage memory on the heap at run time.

1. **malloc(size):** allocates `size` bytes and returns a `void *` to the first byte; the contents are garbage. Example: `int *a = malloc(5 * sizeof(int));`
2. **calloc(n, size):** allocates memory for n elements of `size` bytes each and initialises every byte to zero.
3. **realloc(ptr, newsize):** resizes a block obtained earlier, keeping the old contents up to the smaller size; it may move the block and returns the new address.
4. **free(ptr):** releases the block so that it can be reused.

All three allocation functions return `NULL` on failure.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int i;
    int *p = (int *) calloc(3, sizeof(int));    /* 3 ints, all set to 0 */
    int *tmp;

    if (p == NULL)
        return 1;
    printf("After calloc: ");
    for (i = 0; i < 3; i++)
        printf("%d ", p[i]);
    printf("\n");

    tmp = (int *) realloc(p, 5 * sizeof(int));  /* grow to 5 ints */
    if (tmp == NULL) {
        free(p);
        return 1;
    }
    p = tmp;
    for (i = 0; i < 5; i++)
        p[i] = (i + 1) * 10;
    printf("After realloc: ");
    for (i = 0; i < 5; i++)
        printf("%d ", p[i]);
    printf("\n");

    free(p);
    return 0;
}
```

Output:

```
After calloc: 0 0 0
After realloc: 10 20 30 40 50
```

The result of `realloc` is stored in `tmp` first so that the original block is not lost if `realloc` fails.

#### Q4 (5 marks): Write a C program to read n numbers into a dynamically allocated array and find their sum, average and largest value.
**Logic:** read n, allocate n integers with `malloc`, check for `NULL`, read the numbers, process them in one loop, then free the memory.

```c
#include <stdio.h>
#include <stdlib.h>

int main(void)
{
    int *a, n, i, sum = 0, max;

    printf("How many numbers? ");
    scanf("%d", &n);

    a = (int *) malloc(n * sizeof(int));
    if (a == NULL) {
        printf("Memory not available\n");
        return 1;
    }

    printf("Enter %d numbers: ", n);
    for (i = 0; i < n; i++)
        scanf("%d", &a[i]);

    max = a[0];
    for (i = 0; i < n; i++) {
        sum += a[i];
        if (a[i] > max)
            max = a[i];
    }
    printf("Sum = %d, Average = %.2f, Largest = %d\n", sum, (float) sum / n, max);

    free(a);            /* return the memory to the system */
    a = NULL;
    return 0;
}
```

Sample run:

```
How many numbers? 5
Enter 5 numbers: 12 7 30 5 18
Sum = 72, Average = 14.40, Largest = 30
```

Check: 12 + 7 + 30 + 5 + 18 = 72 and 72 ÷ 5 = 14.4. The cast `(float) sum` prevents integer division. Unlike a fixed array, the program uses exactly as much memory as the user needs.

#### Q5 (10 marks): Explain file handling in C: the file pointer, opening modes and the main file functions. Write a program to store employee records in a file and read them back.
**Introduction:** A file is a named collection of data stored permanently on secondary storage. File handling lets a program keep data after it ends and process large amounts of data that would not fit in a program's variables.

**1. File pointer:** C uses a structure called `FILE` (defined in `stdio.h`) to keep track of an open file. A program declares `FILE *fp;` and all file functions work through this pointer.

**2. Opening and closing:** `fp = fopen("emp.txt", "w");` opens a file in a given mode and returns `NULL` if it fails (for example, a missing file opened with "r"). `fclose(fp);` flushes any pending output and releases the file.

**3. Modes:** "r" read, "w" write (erases old data), "a" append, and "r+", "w+", "a+" for both reading and writing; add "b" for binary files.

**4. Main functions**

| Function | Purpose |
|---|---|
| fgetc(fp) / fputc(ch, fp) | Read / write one character |
| fgets(s, n, fp) / fputs(s, fp) | Read / write a line of text |
| fprintf(fp, ...) / fscanf(fp, ...) | Formatted write / read |
| fread() / fwrite() | Read / write blocks of binary data |
| fseek(fp, offset, origin) | Move the file position |
| ftell(fp) | Current position in bytes |
| rewind(fp) | Go back to the start |
| feof(fp) | Non-zero when end of file is reached |

**5. Steps:** declare a file pointer → open the file and check for `NULL` → read or write → close the file.

**Program**

```c
#include <stdio.h>

int main(void)
{
    FILE *fp;
    int id, i;
    char name[30];
    float salary, total = 0;
    int ids[3] = {1, 2, 3};
    char names[3][30] = {"Kiran", "Fatima", "Joseph"};
    float pay[3] = {32000.0f, 45500.0f, 28750.0f};

    /* Write records */
    fp = fopen("emp.txt", "w");
    if (fp == NULL) {
        printf("Error opening file\n");
        return 1;
    }
    for (i = 0; i < 3; i++)
        fprintf(fp, "%d %s %.2f\n", ids[i], names[i], pay[i]);
    fclose(fp);

    /* Read them back */
    fp = fopen("emp.txt", "r");
    if (fp == NULL) {
        printf("Error opening file\n");
        return 1;
    }
    printf("ID  Name     Salary\n");
    while (fscanf(fp, "%d %29s %f", &id, name, &salary) == 3) {
        printf("%-3d %-8s %.2f\n", id, name, salary);
        total += salary;
    }
    fclose(fp);
    printf("Total salary = Rs %.2f\n", total);
    return 0;
}
```

**Output**

```
ID  Name     Salary
1   Kiran    32000.00
2   Fatima   45500.00
3   Joseph   28750.00
Total salary = Rs 106250.00
```

The file emp.txt now contains three lines: `1 Kiran 32000.00`, `2 Fatima 45500.00` and `3 Joseph 28750.00`.

**Working:** the first part writes each record as one line with `fprintf`. The file is closed and reopened in "r" mode. `fscanf` returns the number of items it read; the loop continues while all three fields (id, name, salary) are read and stops at the end of the file. The total is 32,000 + 45,500 + 28,750 = ₹1,06,250.

**Conclusion:** File handling makes data permanent. Opening in the correct mode, checking for `NULL`, using the right read/write function and closing the file are the four habits of correct file programs.

### Quiz

Q: On a system where int is 4 bytes and double is 8 bytes, what is sizeof a union with members int i, double d and char c?
A) 13
B) 4
C) 8
D) 1
ANS: C
EXP: A union takes the size of its largest member, here the 8-byte double.

Q: What does `struct P { int x, y; } p = {3, 4}; struct P *q = &p; printf("%d", q->x * q->y);` print?
A) 7
B) 12
C) 34
D) 1
ANS: B
EXP: q->x is 3 and q->y is 4, and 3 × 4 = 12.

Q: Which fopen() mode adds data to the end of a file without erasing what is already there?
A) "r"
B) "w"
C) "r+"
D) "a"
ANS: D
EXP: Append mode "a" keeps the old contents and writes at the end.

Q: What does malloc() return when the requested memory cannot be allocated?
A) NULL
B) -1
C) A garbage address
D) EOF
ANS: A
EXP: malloc, calloc and realloc all return NULL on failure, so the result must be checked.

Q: Which function allocates memory and initialises it to zero?
A) malloc()
B) calloc()
C) realloc()
D) free()
ANS: B
EXP: calloc sets every byte of the block to zero; malloc leaves it uninitialised.

Q: What does fgetc() return when it reaches the end of a file?
A) NULL
B) '\0'
C) EOF
D) 0
ANS: C
EXP: fgetc returns the constant EOF at end of file or on error.
