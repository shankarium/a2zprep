from . import Q
X = 'CLAT'
E_, G, L, R, N = 'English Language', 'Current Affairs including General Knowledge', 'Legal Reasoning', 'Logical Reasoning', 'Quantitative Techniques'
EN, GA, LR, RE, QA = 'English', 'General Awareness', 'Legal Reasoning', 'Reasoning', 'Quantitative Aptitude'

P1 = ("A democracy that hears only applause is not listening. Dissent, however uncomfortable, performs a service that agreement cannot: it tests a policy before reality does. "
      "When citizens, journalists or opposition members point out the flaws in a proposal, they give the government a chance to fix them at the cheapest moment, before the money is spent and the damage done. "
      "Leaders who treat every objection as disloyalty lose this early warning. They may enjoy a quieter press, but they govern blind. "
      "None of this means that every criticism is correct; much of it will be mistaken, exaggerated or self-serving. The point is not that dissenters are always right, but that a system which allows them to speak is more likely to discover when it is wrong.")
Q(X, EN, E_, 'Reading comprehension', 'E', P1 + '\n\nWhich statement best expresses the main idea of the passage?',
  ['Dissenters are usually right about government policy.', 'Allowing dissent helps a democracy discover and correct its mistakes early.', 'Governments should ignore criticism that is self-serving.', 'A free press is more important than an elected government.'], 1,
  'The passage argues that dissent "tests a policy before reality does" and that a system allowing it is "more likely to discover when it is wrong".', '', 'Option A contradicts the passage: "The point is not that dissenters are always right".', set='E1')
Q(X, EN, E_, 'Vocabulary in context', 'E', P1 + '\n\nIn the passage, leaders who "govern blind" are those who:',
  ['cannot read official reports', 'make decisions without knowing the flaws in their own policies', 'refuse to meet journalists', 'rule without a written constitution'], 1,
  'By silencing objections, they lose the "early warning" about problems, so they act without that knowledge.', '', '', set='E1')
Q(X, EN, E_, 'Author\'s attitude', 'M', P1 + '\n\nThe author\'s attitude towards criticism of government is best described as:',
  ['uncritical admiration', 'dismissive', 'valuing it while admitting much of it may be wrong', 'fearful'], 2,
  'The author defends dissent but concedes that "much of it will be mistaken, exaggerated or self-serving".', '', '', set='E1')
Q(X, EN, E_, 'Strengthen', 'M', P1 + '\n\nWhich finding, if true, would most support the author\'s argument?',
  ['Governments with a quieter press are more popular.', 'Policies debated openly before adoption needed fewer costly revisions later.', 'Most opposition criticism is politically motivated.', 'Journalists often make factual errors.'], 1,
  'The author\'s claim is that dissent catches flaws early and cheaply; fewer costly revisions after open debate is direct evidence of that.', '', '', set='E1')

P2 = ("On 26 November 1949, the Constituent Assembly adopted the Constitution of India, which came into force on 26 January 1950. "
      "The Assembly had held its first sitting in December 1946, and a Drafting Committee chaired by Dr B. R. Ambedkar prepared the text. "
      "Since 2015, 26 November has been observed as Constitution Day (Samvidhan Divas). The original Constitution was handwritten in English and Hindi, and its pages were illustrated by artists from Santiniketan led by Nandalal Bose.")
Q(X, GA, G, 'Polity', 'E', P2 + '\n\nWho was the President of the Constituent Assembly?',
  ['B. R. Ambedkar', 'Rajendra Prasad', 'Jawaharlal Nehru', 'Sachchidananda Sinha'], 1,
  'Dr Rajendra Prasad was elected its permanent President in December 1946. Sachchidananda Sinha was the temporary chairman at the first sitting.', '', 'Ambedkar chaired the Drafting Committee, not the Assembly.', set='G1')
Q(X, GA, G, 'Polity', 'M', P2 + '\n\nWho handwrote (calligraphed) the original English text of the Constitution?',
  ['Nandalal Bose', 'Prem Behari Narain Raizada', 'B. N. Rau', 'Vasant Krishan Vaidya'], 1,
  'Prem Behari Narain Raizada wrote the English version by hand. Vasant Krishan Vaidya calligraphed the Hindi version, and Nandalal Bose led the illustrators.', '', '', set='G1')
