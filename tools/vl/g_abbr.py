from _kit import sc, q, summary, facts, GA
TOPIC = 'Common Abbreviations'; PART = 1; SUBJ = GA
TITLE = 'Common Abbreviations'
LEAD = 'Full forms of common abbreviations from government, banking, science, technology and world organisations.'
SCENES = [
 facts('Government and defence', 'Start with government bodies.', [
    ('ISRO is the Indian Space Research Organisation. DRDO is the Defence Research and Development Organisation.', 'ISRO · DRDO'),
    ('NITI Aayog stands for National Institution for Transforming India.', 'NITI: National Institution for Transforming India'),
    ('CAG is the Comptroller and Auditor General. UPSC is the Union Public Service Commission.', 'CAG · UPSC')]),
 q('What is the full form of NITI in NITI Aayog?', ['National Institute of Technology and Innovation', 'National Institution for Transforming India', 'New India Transformation Initiative', 'National Investment and Trade Institution'], 1, 'NITI stands for National Institution for Transforming India.'),
 facts('Banking and finance', 'These come up in banking and economy questions.', [
    ('RBI is the Reserve Bank of India. SEBI is the Securities and Exchange Board of India.', 'RBI · SEBI'),
    ('NABARD is the National Bank for Agriculture and Rural Development.', 'NABARD'),
    ('GST is Goods and Services Tax. UPI is Unified Payments Interface.', 'GST · UPI')]),
 facts('Science and technology', 'Science abbreviations are common too.', [
    ('DNA is deoxyribonucleic acid. AIDS is Acquired Immuno Deficiency Syndrome.', 'DNA · AIDS'),
    ('LED is light emitting diode. GPS is Global Positioning System.', 'LED · GPS'),
    ('CPU is central processing unit. RAM is random access memory.', 'CPU · RAM')]),
 q('What does UPI stand for?', ['Universal Payment Interface', 'Unified Payments Interface', 'United Payment Integration', 'Unified Phone Interface'], 1, 'UPI = Unified Payments Interface.'),
 facts('Railways and transport', 'Railway abbreviations matter for RRB exams.', [
    ('IRCTC is the Indian Railway Catering and Tourism Corporation.', 'IRCTC'),
    ('RPF is the Railway Protection Force.', 'RPF'),
    ('PNR is the passenger name record on a ticket.', 'PNR: Passenger Name Record')]),
 q('What is the full form of PNR on a railway ticket?', ['Passenger Number Record', 'Passenger Name Record', 'Personal Name Register', 'Passenger Name Register'], 1, 'PNR stands for Passenger Name Record.'),
 summary(('Learn government bodies like ISRO, DRDO and NITI.', 'Government'),
         ('Learn finance terms like RBI, SEBI, NABARD, GST and UPI.', 'Finance'),
         ('For railways: IRCTC, RPF and PNR.', 'Railways')),
]
