from _kit import sc, q, summary, facts, GA
TOPIC = 'General Scientific and Technological Developments, including Space and Nuclear Programmes of India'; PART = 1; SUBJ = GA
TITLE = 'India\'s Space and Nuclear Programmes'
LEAD = 'ISRO and its key missions, launch vehicles, the nuclear programme and its founders, and important science milestones.'
SCENES = [
 facts('ISRO', 'The Indian Space Research Organisation was set up in 1969.', [
    ('Its headquarters are in Bengaluru. Vikram Sarabhai is called the father of India\'s space programme.', 'ISRO: 1969, Bengaluru · Vikram Sarabhai'),
    ('India\'s first satellite, Aryabhata, was launched in 1975.', '1975: Aryabhata, first satellite'),
    ('Launches take place from the Satish Dhawan Space Centre at Sriharikota, in Andhra Pradesh.', 'Launch site: Sriharikota')]),
 q('India\'s first satellite was:', ['Bhaskara', 'Aryabhata', 'Rohini', 'INSAT-1A'], 1, 'Aryabhata, launched in 1975.'),
 facts('Key missions', 'These ISRO missions are asked often.', [
    ('Chandrayaan-1, in 2008, helped find signs of water on the Moon.', 'Chandrayaan-1 (2008): water on the Moon'),
    ('Mangalyaan, the Mars Orbiter Mission, reached Mars orbit in 2014. India succeeded on its first attempt.', 'Mangalyaan: Mars orbit 2014, first attempt'),
    ('Chandrayaan-3 landed near the Moon\'s south pole on 23 August 2023. That day is now National Space Day.', 'Chandrayaan-3: 23 Aug 2023, near south pole'),
    ('Aditya-L1, India\'s first mission to study the Sun, was launched in September 2023.', 'Aditya-L1 (2023): Sun')]),
 q('Chandrayaan-3 landed near which part of the Moon?', ['North pole', 'South pole', 'Equator', 'Far side centre'], 1, 'Chandrayaan-3 landed near the lunar south pole on 23 August 2023.'),
 facts('The nuclear programme', 'India\'s nuclear programme began soon after independence.', [
    ('Homi J. Bhabha is called the father of India\'s nuclear programme.', 'Homi J. Bhabha'),
    ('The Department of Atomic Energy was set up in 1954.', 'DAE: 1954'),
    ('India carried out nuclear tests at Pokhran, Rajasthan, in 1974 and in 1998.', 'Pokhran tests: 1974, 1998')]),
 q('Who is known as the father of India\'s nuclear programme?', ['Vikram Sarabhai', 'Homi J. Bhabha', 'A. P. J. Abdul Kalam', 'C. V. Raman'], 1, 'Homi J. Bhabha led the founding of India\'s nuclear programme.'),
 summary(('ISRO was set up in 1969, headquartered in Bengaluru; Aryabhata was launched in 1975.', 'ISRO 1969 · Aryabhata 1975'),
         ('Mangalyaan reached Mars in 2014; Chandrayaan-3 landed on 23 August 2023.', 'Mangalyaan · Chandrayaan-3'),
         ('Homi Bhabha founded the nuclear programme; tests at Pokhran in 1974 and 1998.', 'Bhabha · Pokhran')),
]
