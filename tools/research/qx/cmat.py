from . import Q
X = 'CMAT'
A, L, C, G, I = ('Quantitative Techniques & Data Interpretation', 'Logical Reasoning', 'Language Comprehension',
                 'General Awareness', 'Innovation & Entrepreneurship')
EN, RE, QA, GA = 'English', 'Reasoning', 'Quantitative Aptitude', 'General Awareness'

Q(X, QA, A, 'Time and work', 'E', 'A can finish a job in 10 days and B in 15 days. In how many days can they finish it working together?',
  ['5', '6', '7.5', '12.5'], 1, 'Rates 1/10 + 1/15 = 1/6, so 6 days.', 'Together = ab/(a + b) = 150/25 = 6.', '12.5 is the simple average of 10 and 15.')
Q(X, QA, A, 'Average', 'E', 'The average of five numbers is 20. When one number is removed, the average of the remaining four is 18. Which number was removed?',
  ['22', '24', '26', '28'], 3, 'Total 100; remaining total 72; removed = 28.', '', '')
Q(X, QA, A, 'Boats and streams', 'M', 'A boat moves at 10 km/h in still water and the stream flows at 2 km/h. How long will it take to go 48 km downstream and return?',
  ['8 hours', '9.6 hours', '10 hours', '12 hours'], 2, 'Downstream 12 km/h: 4 h. Upstream 8 km/h: 6 h. Total 10 h.', '', '9.6 h wrongly uses 10 km/h both ways.')
Q(X, QA, A, 'Simplification', 'E', 'Simplify: (0.25 × 0.4) ÷ 0.05',
  ['0.2', '2', '20', '0.02'], 1, '0.25 × 0.4 = 0.1; 0.1 ÷ 0.05 = 2.', '', '')
Q(X, QA, A, 'Percentage', 'E', 'A price is increased by 10% and then by 20%. What is the total percentage increase?',
  ['30%', '31%', '32%', '33%'], 2, '1.10 × 1.20 = 1.32, a 32% increase.', 'Successive change = a + b + ab/100 = 10 + 20 + 2.', 'Adding gives 30%.')

Q(X, RE, L, 'Coding-decoding', 'E', 'If BOOK is coded as DQQM, how is DESK coded?',
  ['FGUM', 'EFTL', 'FGTM', 'CDRJ'], 0, 'Each letter moves two steps forward: D→F, E→G, S→U, K→M.', '', '')
Q(X, RE, L, 'Number series', 'E', 'Find the next number: 2, 6, 12, 20, 30, ?',
  ['40', '42', '44', '36'], 1, 'Differences 4, 6, 8, 10, so next difference 12: 30 + 12 = 42. (Also n(n+1).)', '', '')
Q(X, RE, L, 'Blood relations', 'E', 'Pointing to a man, Ritu says, "He is the son of my mother\'s only brother." How is the man related to Ritu?',
  ['Brother', 'Nephew', 'Cousin', 'Uncle'], 2, 'Her mother\'s brother is her maternal uncle; his son is her cousin.', '', '')
Q(X, RE, L, 'Direction sense', 'E', 'Amit walks 5 km north, turns right and walks 3 km, then turns right again and walks 5 km. How far and in which direction is he from his starting point?',
  ['3 km east', '3 km west', '5 km south', '8 km east'], 0, 'North 5, then east 3, then south 5: he ends 3 km east of the start.', '', '')
Q(X, RE, L, 'Syllogism', 'M', 'Statements: All roses are flowers. Some flowers are red.\nConclusions: I. Some roses are red. II. Some red things are flowers.',
  ['Only I follows', 'Only II follows', 'Both follow', 'Neither follows'], 1,
  '"Some flowers are red" converts to "Some red things are flowers", so II follows. The red flowers need not include any roses, so I does not follow.', '', '')
Q(X, RE, L, 'Classification', 'E', 'Find the odd one out: 2, 3, 5, 9, 11',
  ['2', '3', '9', '11'], 2, '2, 3, 5 and 11 are prime; 9 = 3 × 3 is not.', '', '2 is even but still prime.')