Q(X, GA, G, 'Polity', 'M', P2 + '\n\nWhy was 26 January chosen as the date on which the Constitution came into force?',
  ['It was Dr Ambedkar\'s birthday', 'The Indian National Congress had observed 26 January 1930 as Purna Swaraj (complete independence) Day', 'The British Parliament passed the Indian Independence Act on that date', 'It was the date of the first general election'], 1,
  'The Lahore session (1929) resolved on Purna Swaraj, and 26 January 1930 was celebrated as Independence Day.', '', '', set='G1')
Q(X, GA, G, 'Polity', 'E', P2 + '\n\nConstitution Day (Samvidhan Divas) is observed on:',
  ['26 January', '15 August', '26 November', '2 October'], 2, 'As the passage states, since 2015 it is observed on 26 November, the day of adoption.', '', '26 January is Republic Day.', set='G1')

P3 = ("Principle 1: A contract is voidable at the option of the party whose consent was obtained by coercion, that is, by committing or threatening to commit an act forbidden by law. "
      "Principle 2: A threat to do something that one has a legal right to do is not coercion. "
      "Principle 3: Where one party is in a position to dominate the will of the other and uses that position to obtain an unfair advantage, consent is obtained by undue influence, and the contract is voidable at the option of the weaker party.")
Q(X, LR, L, 'Law of contract', 'E', P3 + '\n\nAjay threatens to set fire to Bina\'s shop unless she sells him her car for ₹1 lakh. Bina agrees and signs. Which is correct?',
  ['The contract is valid because Bina signed it', 'The contract is voidable at Bina\'s option because of coercion', 'The contract is voidable at Ajay\'s option', 'The contract is valid because the price was fair'], 1,
  'Arson is an act forbidden by law, so the threat is coercion under Principle 1, and Bina may avoid the contract.', '', 'A signature does not cure coercion.', set='L1')
Q(X, LR, L, 'Law of contract', 'M', P3 + '\n\nChetan\'s tenant Dev has not paid rent for six months. Chetan tells Dev that he will file a suit for eviction unless Dev signs an agreement to pay the arrears in instalments. Dev signs. Which is correct?',
  ['The agreement is voidable for coercion', 'The agreement is voidable for undue influence', 'The agreement is not affected by coercion, as filing a suit is Chetan\'s legal right', 'The agreement is void'], 2,
  'Filing an eviction suit is lawful, so under Principle 2 the threat is not coercion.', '', '', set='L1')
Q(X, LR, L, 'Law of contract', 'M', P3 + '\n\nAn elderly widow lives in an ashram and depends on its head for her daily needs. He persuades her to gift him her house, telling her it will secure her salvation. Which is correct?',
  ['The gift is valid because she agreed', 'The gift is voidable for coercion', 'The gift is voidable at her option for undue influence', 'The gift is void because she is elderly'], 2,
  'The head is in a position to dominate her will and uses it to gain an unfair advantage, so Principle 3 applies.', '', 'No unlawful act was threatened, so it is not coercion.', set='L1')
Q(X, LR, L, 'Law of contract', 'M', P3 + '\n\nA borrower\'s loan agreement lets the bank sell her pledged gold if she defaults. After she defaults, the bank says it will sell the gold unless she signs a revised repayment schedule. She signs. Which is correct?',
  ['The revised schedule is voidable for coercion', 'The revised schedule is binding; the bank only threatened what it had a legal right to do', 'The revised schedule is voidable for undue influence', 'The bank has committed a crime'], 1,
  'Selling the pledge on default is the bank\'s legal right under the agreement, so Principle 2 applies.', '', '', set='L1')
Q(X, LR, L, 'Law of contract', 'E', P3 + '\n\nUnder these principles, who may set aside a contract obtained by coercion?',
  ['Either party', 'Only the party who used coercion', 'Only the party whose consent was obtained by coercion', 'Only a court on its own'], 2,
  'Principle 1 makes it voidable "at the option of the party whose consent was obtained by coercion".', '', '', set='L1')

