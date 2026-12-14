"""Karnataka II PUC Business Studies (27): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

TE = '#0c8599'
L = {}

def boxes(items, title, cap, cols=2, w=340):
    """grid of labelled boxes: items = [(heading, sub, colour)]"""
    rows = (len(items) + cols - 1) // cols; bw = (w - 20 - (cols - 1) * 10) / cols; h = 20 + rows * 62
    inner = ''.join(f'<rect x="{10 + (i % cols) * (bw + 10):.0f}" y="{10 + (i // cols) * 62}" width="{bw:.0f}" height="54" rx="10" fill="{c}" fill-opacity=".12" stroke="{c}"/>'
                    f'<text x="{10 + (i % cols) * (bw + 10) + bw / 2:.0f}" y="{32 + (i // cols) * 62}" text-anchor="middle" font-weight="700" font-size="12" fill="{c}">{hd}</text>'
                    f'<text x="{10 + (i % cols) * (bw + 10) + bw / 2:.0f}" y="{50 + (i // cols) * 62}" text-anchor="middle" font-size="10.5">{sb}</text>' for i, (hd, sb, c) in enumerate(items))
    return fig(w, h, inner, title, cap)

L['nature-and-significance-of-management'] = ('Management gets work done through people, effectively and efficiently.', lesson(
    'Management is the process of getting things done with and through others to achieve goals effectively (doing the right task, on time) and efficiently (with minimum cost).',
    [p('<b>Effectiveness vs efficiency.</b> Effectiveness is about reaching the goal; efficiency is about the resources used to reach it. A factory that meets its output target but wastes material is effective but not efficient. Good management achieves both.'),
     p('<b>Characteristics.</b> Goal-oriented; pervasive (needed in every organisation, at every level); multidimensional (management of work, people and operations); continuous; a group activity; dynamic (adapts to the environment); intangible (felt in the results).'),
     p('<b>Objectives.</b> <i>Organisational</i>: survival, profit, growth. <i>Social</i>: quality products at fair prices, employment, environment-friendly methods. <i>Personal</i>: meeting employees\' financial, social and higher-level needs.'),
     p('<b>Importance.</b> Achieves group goals, increases efficiency, creates a dynamic organisation, helps achieve personal objectives and contributes to the development of society.'),
     boxes([('Top', 'CEO, board: overall goals, strategy', BL), ('Middle', 'Division heads: implement plans', OR), ('Supervisory', 'Foremen: direct workers', GR), ('Functions', 'Plan · Organise · Staff · Direct · Control', PK)], 'Levels and functions of management', 'Three levels of management, all of which perform the five functions, though in different proportions.'),
     p('<b>Management as science, art and profession.</b> It has elements of a science (systematic body of knowledge, principles), is an art (personal skill and creativity in applying knowledge), and has some features of a profession (body of knowledge, formal education), but not all (no compulsory membership or licence to practise, no single code of conduct).'),
     p('<b>Coordination — the essence of management.</b> Coordination synchronises the activities of different departments. It integrates group efforts, ensures unity of action, is a continuous and all-pervasive process, is the responsibility of all managers and is a deliberate function.')],
    ['Effective = goal achieved; efficient = least cost.', 'Five functions: planning, organising, staffing, directing, controlling.', 'Coordination is the essence of management, not a separate function.', 'Management is not a full-fledged profession.'],
    None,
    ('A hospital meets its patient-care targets but has long queues and duplicate tests. Evaluate.',
     'It is effective because targets are met.', 'It is not efficient: time and resources are wasted.', 'Management should streamline processes (organising), clarify roles and monitor waiting times (controlling).'),
    ['Saying "efficient" when the question is about reaching the goal.', 'Calling coordination a sixth function of management.']))

L['principles-of-management'] = ('Fayol gave 14 general principles; Taylor gave scientific management for the shop floor.', lesson(
    'Principles of management are flexible general guidelines; Henri Fayol\'s 14 principles apply to the whole organisation, while F. W. Taylor\'s scientific management improves efficiency at the operational level.',
    [p('<b>Nature of principles.</b> Universal applicability, general guidelines, formed by practice and experiment, flexible, mainly behavioural, cause-and-effect relationships, contingent on the situation.'),
     T([['Division of work', 'Specialisation increases efficiency'], ['Authority and responsibility', 'Must be balanced'], ['Discipline', 'Obedience to rules and agreements'], ['Unity of command', 'One boss for each employee'], ['Unity of direction', 'One head and one plan for a group of activities with the same objective'],
        ['Subordination of individual interest', 'Organisation\'s interest first'], ['Remuneration', 'Fair pay'], ['Centralisation and decentralisation', 'Right balance'], ['Scalar chain', 'Formal line of authority; gang plank for quick communication'], ['Order', 'A place for everything and everyone'],
        ['Equity', 'Kindliness and justice'], ['Stability of tenure', 'Reduce employee turnover'], ['Initiative', 'Encourage suggestions'], ['Esprit de corps', 'Team spirit']], ['Fayol\'s principle', 'Meaning']),
     p('<b>Taylor\'s principles.</b> Science, not rule of thumb; harmony, not discord (mental revolution); cooperation, not individualism; development of each person to his greatest efficiency.'),
     p('<b>Techniques of scientific management.</b> <i>Functional foremanship</i> — eight specialists: four in the planning department (route clerk, instruction card clerk, time and cost clerk, disciplinarian) and four in production (speed boss, gang boss, repair boss, inspector). <i>Standardisation and simplification</i> of work; <i>method study</i> (best way), <i>motion study</i> (remove unnecessary movements), <i>time study</i> (standard time), <i>fatigue study</i> (rest intervals) and the <i>differential piece wage system</i> (higher rate for workers who reach the standard).')],
    ['Unity of command: one boss per person; unity of direction: one plan per objective.', 'Gang plank allows direct communication between equals, with superiors informed.', 'Functional foremanship violates unity of command.', 'Mental revolution = change of attitude of both workers and management.'],
    None,
    ('A worker gets orders from two supervisors about the same task and is confused. Which principle is violated?',
     'He receives orders from more than one superior.', '<b>Unity of command</b> is violated.', 'Fix: make one supervisor responsible for giving him orders.'),
    ['Confusing unity of command with unity of direction.', 'Listing Taylor\'s techniques as his principles.']))

L['business-environment'] = ('Business works inside an environment of economic, social, technological, political and legal forces.', lesson(
    'The business environment is the total of all forces outside the firm that affect its performance; understanding it helps a firm spot opportunities and threats early.',
    [p('<b>Features.</b> Totality of external forces; specific and general forces; inter-related; dynamic; uncertain; complex; relative (differs by place).'),
     p('<b>Importance.</b> Identifying opportunities and getting the first-mover advantage; identifying threats and early warning signals; tapping useful resources; coping with rapid changes; assisting in planning and policy; improving performance.'),
     boxes([('Economic', 'interest rates, inflation, income', BL), ('Social', 'customs, values, health awareness', OR), ('Technological', 'new methods, digital tools', GR), ('Political', 'stability, government attitude', PK), ('Legal', 'laws, court orders, regulation', PU), ('Example', 'labelling rule → legal', TE)], 'Dimensions of business environment', 'Five dimensions (PESTL in another order). Classify any change by asking what kind of force it is.'),
     p('<b>Economic environment in India since 1991.</b> The New Industrial Policy of 1991 brought <b>liberalisation</b> (abolishing licensing for most industries, freedom to expand and fix prices), <b>privatisation</b> (reduced role of the public sector, disinvestment) and <b>globalisation</b> (integration with the world economy: lower tariffs, foreign investment, free trade).'),
     p('<b>Impact of policy changes.</b> Increasing competition, more demanding customers, rapid technological change, need for change and for human-resource development, market orientation, and loss of budgetary support for the public sector.'),
     p('<b>Demonetisation (8 November 2016).</b> ₹500 and ₹1,000 notes ceased to be legal tender. Aims included curbing black money and counterfeit currency and promoting digital payments. Features: tax administration measure, shift to a less-cash economy, channelising savings into the formal system.')],
    ['Five dimensions: economic, social, technological, political, legal.', 'Liberalisation, privatisation, globalisation came with the 1991 policy.', 'The environment is dynamic and uncertain.'],
    None,
    ('A food company faces a new labelling law, rising health awareness and growth of online grocery. Classify.',
     'New labelling law: <b>legal</b> environment.', 'Rising health awareness: <b>social</b>.', 'Online grocery platforms: <b>technological</b> (and economic).', 'Response: review packaging, reformulate products and sell online.'),
    ['Calling a change in interest rates "political".', 'Forgetting that the environment includes both opportunities and threats.']))

L['planning'] = ('Planning is deciding in advance what to do, how, when and by whom.', lesson(
    'Planning bridges the gap between where we are and where we want to be; it is the primary function and the basis for all other functions of management.',
    [p('<b>Importance.</b> Provides direction; reduces risks of uncertainty; reduces overlapping and wasteful activities; promotes innovative ideas; facilitates decision-making; establishes standards for controlling.'),
     p('<b>Features.</b> Focuses on objectives; primary function; pervasive; continuous; futuristic; involves decision-making; a mental exercise.'),
     p('<b>Limitations.</b> Leads to rigidity; may not work in a dynamic environment; reduces creativity; involves huge costs; is time-consuming; does not guarantee success.'),
     flowfig(['Set|objectives', 'Develop|premises', 'Identify|alternatives', 'Evaluate', 'Select', 'Implement', 'Follow|up'], None, 'Steps in the planning process', 'The planning process runs from objectives to follow-up action. Premises are the assumptions about the future.', bw=44),
     T([['Objective', 'End result to be achieved', 'Increase sales by 10% this year'], ['Strategy', 'Comprehensive plan to achieve objectives', 'Enter 3 new states through franchises'], ['Policy', 'General guide to thinking and action', 'We buy only from approved suppliers'], ['Procedure', 'Chronological steps for an activity', 'Steps to process an order'],
        ['Method', 'Best way to perform one step', 'Method of training new staff'], ['Rule', 'Specific statement of what to do or not, no discretion', 'No smoking in the factory'], ['Programme', 'Detailed statement of a project with all the above', 'Plan to launch a new product'], ['Budget', 'Plan stated in numbers', 'Sales budget for next year']], ['Type of plan', 'Meaning', 'Example'])],
    ['Planning is the primary function.', 'Premises are assumptions about the future.', 'A rule allows no discretion; a policy does.', 'A budget is a plan in numbers.'],
    None,
    ('A retailer plans 20 new stores in two years, enters cities first, buys only from approved suppliers and lists steps for opening a store. Name the plans.',
     '20 stores in two years: <b>objective</b>.', 'Cities first: <b>strategy</b>.', 'Approved suppliers only: <b>policy</b>.', 'Steps for opening a store: <b>procedure</b>.'),
    ['Confusing policy (guide with discretion) with rule (no discretion).', 'Skipping "developing premises" in the process.']))

L['organising'] = ('Organising arranges people and resources into a structure so that plans can be carried out.', lesson(
    'Organising identifies and groups activities, assigns duties and sets up authority relationships; structures can be functional or divisional, and authority is shared through delegation and decentralisation.',
    [p('<b>Steps.</b> Identification and division of work; departmentalisation (grouping similar jobs); assignment of duties; establishing reporting relationships.'),
     p('<b>Importance.</b> Benefits of specialisation; clarity in working relationships; optimum use of resources; adaptation to change; effective administration; development of personnel; expansion and growth.'),
     T([['Functional', 'Grouped by function (production, marketing, finance)', 'Specialisation, efficiency', 'Ignores overall goals; coordination problems across functions'], ['Divisional', 'Grouped by product or region; each division has its own functions', 'Product accountability, flexibility, growth', 'Duplication of functions, higher cost, conflicts over resources']], ['Structure', 'Basis', 'Advantages', 'Limitations']),
     p('<b>Formal vs informal organisation.</b> Formal: deliberately designed structure with rules and official communication. Informal: network of social relationships arising from interaction; spreads information fast (grapevine) but may spread rumours and resist change.'),
     p('<b>Delegation.</b> Elements: <i>authority</i> (right to command; flows downward), <i>responsibility</i> (obligation to perform; flows upward) and <i>accountability</i> (answerability for results; <b>cannot be delegated</b>). Delegation is essential for effective management, employee development, motivation and growth.'),
     p('<b>Decentralisation.</b> Systematic delegation of decision-making authority to the lowest levels where it can be exercised. Importance: develops initiative, develops managerial talent, quick decisions, relief to top management, facilitates growth, better control.')],
    ['Accountability cannot be delegated.', 'Functional structure suits a single-product firm; divisional suits a multi-product firm.', 'Decentralisation is an extension of delegation to all levels.'],
    None,
    ('A company makes footwear, apparel and accessories, each with its own production and marketing team. Identify the structure and one limitation.',
     'Grouping by product line: <b>divisional structure</b>.', 'Advantage: each division is accountable for its own results.', 'Limitation: <b>duplication of functions</b> increases cost.'),
    ['Saying responsibility can be delegated fully.', 'Mixing up delegation (individual act) and decentralisation (policy for the whole organisation).']))

L['staffing'] = ('Staffing puts the right person in the right job at the right time.', lesson(
    'Staffing finds, selects, trains and keeps the people the organisation needs; it is part of human resource management and is done by every manager.',
    [p('<b>Importance.</b> Obtains competent personnel; ensures higher performance; continuous survival and growth through succession planning; optimum use of human resources; improves job satisfaction and morale.'),
     flowfig(['Estimate|manpower', 'Recruit', 'Select', 'Place and|orient', 'Train and|develop', 'Appraise', 'Promote|and pay'], None, 'Steps in staffing', 'Staffing begins by estimating manpower needs (workload and workforce analysis) and continues through the employee\'s career.', bw=44),
     p('<b>Recruitment</b> means searching for prospective employees and encouraging them to apply. <i>Internal sources</i>: transfers, promotions. <i>External sources</i>: direct recruitment, casual callers, advertisement, employment exchanges, placement agencies and management consultants, campus recruitment, web publishing, recommendations of employees, labour contractors.'),
     p('<b>Selection</b> is choosing the best from the applicants. Steps: preliminary screening, selection tests (intelligence, aptitude, personality, trade, interest), employment interview, reference and background checks, selection decision, medical examination, job offer, contract of employment.'),
     p('<b>Training and development.</b> Training improves skills for a specific job; development is overall growth of the person. Methods: <i>induction</i> training (introducing a new employee), <i>apprenticeship</i> (under a master worker), <i>internship</i> (joint programme of institutions and firms), <i>vestibule</i> training (dummy work set-up away from the shop floor, for costly or delicate machinery).')],
    ['Recruitment is positive (invites applications); selection is negative (rejects most).', 'Vestibule training uses a replica of the actual workplace.', 'Internal sources motivate staff but limit new talent.'],
    None,
    ('A firm promotes its best technician to supervisor without checking his people skills. What is missing?',
     'Supervision needs communication and leadership, not only technical skill.', 'The firm should define the role and assess those skills (tests, interviews).', 'Then give <b>development</b> training for the new role.'),
    ['Calling recruitment "selection".', 'Mixing vestibule training with apprenticeship.']))

MASLOW = fig(320, 190, ''.join(f'<path d="M{160 - (i + 1) * 28} {176 - i * 32}L{160 + (i + 1) * 28} {176 - i * 32}" stroke="none"/>' for i in range(5)) + ''.join(
    f'<polygon points="{160 - (5 - i) * 28},{176 - i * 32} {160 + (5 - i) * 28},{176 - i * 32} {160 + (4 - i) * 28},{144 - i * 32} {160 - (4 - i) * 28},{144 - i * 32}" fill="{c}" fill-opacity=".2" stroke="{c}"/>'
    f'<text x="160" y="{165 - i * 32}" text-anchor="middle" font-size="11" font-weight="700">{t}</text>' for i, (t, c) in enumerate([('Basic physiological', BL), ('Safety / security', OR), ('Affiliation / belonging', GR), ('Esteem', PK), ('Self-actualisation', PU)])),
    'Maslow\'s hierarchy of needs', 'A satisfied need no longer motivates; people move up the hierarchy from basic needs to self-actualisation.')

L['directing'] = ('Directing guides people: through supervision, motivation, leadership and communication.', lesson(
    'Directing instructs, guides, motivates and leads people towards goals; its four elements are supervision, motivation, leadership and communication.',
    [p('<b>Features.</b> Initiates action; takes place at every level; a continuous process; flows from top to bottom.'),
     p('<b>Supervision</b> means overseeing subordinates at work; the supervisor maintains friendly relations, links workers and management, maintains discipline and gives feedback.'),
     MASLOW,
     p('<b>Motivation.</b> Maslow\'s hierarchy: basic physiological, safety, affiliation, esteem and self-actualisation needs. <i>Financial incentives</i>: pay and allowances, productivity-linked wages, bonus, profit sharing, co-partnership/stock options, retirement benefits, perquisites. <i>Non-financial</i>: status, organisational climate, career advancement, job enrichment, employee recognition, job security, employee participation, empowerment.'),
     p('<b>Leadership styles.</b> <i>Autocratic</i> (leader decides, one-way communication; quick decisions), <i>democratic</i> (participative; subordinates consulted), <i>laissez-faire</i> (free rein; subordinates decide; leader supports).'),
     p('<b>Communication.</b> Formal (official lines: downward, upward, horizontal, diagonal) and informal (grapevine). <b>Barriers</b>: <i>semantic</i> (badly expressed message, jargon, wrong translation), <i>psychological</i> (premature evaluation, lack of attention, distrust), <i>organisational</i> (rigid rules, complex structure, status) and <i>personal</i> (fear of challenge to authority, lack of incentive). Improve by clarifying ideas, using simple language, listening and getting feedback.')],
    ['Four elements: supervision, motivation, leadership, communication.', 'Maslow: physiological → safety → belonging → esteem → self-actualisation.', 'Jargon is a semantic barrier.', 'Grapevine is fast but can distort.'],
    None,
    ('A sales team misses targets; good work is never recognised and managers only speak up about mistakes. Suggest measures.',
     'Motivation: recognise achievements and use fair incentives (non-financial and financial).', 'Communication: two-way, regular feedback, not only criticism.', 'Leadership: set direction and build trust; supervision: remove obstacles.'),
    ['Listing "controlling" as an element of directing.', 'Putting esteem below safety in Maslow\'s order.']))

L['controlling'] = ('Controlling checks that work goes according to plan and corrects deviations.', lesson(
    'Controlling compares actual performance with standards and takes corrective action; planning and controlling are inseparable twins of management.',
    [p('<b>Importance.</b> Accomplishing organisational goals; judging the accuracy of standards; making efficient use of resources; improving employee motivation; ensuring order and discipline; facilitating coordination.'),
     p('<b>Limitations.</b> Difficulty in setting quantitative standards; little control over external factors; resistance from employees; costly.'),
     flowfig(['Set|standards', 'Measure|performance', 'Compare', 'Analyse|deviations', 'Correct'], None, 'Steps in controlling', 'The control process: standards, measurement, comparison, analysis of deviations and corrective action.', bw=58),
     p('<b>Analysing deviations.</b> <i>Critical point control</i>: focus on key result areas that affect the whole organisation (e.g. a 5% rise in labour cost matters more than a 15% rise in stationery). <i>Management by exception</i>: only significant deviations beyond an acceptable range are brought to the attention of management.'),
     p('<b>Planning and controlling.</b> Planning sets standards; controlling checks performance against them. Planning without controlling is meaningless; controlling is blind without planning. Planning is looking ahead; controlling is looking back, but it also helps future planning.')],
    ['Controlling is a backward-looking but also forward-looking function.', 'Management by exception saves managers\' time.', 'Critical point control focuses on key result areas.'],
    ['Deviation = standard − actual (or actual − standard)', 'Percentage-point shortfall = target % − actual %'],
    ('A service centre aims to resolve 90% of complaints within 48 hours; it achieves 78%. Describe the control steps.',
     'Standard: 90%. Actual: 78%.', 'Deviation: 90 − 78 = <b>12 percentage points</b>.', 'Analyse causes (staff shortage, escalation delays), then take corrective action (rosters, training, better software).'),
    ['Thinking controlling only looks at the past.', 'Reporting every small deviation to top management.']))

L['financial-management'] = ('Financial management decides where money comes from and where it goes.', lesson(
    'Financial management takes three decisions — investment, financing and dividend — to maximise shareholders\' wealth, and plans the capital structure, fixed capital and working capital.',
    [p('<b>Role and objective.</b> Financial management deals with the optimal procurement and use of finance. Its primary objective is <b>wealth maximisation</b>: maximising the market value of equity shares.'),
     T([['Investment decision', 'Which long-term assets to buy (capital budgeting) and how much to keep in current assets', 'Cash flows, rate of return, investment criteria'], ['Financing decision', 'Mix of owners\' funds and borrowed funds', 'Cost, risk, flotation cost, cash flow position, control, market conditions'], ['Dividend decision', 'How much profit to distribute and how much to retain', 'Earnings, stability of earnings and dividends, growth, cash flow, taxation, legal constraints']], ['Decision', 'Question', 'Factors']),
     p('<b>Financial planning</b> prepares a financial blueprint: ensuring funds are available when needed and that the firm does not raise funds unnecessarily.'),
     p('<b>Capital structure</b> is the mix of debt and equity. Debt is cheaper (interest is tax deductible) but riskier. <b>Trading on equity</b>: using fixed-cost debt to raise the return to equity shareholders; it is profitable only when the return on investment is higher than the rate of interest.'),
     p('<b>Fixed capital</b> depends on the nature of business, scale of operations, choice of technique, technology upgradation, growth prospects, diversification, financing alternatives and level of collaboration. <b>Working capital</b> (current assets − current liabilities) depends on the nature of business, scale of operations, business cycle, seasonal factors, production cycle, credit allowed and availed, operating efficiency, availability of raw material, growth prospects, and level of competition and inflation.')],
    ['Objective: wealth maximisation of shareholders.', 'Three decisions: investment, financing, dividend.', 'Trading on equity works only if ROI > interest rate.'],
    None,
    ('ROI is 15% and debt costs 10%. Will raising more debt benefit shareholders?',
     'The firm earns 15% on funds that cost 10%.', 'The extra 5% goes to equity shareholders.', '<b>Yes — favourable trading on equity</b>, though risk rises with more debt.'),
    ['Saying profit maximisation is the main objective.', 'Applying trading on equity when ROI is below the interest rate.']))

L['marketing'] = ('Marketing identifies customer needs and satisfies them profitably through the 4 Ps.', lesson(
    'Marketing creates and delivers value to customers; the marketing mix — product, price, place and promotion — is the set of tools a firm uses for its target market.',
    [p('<b>Marketing philosophies.</b> Production concept (make it cheap and available), product concept (make it better), selling concept (push sales aggressively), marketing concept (find needs and satisfy them), societal marketing concept (satisfy needs while caring for society and the environment).'),
     p('<b>Functions.</b> Gathering and analysing market information, marketing planning, product designing and development, standardisation and grading, packaging and labelling, branding, customer support services, pricing, promotion, physical distribution, transportation, storage.'),
     boxes([('Product', 'quality, design, brand, package, label', BL), ('Price', 'cost, demand, competition, objectives', OR), ('Place', 'channels, physical distribution', GR), ('Promotion', 'advertising, personal selling, sales promotion, PR', PK)], 'The 4 Ps of the marketing mix', 'Product, price, place and promotion are the four controllable tools of marketing.'),
     p('<b>Product decisions.</b> <i>Branding</i> (name, sign or symbol to identify the product; a registered brand is a trademark), <i>packaging</i> (primary, secondary, transportation packaging: protects, identifies, promotes), <i>labelling</i> (describes the product, identifies it, grades it, helps promotion, provides information required by law).'),
     p('<b>Place.</b> Channels of distribution: zero level (manufacturer → customer), one level (→ retailer → customer), two level (→ wholesaler → retailer → customer), three level (→ agent → wholesaler → retailer → customer).'),
     p('<b>Promotion tools.</b> <i>Advertising</i> (paid, impersonal, by an identified sponsor), <i>personal selling</i> (face-to-face), <i>sales promotion</i> (short-term incentives: discounts, free samples, contests), <i>public relations</i> (building goodwill with the public).')],
    ['4 Ps: product, price, place, promotion.', 'Societal marketing adds long-term social welfare.', 'A label gives information; a brand gives identity.', 'Zero-level channel = direct marketing.'],
    None,
    ('A durable sandal brand talks only about low price and is not available in small towns. Suggest improvements.',
     'Product/positioning: highlight durability and comfort, not just price.', 'Place: extend distribution through retailers and distributors in smaller towns.', 'Promotion: use demonstrations and local advertising to show value.'),
    ['Calling advertising "personal selling".', 'Treating marketing as only selling.']))

L['consumer-protection'] = ('Consumers have legal rights; the Consumer Protection Act 2019 gives them a three-tier redressal system.', lesson(
    'Consumer protection safeguards buyers against unfair trade practices; the Consumer Protection Act 2019 lists consumer rights and sets up District, State and National Commissions.',
    [p('<b>Importance.</b> From the consumer\'s view: ignorance, unorganised consumers and widespread exploitation. From business\'s view: long-term interest, use of society\'s resources, social responsibility, moral justification and avoiding government intervention.'),
     p('<b>Consumer rights.</b> Right to safety; right to be informed; right to choose; right to be heard; right to seek redressal; right to consumer education.'),
     p('<b>Consumer responsibilities.</b> Be aware of goods and services; buy standardised goods (ISI, Agmark, FPO, Hallmark); learn risks; read labels; assert yourself; be honest; ask for a cash memo; file complaints; form consumer societies; respect the environment.'),
     T([['District Commission', 'up to ₹50 lakh'], ['State Commission', 'above ₹50 lakh to ₹2 crore'], ['National Commission', 'above ₹2 crore']], ['Redressal agency', 'Value of goods or services paid as consideration']),
     p('These limits were set by the Consumer Protection (Jurisdiction of the District Commission, the State Commission and the National Commission) Rules 2021; some textbooks still show the Act\'s original limits (₹1 crore and ₹10 crore). Appeals: District → State → National → Supreme Court.'),
     p('<b>Who can file a complaint.</b> A consumer, a registered consumer association, the central or state government, one or more consumers on behalf of many with the same interest, or the legal heir or representative of a deceased consumer.'),
     p('<b>Reliefs.</b> Remove the defect; replace the product; refund the price; pay compensation; discontinue the unfair trade practice; withdraw hazardous goods; pay punitive damages; issue corrective advertisement.')],
    ['Six rights: safety, information, choice, be heard, redressal, education.', 'Three tiers: District, State, National Commission.', 'Keep the bill: proof of purchase is essential.'],
    None,
    ('A customer\'s new ₹40,000 appliance overheats and the seller refuses a bill. What should she do?',
     'Stop using it, keep the product, payment proof and messages.', 'Complain in writing to the seller and manufacturer.', 'If not resolved, file a complaint with the <b>District Commission</b> (value up to ₹50 lakh), seeking replacement or refund and compensation.'),
    ['Quoting only the old ₹1 crore limit without mentioning the 2021 rules.', 'Forgetting the right to consumer education.']))
