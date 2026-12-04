from . import Q
X = 'CAT'
V, D, A = 'Verbal Ability & Reading Comprehension (VARC)', 'Data Interpretation & Logical Reasoning (DILR)', 'Quantitative Ability (QA)'
EN, RE, QA = 'English', 'Reasoning', 'Quantitative Aptitude'

P1 = ("Translators have long been told that their best work is invisible: a good translation, the saying goes, reads as if it had been written in the target language. "
      "Yet this ideal of invisibility carries a hidden cost. When the strangeness of a foreign text is smoothed away, readers are given the comfortable illusion that other cultures think as they do. "
      "A Japanese novel rendered into fluent, idiomatic English may lose precisely the hesitations, honorifics and silences that made it Japanese. "
      "Some translators have therefore argued for 'foreignising' translations that keep traces of the original's syntax and customs, even at the price of a little awkwardness. "
      "Critics reply that such awkwardness is itself a distortion, since the original never felt awkward to its first readers. "
      "The debate cannot be settled by choosing one method for all cases. What it reveals instead is that every translation is an act of interpretation, and that the translator's choices about what to keep strange and what to make familiar are as much ethical as linguistic.")
Q(X, EN, V, 'Reading comprehension', 'M', P1 + '\n\nWhich of the following best captures the central idea of the passage?',
  ['Fluent translations are always superior because they read naturally.',
   'Foreignising translation is the only honest way to translate literature.',
   'Translation always involves interpretive choices that carry ethical weight, and no single method settles them.',
   'Japanese literature cannot be translated into English without loss.'], 2,
  'The passage presents both fluent and foreignising approaches, rejects a single method "for all cases", and ends by calling every translation an interpretive act whose choices are ethical as well as linguistic.',
  'In CAT main-idea questions, the answer usually echoes the final, concluding sentence.',
  'Option D generalises from one example; the Japanese novel is only an illustration.', set='RC1')
Q(X, EN, V, 'Reading comprehension', 'H', P1 + '\n\nThe critics\' objection to foreignising translation rests on the assumption that:',
  ['a translation should recreate the experience the original gave its first readers',
   'readers prefer fluent prose to awkward prose',
   'foreign customs cannot be understood by English readers',
   'translators should never interpret the text'], 0,
  'The critics say awkwardness distorts because "the original never felt awkward to its first readers". That objection only works if the goal is to reproduce the first readers\' experience.',
  'Assumption = the unstated premise that makes the argument work.',
  'Option B is about reader preference, which the critics never mention.', set='RC1')
Q(X, EN, V, 'Reading comprehension', 'M', P1 + '\n\nThe author would most likely agree with which statement?',
  ['A translation that reads smoothly may still misrepresent its source.',
   'Awkwardness in a translation is always a sign of poor skill.',
   'Translators should aim to be completely invisible.',
   'The foreignising method has been rejected by most translators.'], 0,
  'The author says smoothing away strangeness gives readers a "comfortable illusion", so fluency can hide distortion.',
  'Look for the option the passage supports without adding new claims.',
  'Option D makes a factual claim about "most translators" that the passage never makes.', set='RC1')
Q(X, EN, V, 'Reading comprehension', 'E', P1 + '\n\nIn the passage, the "invisibility" of a translation refers to:',
  ['the translator\'s name being left off the book',
   'a translation reading as though it were originally written in the target language',
   'the loss of silences and honorifics from the original',
   'readers not noticing errors in the translation'], 1,
  'The first sentence defines it: a good translation "reads as if it had been written in the target language".',
  'Vocabulary-in-context: find where the passage itself defines the word.',
  'Option C is a consequence of invisibility, not its meaning.', set='RC1')

