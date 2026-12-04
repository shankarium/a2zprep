from . import Q
X = 'UPPC'
G, H, N, R = 'General Knowledge', 'General Hindi', 'Numerical & Mental Ability', 'Mental Aptitude, IQ & Reasoning'
GA, HI, QA, RE = 'General Awareness', 'General Hindi', 'Quantitative Aptitude', 'Reasoning'

Q(X, GA, G, 'Uttar Pradesh GK', 'E', 'The principal seat of the Allahabad High Court is at:', ['Lucknow', 'Prayagraj', 'Kanpur', 'Varanasi'], 1,
  'The High Court sits at Prayagraj (Allahabad), with a bench at Lucknow.', '', 'Lucknow has a bench, not the principal seat.')
Q(X, GA, G, 'Uttar Pradesh GK', 'E', 'The Taj Mahal stands on the bank of which river?', ['Ganga', 'Yamuna', 'Gomti', 'Ghaghara'], 1, 'The Taj Mahal in Agra is on the south bank of the Yamuna.', '', '')
Q(X, GA, G, 'Uttar Pradesh GK', 'E', 'How many Lok Sabha seats does Uttar Pradesh have?', ['65', '71', '80', '85'], 2, 'UP sends 80 members, the most of any state.', '', '')
Q(X, GA, G, 'Uttar Pradesh GK', 'E', 'What is the state bird of Uttar Pradesh?', ['Peacock', 'Sarus crane', 'Koel', 'Hornbill'], 1, 'The sarus crane, the world\'s tallest flying bird, is UP\'s state bird.', '', 'The peacock is India\'s national bird.')
Q(X, GA, G, 'Uttar Pradesh GK', 'E', 'Dudhwa National Park is in which district of Uttar Pradesh?', ['Lakhimpur Kheri', 'Bahraich', 'Sonbhadra', 'Jhansi'], 0, 'Dudhwa, a tiger reserve on the Nepal border, is in Lakhimpur Kheri.', '', '')
Q(X, GA, G, 'History', 'E', 'At which place in Uttar Pradesh did the Buddha give his first sermon?', ['Kushinagar', 'Sarnath', 'Shravasti', 'Kaushambi'], 1, 'The first sermon (Dhammachakkappavattana) was given at Sarnath near Varanasi.', '', 'Kushinagar is where the Buddha attained mahaparinirvana.')
Q(X, GA, G, 'Uttar Pradesh GK', 'E', 'The Kumbh Mela at Prayagraj is held at the confluence (Sangam) of:', ['Ganga and Gomti', 'Ganga, Yamuna and the mythical Saraswati', 'Yamuna and Chambal', 'Ganga and Ghaghara'], 1,
  'The Triveni Sangam is where the Ganga and Yamuna meet, with the Saraswati believed to join them.', '', '')
Q(X, GA, G, 'Governance', 'E', 'The single nationwide emergency response number in India is:', ['100', '108', '112', '101'], 2,
  '112 (Emergency Response Support System) connects police, fire and ambulance; UP runs it as UP-112.', '', '')

Q(X, HI, H, 'पर्यायवाची', 'E', '"सूर्य" का पर्यायवाची शब्द है:', ['दिनकर', 'निशाकर', 'सुधाकर', 'हिमकर'], 0, 'दिनकर (दिन को करने वाला) सूर्य का पर्याय है। निशाकर, सुधाकर और हिमकर चंद्रमा के पर्याय हैं।', '', '')
Q(X, HI, H, 'विलोम', 'E', '"उदय" का विलोम शब्द है:', ['उत्थान', 'अस्त', 'प्रकाश', 'आरंभ'], 1, 'उदय का विलोम अस्त है।', '', '')
Q(X, HI, H, 'संधि', 'E', '"विद्यालय" का सही संधि-विच्छेद है:', ['विद्य + आलय', 'विद्या + आलय', 'विद्या + लय', 'विद + यालय'], 1, 'विद्या + आलय = विद्यालय (आ + आ = आ, दीर्घ संधि)।', '', '')
Q(X, HI, H, 'समास', 'M', '"राजपुत्र" में कौन-सा समास है?', ['द्वंद्व', 'बहुव्रीहि', 'तत्पुरुष', 'अव्ययीभाव'], 2, 'राजपुत्र = राजा का पुत्र; "का" विभक्ति का लोप होने से षष्ठी तत्पुरुष समास है।', '', '')
Q(X, HI, H, 'मुहावरे', 'E', '"आँख का तारा" मुहावरे का अर्थ है:', ['बहुत प्यारा', 'बहुत दुष्ट', 'आँख की बीमारी', 'चमकदार वस्तु'], 0, '"आँख का तारा होना" का अर्थ है अत्यंत प्रिय होना।', '', '')
Q(X, HI, H, 'वाक्यांश के लिए एक शब्द', 'E', '"जो ईश्वर में विश्वास रखता हो" के लिए एक शब्द है:', ['नास्तिक', 'आस्तिक', 'धार्मिक', 'भक्त'], 1, 'ईश्वर में विश्वास रखने वाला आस्तिक कहलाता है।', '', 'नास्तिक इसका विलोम है।')
Q(X, HI, H, 'तत्सम-तद्भव', 'E', '"अग्नि" का तद्भव रूप है:', ['आग', 'अगन', 'ज्वाला', 'अनल'], 0, 'अग्नि (तत्सम) का तद्भव आग है।', '', 'अनल और ज्वाला अग्नि के पर्यायवाची हैं।')
Q(X, HI, H, 'हिंदी साहित्य', 'E', '"रामचरितमानस" के रचयिता हैं:', ['सूरदास', 'कबीर', 'तुलसीदास', 'मीराबाई'], 2, 'गोस्वामी तुलसीदास ने अवधी में रामचरितमानस की रचना की।', '', '')

