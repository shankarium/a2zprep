from _kit import sc, q, summary, facts, GA
TOPIC = 'History of India and Freedom Struggle'; PART = 1; SUBJ = GA
TITLE = 'History of India (part 1): Ancient and Medieval India'
LEAD = 'The Harappan civilisation, the Vedic age, the Mauryas and Guptas, the Delhi Sultanate and the Mughal empire.'
SCENES = [
 facts('The Harappan civilisation', 'India\'s earliest cities belong to the Harappan, or Indus Valley, civilisation.', [
    ('Harappa was the first site to be excavated, in 1921.', 'Harappa excavated 1921'),
    ('Mohenjo-daro had the Great Bath. Lothal in Gujarat had a dockyard.', 'Mohenjo-daro: Great Bath · Lothal: dockyard'),
    ('Its cities had planned streets and covered drains.', 'Planned streets, drains')]),
 facts('The Mauryas and Guptas', 'Two great empires ruled ancient India.', [
    ('Chandragupta Maurya founded the Maurya empire, with Chanakya as his adviser.', 'Chandragupta Maurya + Chanakya'),
    ('Ashoka turned to Buddhism after the Kalinga war, and spread his message through rock edicts.', 'Ashoka: Kalinga war → Buddhism, edicts'),
    ('The Gupta period is often called the golden age. Aryabhata, the mathematician, lived in this time.', 'Guptas: golden age · Aryabhata')]),
 q('Which ruler adopted Buddhism after the Kalinga war?', ['Chandragupta Maurya', 'Ashoka', 'Samudragupta', 'Harsha'], 1, 'Ashoka turned to Buddhism after the Kalinga war.'),
 facts('The Delhi Sultanate', 'The Delhi Sultanate ruled from 1206 to 1526.', [
    ('Qutb-ud-din Aibak founded the Slave dynasty in 1206.', '1206: Qutb-ud-din Aibak'),
    ('Alauddin Khalji brought in market reforms. Muhammad bin Tughlaq moved the capital to Daulatabad and issued token coins.', 'Alauddin Khalji · Muhammad bin Tughlaq'),
    ('Ibrahim Lodi, the last sultan, lost to Babur at Panipat in 1526.', '1526: Ibrahim Lodi loses to Babur')]),
 facts('The Mughals', 'Babur founded the Mughal empire after the First Battle of Panipat in 1526.', [
    ('Akbar started the mansabdari system and the religious idea of Din-i-Ilahi.', 'Akbar: mansabdari · Din-i-Ilahi'),
    ('Shah Jahan built the Taj Mahal. Aurangzeb was the last of the great Mughals.', 'Shah Jahan: Taj Mahal · Aurangzeb'),
    ('The Second Battle of Panipat in 1556 confirmed Akbar\'s rule.', '1556: Second Battle of Panipat')]),
 q('The First Battle of Panipat (1526) was fought between:', ['Akbar and Hemu', 'Babur and Ibrahim Lodi', 'Babur and Rana Sanga', 'Humayun and Sher Shah'], 1, 'Babur defeated Ibrahim Lodi at Panipat in 1526.'),
 q('Which Harappan site had a dockyard?', ['Harappa', 'Lothal', 'Kalibangan', 'Mohenjo-daro'], 1, 'Lothal in Gujarat had a dockyard.'),
 summary(('Harappan cities were planned; Lothal had a dockyard.', 'Harappa'),
         ('Chandragupta founded the Mauryas; Ashoka spread Buddhism; the Guptas were the golden age.', 'Maurya · Gupta'),
         ('1206 to 1526 was the Sultanate; Panipat 1526 began Mughal rule.', 'Sultanate → Mughals')),
]