P2 = ("For much of the twentieth century, a single striking experiment could make a psychologist's reputation. Results were published if they crossed a conventional threshold of statistical significance, and journals had little appetite for studies that merely repeated earlier work. "
      "When, in the 2010s, large teams began systematically re-running well-known experiments, many famous effects shrank or vanished. It is tempting to read this as evidence of fraud, but deliberate deception explains only a handful of cases. "
      "The larger culprit was a set of ordinary practices: testing many variables and reporting only those that 'worked', stopping data collection once a result looked significant, and treating small samples as adequate. Each choice could be defended on its own; together they made false positives likely. "
      "The remedy now gaining ground, registering a study's hypotheses and analysis plan before collecting data, does not make researchers more honest. It simply removes the room in which honest researchers could fool themselves.")
Q(X, EN, V, 'Reading comprehension', 'E', P2 + '\n\nAccording to the passage, the main reason many famous findings failed to replicate was:',
  ['widespread fraud by researchers',
   'ordinary research practices that, taken together, made false positives likely',
   'journals refusing to publish significant results',
   'the use of very large samples'], 1,
  'The passage says fraud explains "only a handful of cases"; "the larger culprit was a set of ordinary practices".',
  'Note signal phrases like "the larger culprit".',
  'Option D reverses the passage, which blames small samples.', set='RC2')
Q(X, EN, V, 'Reading comprehension', 'M', P2 + '\n\nThe final sentence implies that pre-registration works mainly by:',
  ['punishing researchers who commit fraud',
   'making experiments cheaper to repeat',
   'limiting the freedom to change the analysis after seeing the data',
   'requiring larger research teams'], 2,
  'If hypotheses and analysis are fixed in advance, researchers cannot later pick the variables or stopping points that "worked"; that is the "room" being removed.',
  'Connect the remedy to the specific problems listed just before it.',
  'Option A contradicts the passage: the remedy "does not make researchers more honest".', set='RC2')
Q(X, EN, V, 'Reading comprehension', 'H', P2 + '\n\nWhich of the following, if true, would most weaken the author\'s view about the role of fraud?',
  ['Most replications were carried out by large international teams.',
   'Investigations found fabricated data in most of the studies that failed to replicate.',
   'Some journals now publish replication studies.',
   'Small samples were common in other sciences too.'], 1,
  'The author claims fraud explains only a few failures. Evidence of fabrication in most failed studies directly contradicts that.',
  'Weaken questions: attack the specific claim, not the general topic.',
  'Option C is about a later change in journals and does not touch the fraud claim.', set='RC2')

Q(X, EN, V, 'Para summary', 'M', 'Choose the option that best summarises the paragraph.\n"Street trees are usually valued for their beauty, but their economic contribution is easier to measure than many assume. A mature tree can lower the surface temperature of the pavement beneath it by several degrees, reducing the electricity that nearby buildings use for cooling. Its roots and canopy slow storm water, easing the load on drains. Studies in several cities have found that homes on tree-lined streets sell for more than similar homes on bare streets. Seen this way, a tree is less an ornament than a piece of infrastructure that happens to be alive."',
  ['Street trees are beautiful but costly to maintain in cities.',
   'Because their economic benefits can be measured, street trees are better seen as living infrastructure than as decoration.',
   'Trees reduce electricity bills and flooding in all cities.',
   'House prices depend mainly on the number of trees on a street.'], 1,
  'The paragraph lists measurable benefits (cooling, drainage, property value) to argue that trees are infrastructure rather than ornament.',
  'A good summary keeps the conclusion and the type of support, not one example.',
  'Option C overgeneralises ("all cities"); option D makes trees the main factor in prices.')
Q(X, EN, V, 'Para summary', 'E', 'Choose the option that best summarises the paragraph.\n"Students who stay up late to revise often believe they are trading sleep for knowledge. Research on memory suggests the trade is a poor one. During deep sleep, the brain replays and strengthens what was learnt in the day, moving it into longer-lasting storage. A night without sleep therefore does not simply leave a student tired; it weakens the very learning the extra hours were meant to secure."',
  ['Students should study only in the morning.',
   'Sleep matters for health, so students should rest more.',
   'Giving up sleep to study is self-defeating, because sleep consolidates what has been learnt.',
   'Deep sleep is the only stage in which the brain is active.'], 2,
  'The paragraph\'s point is that skipping sleep undermines the learning it was meant to help, because sleep consolidates memory.',
  'Watch for the twist: the cost is to learning, not just to health.',
  'Option B gives a health reason that the paragraph does not make.')
