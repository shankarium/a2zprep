from _kit import sc, q, summary, facts, GA
TOPIC = 'Transport Systems in India'; PART = 1; SUBJ = GA
TITLE = 'Transport Systems in India'
LEAD = 'Indian Railways history and gauges, highways, ports, inland waterways, metros and airways.'
SCENES = [
 facts('Indian Railways', 'Railways are the backbone of transport in India.', [
    ('The first passenger train ran on 16 April 1853, from Bori Bunder in Bombay to Thane, about 34 kilometres.', '16 Apr 1853: Bori Bunder → Thane'),
    ('Broad gauge is 1,676 millimetres wide. Metre gauge is 1,000 millimetres.', 'Broad 1,676 mm · metre 1,000 mm'),
    ('The first Vande Bharat Express ran between New Delhi and Varanasi in 2019.', 'First Vande Bharat: Delhi–Varanasi, 2019')]),
 q('India\'s first passenger train ran between:', ['Howrah and Hooghly', 'Bori Bunder and Thane', 'Madras and Arcot', 'Delhi and Agra'], 1, 'On 16 April 1853, from Bori Bunder (Bombay) to Thane.'),
 facts('Roads', 'India has one of the largest road networks in the world.', [
    ('National Highway 44, from Srinagar to Kanyakumari, is the longest national highway.', 'NH 44: Srinagar–Kanyakumari, longest'),
    ('The Golden Quadrilateral links Delhi, Mumbai, Chennai and Kolkata.', 'Golden Quadrilateral: Delhi, Mumbai, Chennai, Kolkata'),
    ('National highways are built and maintained by the National Highways Authority of India, NHAI.', 'NHAI')]),
 facts('Water and air', 'Ports, waterways and airways complete the network.', [
    ('National Waterway 1 runs on the Ganga, from Haldia to Prayagraj.', 'NW-1: Ganga, Haldia–Prayagraj'),
    ('Kolkata had India\'s first metro, which opened in 1984.', 'First metro: Kolkata, 1984'),
    ('Mumbai and Kandla, now Deendayal Port, are major west coast ports; Chennai and Visakhapatnam are on the east coast.', 'West: Mumbai, Deendayal · East: Chennai, Visakhapatnam')]),
 q('Which city had India\'s first metro rail?', ['Delhi', 'Kolkata', 'Mumbai', 'Chennai'], 1, 'Kolkata Metro opened in 1984.'),
 q('The Golden Quadrilateral connects Delhi, Mumbai, Chennai and:', ['Bengaluru', 'Kolkata', 'Hyderabad', 'Ahmedabad'], 1, 'The four metro cities: Delhi, Mumbai, Chennai and Kolkata.'),
 summary(('First train 1853, Bori Bunder to Thane. Broad gauge 1,676 millimetres.', '1853 · broad gauge'),
         ('NH 44 is the longest highway; the Golden Quadrilateral joins four metros.', 'NH 44 · GQ'),
         ('NW-1 is on the Ganga; Kolkata had the first metro in 1984.', 'NW-1 · Kolkata Metro')),
]
