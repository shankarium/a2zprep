from fractions import Fraction as F
from statistics import mean, median, mode
from _kit import sc, q, table, summary
TOPIC = 'Elementary Statistics'; PART = 1; SUBJ = 'Mathematics'
TITLE = 'Elementary Statistics: Mean, Median, Mode and Range'
LEAD = 'Average (mean), median, mode and range of data, the empirical relation between them, and how the mean changes when a value is added or removed.'
SCENES = [
 sc('Mean',
    ('The mean is the sum of the values divided by how many there are.', 'Mean = sum ÷ count'),
    ('Marks: 12, 15, 18, 20 and 25. The sum is 90 and there are 5 values.', '12, 15, 18, 20, 25 → sum 90'),
    ('So the mean is 18.', 'Mean = 90 ÷ 5 = <b>18</b>')),
 sc('Median',
    ('The median is the middle value after you arrange the data in order.', 'Median = middle value (sorted)'),
    ('For 7, 3, 9, 5 and 11, sorted it is 3, 5, 7, 9, 11. The median is 7.', '3, 5, <b>7</b>, 9, 11'),
    ('With an even number of values, take the mean of the two middle ones. For 4, 6, 8, 10, the median is 7.', '4, 6, 8, 10 → (6 + 8) ÷ 2 = <b>7</b>')),
 sc('Mode and range',
    ('The mode is the value that appears most often. In 2, 3, 3, 5, 3, 7, the mode is 3.', 'Mode: most frequent → <b>3</b>'),
    ('The range is the largest value minus the smallest. Here, 7 minus 2 is 5.', 'Range = max − min = 7 − 2 = <b>5</b>')),
 q('What is the median of 15, 8, 22, 10, 19, 13?', ['13', '14', '15', '14.5'], 1, 'Sorted: 8, 10, 13, 15, 19, 22. Median = (13 + 15) ÷ 2 = 14.'),
 sc('Mean when values change',
    ('The mean of 10 numbers is 25. So their total is 250.', '10 numbers, mean 25 → total 250'),
    ('If one more number, 36, is added, the total becomes 286 for 11 numbers.', '250 + 36 = 286, count 11'),
    ('The new mean is 286 divided by 11, which is 26.', 'New mean = 286 ÷ 11 = <b>26</b>')),
 q('The average of 5 numbers is 40. If one number is removed, the average becomes 38. Which number was removed?', ['44', '48', '42', '50'], 1, 'Total 200. Four numbers total 4 × 38 = 152. Removed = 200 − 152 = 48.'),
 sc('Mean, median and mode together',
    ('For moderately skewed data there is a rule of thumb linking the three.', 'Empirical relation'),
    ('Mode equals 3 times median minus 2 times mean.', 'Mode = 3 Median − 2 Mean'),
    ('If the median is 26 and the mean is 27, the mode is 78 minus 54, which is 24.', '3 × 26 − 2 × 27 = <b>24</b>')),
 q('What is the mode of: 4, 6, 4, 8, 6, 4, 9?', ['6', '4', '8', '9'], 1, '4 appears three times, more than any other value.'),
 q('The mean of 6, 9, x, 12 and 15 is 11. What is x?', ['11', '13', '10', '12'], 1, 'Total = 5 × 11 = 55. 6 + 9 + 12 + 15 = 42, so x = 13.'),
 summary(('Mean is sum over count; work with totals when values are added or removed.', 'Mean = sum ÷ n · use totals'),
         ('Median is the middle of the sorted data; mode is the most frequent.', 'Median = middle · mode = most often'),
         ('Range is max minus min, and mode is about 3 median minus 2 mean.', 'Range = max − min · Mode ≈ 3Md − 2Mn')),
]
assert mean([12, 15, 18, 20, 25]) == 18 and median([7, 3, 9, 5, 11]) == 7 and median([4, 6, 8, 10]) == 7 and mode([2, 3, 3, 5, 3, 7]) == 3
assert median([15, 8, 22, 10, 19, 13]) == 14 and 286/11 == 26 and 200 - 4*38 == 48 and 3*26 - 2*27 == 24 and mode([4, 6, 4, 8, 6, 4, 9]) == 4 and 55 - 42 == 13