Q(X, QA, N, 'Percentage', 'E', 'What is 20% of 350?', ['35', '60', '70', '75'], 2, '350 ÷ 5 = 70.', '', '')
Q(X, QA, N, 'Average', 'E', 'What is the average of the first five natural numbers?', ['2.5', '3', '3.5', '15'], 1, '(1 + 2 + 3 + 4 + 5)/5 = 3.', '', '')
Q(X, QA, N, 'Profit and loss', 'E', 'An article is sold for ₹660 at a profit of 10%. What is its cost price?', ['₹594', '₹600', '₹610', '₹726'], 1, 'CP = 660 / 1.1 = ₹600.', '', '₹594 subtracts 10% of the selling price.')
Q(X, QA, N, 'Time and distance', 'E', 'A vehicle travels at 60 km/h. How far does it go in 45 minutes?', ['40 km', '45 km', '50 km', '30 km'], 1, '60 × 3/4 = 45 km.', '', '')
Q(X, QA, N, 'Fractions', 'E', 'What is 3/4 of 120?', ['80', '90', '96', '100'], 1, '120 ÷ 4 × 3 = 90.', '', '')
Q(X, QA, N, 'Square roots', 'E', 'What is √625?', ['15', '25', '35', '45'], 1, '25 × 25 = 625.', '', '')
Q(X, QA, N, 'Ratio', 'E', 'What is the ratio of 2 hours to 30 minutes?', ['1 : 15', '2 : 30', '4 : 1', '1 : 4'], 2, '2 hours = 120 minutes; 120 : 30 = 4 : 1.', 'Convert to the same unit first.', '')

Q(X, RE, R, 'Number series', 'E', 'Find the next number: 2, 4, 8, 16, ?', ['24', '30', '32', '36'], 2, 'Each term doubles.', '', '')
Q(X, RE, R, 'Analogy', 'E', 'Pen : Writer :: Brush : ?', ['Paint', 'Painter', 'Canvas', 'Colour'], 1, 'Tool : person who uses it.', '', '')
Q(X, RE, R, 'Coding-decoding', 'E', 'If POLICE is written as QPMJDF, how is CRIME written?', ['DSJNF', 'BQHLD', 'DSJMF', 'DTJNF'], 0, 'Each letter moves one place forward: C→D, R→S, I→J, M→N, E→F.', '', '')
Q(X, RE, R, 'Classification', 'E', 'Find the odd one out: Lucknow, Kanpur, Varanasi, Patna', ['Lucknow', 'Kanpur', 'Varanasi', 'Patna'], 3, 'Patna is in Bihar; the others are in Uttar Pradesh.', '', '')
Q(X, RE, R, 'Blood relations', 'E', 'How is your mother\'s father\'s son related to you?', ['Paternal uncle (chacha)', 'Maternal uncle (mama)', 'Cousin', 'Grandfather'], 1, 'Mother\'s father\'s son is the mother\'s brother: maternal uncle.', '', '')
Q(X, RE, R, 'Calendar', 'E', 'If today is Monday, what day will it be after 15 days?', ['Monday', 'Tuesday', 'Wednesday', 'Sunday'], 1, '15 = 2 weeks + 1 day, so Tuesday.', '', '')