Q(X, EN, V, 'Odd sentence out', 'M', 'Four of the five sentences below form a coherent paragraph. Identify the odd one out.\n1. Honeybees communicate the location of food through a "waggle dance" performed inside the hive.\n2. The angle of the dance relative to the vertical shows the direction of the food relative to the sun.\n3. The length of the waggle run tells other bees roughly how far away the food is.\n4. Honey has been found in ancient Egyptian tombs, still edible after thousands of years.\n5. Bees that watch the dance can therefore fly almost directly to a flower patch they have never visited.',
  ['2', '3', '4', '5'], 2,
  'Sentences 1, 2, 3 and 5 explain how the waggle dance communicates direction and distance. Sentence 4 is about honey\'s shelf life.',
  'Find the theme shared by most sentences; the odd one shares only a keyword (bees/honey).',
  'A sentence can share a keyword and still break the paragraph\'s logic.')
Q(X, EN, V, 'Para jumbles', 'M', 'Arrange the sentences in a logical order.\nA. As a result, the fishing village slowly turned into a resort town.\nB. In the 1970s, a new road connected the coast to the state capital.\nC. Tourists who had once needed a day to reach the beach could now arrive in three hours.\nD. Today, hotels stand where boat sheds once did, and few young people still go to sea.',
  ['BCAD', 'CBAD', 'BADC', 'ABCD'], 0,
  'B introduces the cause (the road), C its immediate effect (faster travel), A the result ("As a result"), and D the present situation ("Today").',
  'Time markers (In the 1970s … Today) and connectors (As a result) fix the order.',
  'A cannot open the paragraph because "As a result" needs a cause before it.')
Q(X, EN, V, 'Para jumbles', 'M', 'Arrange the sentences in a logical order.\nA. His idea was simple: lend small sums to poor women without demanding collateral.\nB. Repayment rates turned out to be remarkably high, often above 95 per cent.\nC. Muhammad Yunus tested that assumption in a Bangladeshi village in the 1970s.\nD. Banks had long refused to lend to the very poor, assuming they would default.',
  ['DCAB', 'CADB', 'DACB', 'CDAB'], 0,
  'D states the assumption; C ("tested that assumption") must follow it; A ("His idea") refers to Yunus; B gives the outcome.',
  'Pronouns and phrases like "that assumption" and "His" point back to an earlier sentence.',
  'C cannot open: "that assumption" has nothing to refer to.')

T = ('Four teams A, B, C and D played a football tournament in which each team played every other team exactly once. '
     'A win earned 3 points, a draw 1 point and a loss 0. The final points were: A 7, B 5, C 4, D 0.')
Q(X, RE, D, 'Tournaments', 'M', T + '\n\nWhat was the result of the match between A and C?',
  ['A won', 'C won', 'Draw', 'Cannot be determined'], 0,
  'Six matches; 3w + 2d = 16 total points with w + d = 6 gives 4 wins and 2 draws. D lost all three. A (7) = 2 wins + 1 draw; B (5) = 1 win + 2 draws; C (4) = 1 win, 1 draw, 1 loss. B\'s only win is over D, so B drew with A and C. A\'s draw is with B, so A beat C.',
  'Total points = 3 × (decisive matches) + 2 × (draws). Use it to count draws first.',
  'Do not assume a team with 7 points won every match it did not lose.', set='DI1')
