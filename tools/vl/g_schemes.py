from _kit import sc, q, summary, facts, GA
TOPIC = 'Flagship Government Programmes'; PART = 1; SUBJ = GA
TITLE = 'Flagship Government Programmes'
LEAD = 'Major central schemes, the year they began and what they do: cleanliness, banking, health, farmers, housing, gas and water.'
SCENES = [
 facts('2014 and 2015', 'Several big missions began in 2014 and 2015.', [
    ('Pradhan Mantri Jan Dhan Yojana, for bank accounts for all, began in August 2014.', 'Jan Dhan: Aug 2014 (bank accounts)'),
    ('Swachh Bharat Mission began on 2 October 2014.', 'Swachh Bharat: 2 Oct 2014'),
    ('Make in India began in September 2014. Beti Bachao Beti Padhao began in January 2015 at Panipat.', 'Make in India 2014 · Beti Bachao Beti Padhao 2015'),
    ('Digital India began in July 2015.', 'Digital India: 2015')]),
 q('Swachh Bharat Mission was launched on:', ['15 August 2014', '2 October 2014', '26 January 2015', '1 May 2016'], 1, 'It was launched on 2 October 2014, Gandhi Jayanti.'),
 facts('Welfare schemes', 'These schemes support households.', [
    ('Pradhan Mantri Ujjwala Yojana, from May 2016, gives LPG connections to poor households.', 'Ujjwala (2016): LPG connections'),
    ('Ayushman Bharat, Pradhan Mantri Jan Arogya Yojana, began in September 2018. It gives health cover of 5 lakh rupees per family per year.', 'Ayushman Bharat PM-JAY (2018): ₹5 lakh health cover'),
    ('PM-KISAN, from 2019, gives farmers 6,000 rupees a year in three instalments.', 'PM-KISAN (2019): ₹6,000/year, 3 instalments')]),
 q('Under PM-KISAN, eligible farmers receive how much per year?', ['₹5,000', '₹6,000', '₹10,000', '₹12,000'], 1, 'PM-KISAN gives ₹6,000 a year in three equal instalments.'),
 facts('Rural programmes', 'Some programmes focus on villages.', [
    ('MGNREGA, from 2005, guarantees 100 days of wage work a year to rural households.', 'MGNREGA (2005): 100 days of work'),
    ('Jal Jeevan Mission, from 2019, aims to give tap water to every rural home.', 'Jal Jeevan Mission (2019): tap water')]),
 q('Which scheme provides LPG connections to poor households?', ['Jan Dhan Yojana', 'Ujjwala Yojana', 'Awas Yojana', 'Mudra Yojana'], 1, 'Pradhan Mantri Ujjwala Yojana provides LPG connections.'),
 summary(('Jan Dhan and Swachh Bharat in 2014; Digital India in 2015.', '2014 · 2015'),
         ('Ujjwala for gas, Ayushman Bharat for health, PM-KISAN for farmers.', 'Ujjwala · Ayushman · PM-KISAN'),
         ('MGNREGA gives 100 days of work; Jal Jeevan gives tap water.', 'MGNREGA · Jal Jeevan')),
]
