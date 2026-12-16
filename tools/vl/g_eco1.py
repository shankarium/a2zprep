from _kit import sc, q, summary, facts, GA
TOPIC = 'Indian Economy'; PART = 1; SUBJ = GA
TITLE = 'Indian Economy (part 1): Basics, Planning and Sectors'
LEAD = 'GDP and inflation, sectors of the economy, Five-Year Plans and NITI Aayog, the budget and GST.'
SCENES = [
 sc('Key terms',
    ('GDP, gross domestic product, is the value of all final goods and services produced in a country in a year.', 'GDP = value of final goods & services'),
    ('Inflation is a general rise in prices. In India it is measured mainly by the Consumer Price Index.', 'Inflation · CPI'),
    ('Per capita income is national income divided by population.', 'Per capita = income ÷ population')),
 facts('Sectors', 'The economy has three sectors.', [
    ('The primary sector includes farming, fishing and mining.', 'Primary: farming, mining'),
    ('The secondary sector is manufacturing and construction.', 'Secondary: manufacturing'),
    ('The tertiary, or service, sector includes banking, transport and IT. It is the largest part of India\'s GDP.', 'Tertiary: services · largest share')]),
 q('Banking belongs to which sector?', ['Primary', 'Tertiary', 'Secondary', 'Quaternary only'], 1, 'Banking is a service, part of the tertiary sector.'),
 facts('Planning', 'India planned its growth through Five-Year Plans.', [
    ('The first Five-Year Plan began in 1951.', 'First Plan: 1951'),
    ('The Planning Commission was replaced by NITI Aayog on 1 January 2015. The Prime Minister is its chairperson.', 'NITI Aayog: 1 Jan 2015 · chair: PM')]),
 facts('Budget and tax', 'The budget and GST are frequent topics.', [
    ('The Union Budget is called the Annual Financial Statement, under Article 112.', 'Budget: Annual Financial Statement, Art 112'),
    ('GST, the Goods and Services Tax, came into force on 1 July 2017.', 'GST: 1 July 2017'),
    ('Income tax is a direct tax. GST is an indirect tax.', 'Direct: income tax · indirect: GST')]),
 q('NITI Aayog replaced the Planning Commission in:', ['2014', '2015', '2016', '2017'], 1, 'NITI Aayog came into being on 1 January 2015.'),
 q('GST is an example of:', ['A direct tax', 'An indirect tax', 'A wealth tax', 'A property tax'], 1, 'GST is collected on goods and services, so it is an indirect tax.'),
 summary(('GDP measures output; CPI measures inflation.', 'GDP · CPI'),
         ('Primary, secondary and tertiary sectors; services are the largest.', '3 sectors'),
         ('NITI Aayog from 2015; GST from 1 July 2017.', 'NITI 2015 · GST 2017')),
]