Q(X, RE, L, 'Order and ranking', 'E', 'In a row of 40 students, Ravi is 15th from the left. What is his position from the right?',
  ['25th', '26th', '27th', '24th'], 1, 'Right position = 40 − 15 + 1 = 26.', 'Total + 1 − one-side position.', '')

Q(X, EN, C, 'Synonyms', 'E', 'Choose the word closest in meaning to BENEVOLENT.',
  ['Kind', 'Strict', 'Lazy', 'Proud'], 0, 'Benevolent means well-meaning and kind.', '', '')
Q(X, EN, C, 'Antonyms', 'E', 'Choose the word opposite in meaning to GENEROUS.',
  ['Kind', 'Stingy', 'Rich', 'Giving'], 1, 'Generous means giving freely; stingy means unwilling to give.', '', '')
Q(X, EN, C, 'Error spotting', 'E', 'Identify the error: "He has been working (A) / in this company (B) / since five years (C) / and is happy. (D)"',
  ['A', 'B', 'C', 'D'], 2, 'For a period of time use "for": "for five years". "Since" is used with a point in time.', 'Since + point of time; for + length of time.', '')
Q(X, EN, C, 'Prepositions', 'E', 'Fill in the blank: "She is good ___ mathematics."',
  ['in', 'at', 'on', 'with'], 1, '"Good at" is the correct collocation for a skill or subject.', '', '')

Q(X, GA, G, 'Economy', 'E', 'NITI Aayog replaced which body in 2015?',
  ['Finance Commission', 'Planning Commission', 'National Development Council', 'Election Commission'], 1, 'NITI Aayog replaced the Planning Commission on 1 January 2015.', '', '')
Q(X, GA, G, 'Business', 'E', 'In which city is the headquarters of the Bombay Stock Exchange?',
  ['Delhi', 'Mumbai', 'Kolkata', 'Ahmedabad'], 1, 'BSE, Asia\'s oldest stock exchange (1875), is on Dalal Street, Mumbai.', '', '')
Q(X, GA, G, 'Economy', 'M', 'Which of these taxes is NOT subsumed under GST?',
  ['Service tax', 'Central excise on most goods', 'Value Added Tax (VAT) on most goods', 'Basic customs duty'], 3, 'Basic customs duty on imports remains outside GST; the others were subsumed.', '', '')
Q(X, GA, G, 'Business', 'E', 'The term "bull market" refers to a market in which prices are:',
  ['falling', 'rising', 'stable', 'controlled by the government'], 1, 'A bull market is one with rising prices and optimism; a bear market has falling prices.', '', '')

Q(X, GA, I, 'Start-up ecosystem', 'E', 'The Startup India initiative was launched in:',
  ['2014', '2016', '2018', '2020'], 1, 'It was launched on 16 January 2016. India now marks 16 January as National Startup Day.', '', '')
Q(X, GA, I, 'Start-up ecosystem', 'E', 'A "unicorn" start-up is one valued at more than:',
  ['US$ 100 million', 'US$ 1 billion', 'US$ 10 billion', 'US$ 100 billion'], 1, 'The term refers to a privately held start-up valued above US$ 1 billion.', '', 'A "decacorn" is above US$ 10 billion.')
Q(X, GA, I, 'Innovation', 'E', 'The Atal Innovation Mission was set up under:',
  ['Ministry of Finance', 'NITI Aayog', 'Reserve Bank of India', 'Ministry of Education'], 1, 'AIM, launched in 2016, is NITI Aayog\'s flagship programme; it runs Atal Tinkering Labs and Atal Incubation Centres.', '', '')
Q(X, GA, I, 'Intellectual property', 'M', 'In India, a patent is granted for a term of:',
  ['10 years', '15 years', '20 years', '25 years'], 2, 'Under the Patents Act, 1970, the term is 20 years from the filing date.', '', '')
Q(X, GA, I, 'Funding', 'M', 'An individual who invests his or her own money in an early-stage start-up in exchange for equity is called a(n):',
  ['venture capitalist', 'angel investor', 'underwriter', 'creditor'], 1, 'Angel investors use personal funds at the early stage; venture capitalists invest pooled funds, usually later.', '', '')
