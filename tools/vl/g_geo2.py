from _kit import sc, q, summary, facts, GA
TOPIC = 'Physical, Social and Economic Geography of India and World'; PART = 2; SUBJ = GA
TITLE = 'Geography (part 2): The World'
LEAD = 'The Earth\'s structure and atmosphere, continents and oceans, and world records: longest river, largest desert and more.'
SCENES = [
 facts('Inside the Earth', 'The Earth has three main layers.', [
    ('The outer layer is the crust, then the mantle, and the core at the centre.', 'Crust → mantle → core'),
    ('The atmosphere\'s lowest layer is the troposphere, where weather happens.', 'Troposphere: weather'),
    ('The ozone layer, which blocks harmful ultraviolet rays, is in the stratosphere.', 'Ozone layer: stratosphere')]),
 q('In which layer of the atmosphere is the ozone layer found?', ['Troposphere', 'Stratosphere', 'Mesosphere', 'Thermosphere'], 1, 'The ozone layer lies in the stratosphere.'),
 facts('Continents and oceans', 'There are seven continents and five oceans.', [
    ('Asia is the largest continent, and Australia the smallest.', 'Largest: Asia · smallest: Australia'),
    ('The Pacific is the largest and deepest ocean. The Mariana Trench in it is the deepest point on Earth.', 'Pacific: largest, deepest · Mariana Trench'),
    ('The Arctic is the smallest ocean.', 'Smallest: Arctic')]),
 facts('World records', 'These "largest" and "longest" facts are common.', [
    ('The Nile is generally taken as the longest river, and the Amazon carries the most water.', 'Longest: Nile · most water: Amazon'),
    ('The Sahara is the largest hot desert.', 'Largest hot desert: Sahara'),
    ('Mount Everest, on the Nepal–China border, is the highest peak above sea level.', 'Highest: Mount Everest')]),
 q('Which is the largest ocean?', ['Atlantic', 'Pacific', 'Indian', 'Arctic'], 1, 'The Pacific Ocean is the largest and deepest.'),
 sc('Latitudes and longitudes',
    ('Latitudes run east to west and measure distance from the Equator, at 0 degrees.', 'Latitude: from Equator (0°)'),
    ('Longitudes run from pole to pole. The Prime Meridian, at 0 degrees, passes through Greenwich.', 'Longitude: Prime Meridian, Greenwich (0°)'),
    ('Each 1 degree of longitude equals 4 minutes of time. India\'s standard time is 5 hours 30 minutes ahead of Greenwich.', '1° = 4 min · IST = GMT + 5:30')),
 q('How much time difference does 15° of longitude make?', ['30 minutes', '1 hour', '15 minutes', '2 hours'], 1, '15 × 4 minutes = 60 minutes = 1 hour.'),
 summary(('Crust, mantle, core. Weather in the troposphere, ozone in the stratosphere.', 'Earth & atmosphere'),
         ('Asia is the largest continent; Pacific the largest ocean.', 'Continents & oceans'),
         ('One degree of longitude is 4 minutes; IST is GMT plus 5 hours 30.', '1° = 4 min')),
]
assert 15*4 == 60
