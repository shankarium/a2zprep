from . import Q
X = 'AGNI'
G, S, M, R = 'General Knowledge', 'General Science', 'Mathematics', 'Logical Reasoning'
GA, QA, RE, PH, CH, BI = 'General Awareness', 'Quantitative Aptitude', 'Reasoning', 'Physics', 'Chemistry', 'Biology'

Q(X, GA, G, 'Defence', 'E', 'Which is India\'s highest peacetime gallantry award?', ['Param Vir Chakra', 'Ashoka Chakra', 'Vir Chakra', 'Sena Medal'], 1,
  'The Ashoka Chakra is awarded for gallantry away from the battlefield.', '', 'The Param Vir Chakra is the highest wartime award.')
Q(X, GA, G, 'Defence', 'E', 'Indian Army Day is observed on:', ['26 January', '15 January', '8 October', '4 December'], 1,
  'It marks the day in 1949 when General K. M. Cariappa became the first Indian Commander-in-Chief.', '', '8 October is Air Force Day; 4 December is Navy Day.')
Q(X, GA, G, 'Geography', 'E', 'What is the capital of Arunachal Pradesh?', ['Dispur', 'Itanagar', 'Kohima', 'Shillong'], 1, 'Itanagar is the capital.', '', 'Dispur is Assam\'s capital.')
Q(X, GA, G, 'History', 'E', 'Who gave the slogan "Jai Jawan Jai Kisan"?', ['Jawaharlal Nehru', 'Lal Bahadur Shastri', 'Indira Gandhi', 'Subhas Chandra Bose'], 1,
  'Lal Bahadur Shastri raised it during the 1965 war to honour soldiers and farmers.', '', '')
Q(X, GA, G, 'Polity', 'E', 'How many states are there in India?', ['26', '28', '29', '30'], 1, 'There are 28 states and 8 union territories.', '', '29 was the count before Jammu and Kashmir became a UT in 2019.')
Q(X, GA, G, 'Defence', 'E', 'The Siachen Glacier, the world\'s highest battlefield, lies in:', ['Sikkim', 'Ladakh', 'Himachal Pradesh', 'Arunachal Pradesh'], 1,
  'Siachen is in the Karakoram range in Ladakh.', '', '')
Q(X, GA, G, 'Defence', 'E', 'The National Defence Academy is located at:', ['Dehradun', 'Khadakwasla, Pune', 'Chennai', 'Hyderabad'], 1,
  'NDA, the joint training academy of the three services, is at Khadakwasla near Pune.', '', 'IMA is in Dehradun.')

Q(X, PH, S, 'Physics', 'E', 'Which instrument measures atmospheric pressure?', ['Thermometer', 'Barometer', 'Hygrometer', 'Ammeter'], 1,
  'A barometer measures air pressure.', '', 'A hygrometer measures humidity.')
Q(X, PH, S, 'Physics', 'E', 'The speed of sound in air at room temperature is about:', ['34 m/s', '343 m/s', '3,430 m/s', '3 × 10⁸ m/s'], 1, 'About 343 m/s at 20 °C.', '', '3 × 10⁸ m/s is the speed of light.')
Q(X, CH, S, 'Chemistry', 'E', 'Which gas do plants take in for photosynthesis?', ['Oxygen', 'Nitrogen', 'Carbon dioxide', 'Hydrogen'], 2, 'Plants use carbon dioxide and water, with sunlight, to make glucose and release oxygen.', '', '')
Q(X, BI, S, 'Biology', 'E', 'Oxygen is carried in the blood mainly by:', ['white blood cells', 'platelets', 'haemoglobin in red blood cells', 'plasma'], 2,
  'Haemoglobin in red blood cells binds oxygen.', '', '')
Q(X, BI, S, 'Biology', 'E', 'Which vitamin is made by the skin in sunlight?', ['Vitamin A', 'Vitamin C', 'Vitamin D', 'Vitamin K'], 2, 'Ultraviolet light helps the skin make vitamin D.', '', '')
Q(X, BI, S, 'Biology', 'E', 'Which organ filters waste from the blood to form urine?', ['Liver', 'Kidney', 'Lung', 'Heart'], 1, 'The kidneys filter blood and form urine.', '', '')

Q(X, QA, M, 'Percentage', 'E', 'What is 25% of 480?', ['96', '120', '125', '240'], 1, '480 ÷ 4 = 120.', '25% = one quarter.', '')
Q(X, QA, M, 'Simple interest', 'E', 'Find the simple interest on ₹5,000 at 8% a year for 2 years.', ['₹400', '₹800', '₹832', '₹1,000'], 1, '5,000 × 8 × 2 / 100 = ₹800.', '', '₹832 is compound interest.')
Q(X, QA, M, 'Ratio and proportion', 'E', 'Two numbers are in the ratio 3 : 5 and their sum is 64. What is the larger number?', ['24', '36', '40', '48'], 2, '64 × 5/8 = 40.', '', '')
Q(X, QA, M, 'Mensuration', 'E', 'What is the area of a circle of radius 7 cm? (π = 22/7)', ['44 cm²', '154 cm²', '144 cm²', '308 cm²'], 1, 'πr² = 22/7 × 49 = 154 cm².', '', '44 cm is the circumference.')
Q(X, QA, M, 'Profit and loss', 'E', 'An article bought for ₹400 is sold for ₹500. What is the profit percentage?', ['20%', '25%', '30%', '100%'], 1, 'Profit 100 on cost 400 = 25%.', 'Profit % is on cost price.', '20% uses the selling price as the base.')
Q(X, QA, M, 'HCF and LCM', 'E', 'What is the LCM of 4, 6 and 8?', ['12', '24', '48', '2'], 1, '24 is the smallest number divisible by all three.', '', '')
Q(X, QA, M, 'Trigonometry', 'E', 'What is the value of tan 45°?', ['0', '1', '√3', '1/√3'], 1, 'tan 45° = sin 45° / cos 45° = 1.', '', '')
Q(X, QA, M, 'Average', 'E', 'What is the average of 10, 20, 30 and 40?', ['20', '25', '30', '100'], 1, '100 ÷ 4 = 25.', '', '')

Q(X, RE, R, 'Number series', 'E', 'Find the next number: 5, 10, 20, 40, ?', ['60', '70', '80', '100'], 2, 'Each term doubles: 80.', '', '')
Q(X, RE, R, 'Coding-decoding', 'E', 'If ARMY is written as BSNZ, how is NAVY written?', ['OBWZ', 'MZUX', 'OBXZ', 'PCWA'], 0, 'Each letter moves one place forward.', '', '')
Q(X, RE, R, 'Classification', 'E', 'Find the odd one out: Rifle, Pistol, Tank, Carbine', ['Rifle', 'Pistol', 'Tank', 'Carbine'], 2, 'Rifle, pistol and carbine are small arms carried by a soldier; a tank is an armoured vehicle.', '', '')
Q(X, RE, R, 'Direction sense', 'E', 'A soldier faces east and turns left. Which direction is he facing now?', ['North', 'South', 'West', 'East'], 0, 'Turning left from east faces north.', '', '')
Q(X, RE, R, 'Analogy', 'E', 'Army : Soldier :: Navy : ?', ['Ship', 'Sailor', 'Pilot', 'Sea'], 1, 'Service : its member.', '', '')
Q(X, RE, R, 'Order and ranking', 'E', 'In a line of 25 recruits, Ramesh is 7th from the front. What is his position from the back?', ['17th', '18th', '19th', '20th'], 2, '25 − 7 + 1 = 19.', '', '')