P4 = ("The city council banned single-use plastic bags in 2022. Within a year, the number of plastic bags found in the city\'s drains fell by 60%. The council has credited the ban for the improvement. "
      "Critics point out that in the same year the city also launched door-to-door waste collection and began fining shops that dumped waste into drains. They argue that the fall cannot be put down to the ban alone.")
Q(X, RE, R, 'Critical reasoning', 'E', P4 + '\n\nThe critics\' argument depends mainly on the point that:',
  ['the ban was not enforced', 'other measures introduced at the same time could explain the fall', 'plastic bags are not harmful', 'the 60% figure is false'], 1,
  'The critics name two other measures from the same year; their point is that these offer alternative explanations.', '', '', set='R1')
Q(X, RE, R, 'Strengthen', 'M', P4 + '\n\nWhich of the following, if true, most strengthens the council\'s claim?',
  ['Shops paid most of the fines', 'In nearby towns with the same waste collection and fines but no ban, plastic bags in drains did not fall', 'Residents supported the ban', 'Plastic bags were more expensive in 2022'], 1,
  'If the other measures alone produced no fall elsewhere, the ban becomes the likely cause.', 'A comparison group that differs only in the proposed cause is strong evidence.', '', set='R1')
Q(X, RE, R, 'Weaken', 'M', P4 + '\n\nWhich of the following, if true, most weakens the council\'s claim?',
  ['The ban was widely publicised', 'Other kinds of waste in the drains, such as bottles and food packets, also fell by about 60% that year', 'Some shops ignored the ban', 'The drains were cleaned in 2021'], 1,
  'If all waste fell by the same proportion, a general improvement (collection and fines) is more likely than a bag-specific ban.', '', '', set='R1')
Q(X, RE, R, 'Assumption', 'M', P4 + '\n\nThe council\'s conclusion assumes that:',
  ['the fall was not mainly due to other measures', 'plastic bags block drains more than other waste', 'the ban will be permanent', 'critics are politically motivated'], 0,
  'Crediting the ban alone requires assuming that the other measures did not cause most of the fall.', '', '', set='R1')
Q(X, RE, R, 'Inference', 'M', P4 + '\n\nWhich conclusion is best supported by the passage?',
  ['The ban had no effect', 'The ban may have contributed, but the data given cannot show how much', 'Door-to-door collection caused the entire fall', 'Fining shops is the best policy'], 1,
  'The passage gives a fall and three possible causes but no way to separate them.', '', '', set='R1')

P5 = ('A survey of 400 law aspirants found that 45% study for more than 6 hours a day. Of these, 60% take a full mock test every week. '
      'Of the aspirants who study 6 hours or less a day, 25% take a full mock test every week.')
Q(X, QA, N, 'Percentage', 'E', P5 + '\n\nHow many aspirants study for more than 6 hours a day?', ['160', '180', '200', '220'], 1, '45% of 400 = 180.', '', '', set='N1')
Q(X, QA, N, 'Percentage', 'E', P5 + '\n\nHow many aspirants who study more than 6 hours a day take a weekly mock test?', ['72', '96', '108', '120'], 2, '60% of 180 = 108.', '', '', set='N1')
Q(X, QA, N, 'Percentage', 'M', P5 + '\n\nHow many aspirants in all take a weekly mock test?', ['145', '163', '170', '185'], 1, '108 + 25% of 220 = 108 + 55 = 163.', '', '', set='N1')
Q(X, QA, N, 'Percentage', 'M', P5 + '\n\nWhat percentage of all aspirants take a weekly mock test?', ['36.25%', '40.75%', '42.5%', '85%'], 1, '163/400 = 40.75%.', '', '85% adds the two percentages, which have different bases.', set='N1')
Q(X, QA, N, 'Percentage', 'H', P5 + '\n\nAmong aspirants who take a weekly mock test, roughly what percentage study for more than 6 hours a day?',
  ['45%', '60%', '66%', '74%'], 2, '108/163 ≈ 0.663, about 66%.', 'Restrict the base to the group asked about (mock-test takers).', '60% is the share of long-hours aspirants who take mocks, the reverse question.', set='N1')