Q(X, RE, D, 'Tournaments', 'E', T + '\n\nHow many matches did B win?',
  ['0', '1', '2', '3'], 1, 'B has 5 points from 3 matches. 5 = 3 + 1 + 1, so 1 win and 2 draws.',
  '5 points in 3 games is either 1W 2D or impossible otherwise.', '', set='DI1')
Q(X, RE, D, 'Tournaments', 'M', T + '\n\nWhich of these matches was drawn?',
  ['A vs C', 'B vs C', 'C vs D', 'A vs D'], 1,
  'The two draws were A–B and B–C (B has two draws, and its only win is against D).', '', 'A vs C was a win for A.', set='DI1')
Q(X, RE, D, 'Tournaments', 'H', T + '\n\nIf the A–C match had been drawn instead, with every other result unchanged, which statement would be true?',
  ['A would still be alone at the top', 'A and B would be level on points', 'C would finish second', 'D would finish third'], 1,
  'A loses 3 points and gains 1: 7 − 3 + 1 = 5. C gains 1: 5 points. So A, B and C would all have 5. Of the options, only "A and B would be level" is true.',
  'Change one result at a time and recompute only the two teams involved.',
  'Option C ignores that A and B would also be on 5.', set='DI1')

S = ('Six lectures P, Q, R, S, T and U are held from Monday to Saturday, one each day. '
     'P is on Wednesday. R is held on the day immediately before Q. S is held on a later day than Q. '
     'T is held on the day immediately before U. U is not held on a day next to P\'s day. S is not held on Saturday.')
Q(X, RE, D, 'Scheduling', 'M', S + '\n\nWhich lecture is held on Thursday?',
  ['Q', 'S', 'T', 'U'], 1,
  'R–Q can be Mon–Tue or Thu–Fri (Wed is P; Fri–Sat leaves no later day for S). If Thu–Fri, S must be Sat, which is not allowed. So R Mon, Q Tue. T–U must be Thu–Fri or Fri–Sat. Thu–Fri puts U on Friday (fine) but leaves S on Saturday, not allowed. So T Fri, U Sat, S Thu.',
  'Place the fixed item (P) first, then the "blocks" (R–Q, T–U).',
  'Check every condition after placing the blocks; "S not on Saturday" decides the case.', set='DI2')
Q(X, RE, D, 'Scheduling', 'E', S + '\n\nHow many lectures are held between Q and U?',
  ['1', '2', '3', '4'], 2, 'Order: Mon R, Tue Q, Wed P, Thu S, Fri T, Sat U. Between Tuesday and Saturday: P, S, T = 3.', '', '', set='DI2')
Q(X, RE, D, 'Scheduling', 'E', S + '\n\nWhich lecture is held on Monday?',
  ['R', 'T', 'S', 'U'], 0, 'From the final order, R is on Monday.', '', '', set='DI2')
Q(X, RE, D, 'Scheduling', 'H', S + '\n\nIf the condition "S is not held on Saturday" were removed, how many valid schedules would there be?',
  ['1', '2', '3', '4'], 1,
  'With R–Q on Mon–Tue: T–U on Thu–Fri with S Sat, or T–U on Fri–Sat with S Thu: 2 schedules. With R–Q on Thu–Fri: S Sat, T–U must be Mon–Tue, but then U (Tue) is next to P (Wed), not allowed. Total 2.',
  'When a condition is removed, re-test every case you rejected using it.',
  'Remember the "U not next to P" rule still applies.', set='DI2')

Q(X, QA, A, 'Profit, loss and discount', 'E', 'A shopkeeper marks an article 40% above its cost price and then allows two successive discounts of 10% each. What is his profit percentage?',
  ['12%', '13.4%', '14.6%', '20%'], 1, 'Selling price = 1.40 × 0.90 × 0.90 = 1.134 of cost, so profit = 13.4%.',
  'Multiply the factors: 1.4 × 0.81.', 'Two 10% discounts are 19%, not 20%.')
