from _kit import sc, q, summary, facts, GA
TOPIC = 'History of India and Freedom Struggle'; PART = 2; SUBJ = GA
TITLE = 'History of India (part 2): The Freedom Struggle'
LEAD = 'From the revolt of 1857 to Independence in 1947: the Congress, Partition of Bengal, Gandhi\'s movements and the key dates.'
SCENES = [
 facts('Early resistance', 'The freedom struggle has key early events.', [
    ('The Revolt of 1857 began at Meerut on 10 May 1857.', '1857: Revolt, Meerut'),
    ('The Indian National Congress was founded in 1885 in Bombay. A. O. Hume helped set it up, and W. C. Bonnerjee was its first president.', '1885: INC, Bombay · W. C. Bonnerjee'),
    ('Lord Curzon partitioned Bengal in 1905, leading to the Swadeshi movement.', '1905: Partition of Bengal → Swadeshi')]),
 q('Who was the first president of the Indian National Congress?', ['Dadabhai Naoroji', 'W. C. Bonnerjee', 'A. O. Hume', 'Surendranath Banerjee'], 1, 'W. C. Bonnerjee presided over the first session in Bombay in 1885.'),
 facts('Gandhi\'s early movements', 'Gandhi returned from South Africa in 1915.', [
    ('His first satyagraha in India was at Champaran, Bihar, in 1917, for indigo farmers.', '1917: Champaran'),
    ('The Jallianwala Bagh massacre in Amritsar took place on 13 April 1919.', '13 Apr 1919: Jallianwala Bagh'),
    ('The Non-Cooperation Movement began in 1920 and was called off after Chauri Chaura in 1922.', '1920: Non-Cooperation · 1922: Chauri Chaura')]),
 q('Gandhi\'s first satyagraha in India was at:', ['Kheda', 'Champaran', 'Ahmedabad', 'Bardoli'], 1, 'Champaran, Bihar, in 1917.'),
 facts('Towards freedom', 'The 1930s and 1940s brought the final push.', [
    ('The Dandi March, against the salt tax, began on 12 March 1930 and started the Civil Disobedience Movement.', '1930: Dandi March, Civil Disobedience'),
    ('The Quit India Movement began in August 1942, with the call "Do or Die".', '1942: Quit India, "Do or Die"'),
    ('Subhas Chandra Bose led the Indian National Army.', 'Subhas Chandra Bose → INA'),
    ('India became independent on 15 August 1947.', '15 Aug 1947: Independence')]),
 q('The slogan "Do or Die" is linked with:', ['Non-Cooperation Movement', 'Quit India Movement', 'Swadeshi Movement', 'Khilafat Movement'], 1, 'Gandhi gave the call "Do or Die" during the Quit India Movement in 1942.'),
 summary(('1857 revolt, 1885 Congress, 1905 Partition of Bengal.', '1857 · 1885 · 1905'),
         ('1917 Champaran, 1919 Jallianwala, 1920 Non-Cooperation.', '1917 · 1919 · 1920'),
         ('1930 Dandi, 1942 Quit India, 1947 Independence.', '1930 · 1942 · 1947')),
]