Q(X, QA, A, 'Time, speed and distance', 'E', 'A car covers the first half of a journey at 40 km/h and the second half at 60 km/h. What is its average speed for the whole journey?',
  ['45 km/h', '48 km/h', '50 km/h', '52 km/h'], 1, 'For equal distances, average speed = 2ab/(a + b) = 2 × 40 × 60 / 100 = 48 km/h.',
  'Equal distances → harmonic mean, not simple average.', '50 km/h is the simple average, which applies only to equal times.')
Q(X, QA, A, 'Algebra', 'M', 'If x + 1/x = 4, what is the value of x³ + 1/x³?',
  ['52', '56', '60', '64'], 0, 'x³ + 1/x³ = (x + 1/x)³ − 3(x + 1/x) = 64 − 12 = 52.',
  'a³ + b³ = (a + b)³ − 3ab(a + b), with ab = 1.', '64 forgets to subtract 3(x + 1/x).')
Q(X, QA, A, 'Number system', 'M', 'What is the remainder when 2¹⁰⁰ is divided by 7?',
  ['1', '2', '4', '6'], 1, '2³ = 8 leaves remainder 1. 2¹⁰⁰ = (2³)³³ × 2, so the remainder is 1 × 2 = 2.',
  'Find the power that leaves remainder 1 (the cycle), then reduce the exponent.', '')
Q(X, QA, A, 'Geometry', 'E', 'A right-angled triangle has legs of 6 cm and 8 cm. What is the radius of its inscribed circle?',
  ['2 cm', '2.4 cm', '3 cm', '4 cm'], 0, 'Hypotenuse = 10. For a right triangle, r = (a + b − c)/2 = (6 + 8 − 10)/2 = 2 cm.',
  'Inradius of right triangle = (sum of legs − hypotenuse)/2.', '2.4 is the altitude-related value (6 × 8 / 20), not the inradius.')
Q(X, QA, A, 'Logarithms', 'M', 'If log₂x + log₄x = 6, find x.',
  ['8', '16', '32', '64'], 1, 'log₄x = (1/2)log₂x. So (3/2)log₂x = 6, log₂x = 4, x = 16.',
  'Convert every log to the same base first.', '')
Q(X, QA, A, 'Progressions', 'E', 'Find the sum of the first 20 terms of the arithmetic progression 3, 7, 11, …',
  ['780', '800', '820', '840'], 2, 'S = n/2 × [2a + (n − 1)d] = 10 × (6 + 76) = 820.', '', 'Using 20d instead of 19d gives 840.')
Q(X, QA, A, 'Inequalities', 'E', 'How many integer values of x satisfy x² − 7x + 10 < 0?',
  ['1', '2', '3', '4'], 1, '(x − 2)(x − 5) < 0 holds for 2 < x < 5, so x = 3 or 4.',
  'For (x − a)(x − b) < 0 with a < b, x lies strictly between a and b.', 'The endpoints 2 and 5 make the expression 0, not negative.')
Q(X, QA, A, 'Mixture and alligation', 'E', '40 litres of a mixture contain milk and water in the ratio 3 : 1. How much water must be added to make the ratio 3 : 2?',
  ['5 litres', '10 litres', '15 litres', '20 litres'], 1, 'Milk = 30 L, water = 10 L. For 3 : 2, water must be 20 L, so add 10 L.',
  'Keep the unchanged quantity (milk) fixed.', '')
Q(X, QA, A, 'Time and work', 'M', 'Pipe A fills a tank in 12 hours and pipe B in 15 hours. Pipe C empties the full tank in 20 hours. If all three are opened together, in how many hours will the empty tank be filled?',
  ['8', '9', '10', '12'], 2, 'Net rate = 1/12 + 1/15 − 1/20 = (5 + 4 − 3)/60 = 1/10. Time = 10 hours.',
  'Take LCM 60 as the tank capacity: rates 5 + 4 − 3 = 6 units/hour → 10 hours.', 'Do not add the emptying pipe\'s rate.')
