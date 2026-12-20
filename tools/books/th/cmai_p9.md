# CMA Intermediate Paper 9: Operations Management and Strategic Management

Paper 9 of the ICMAI CMA Intermediate course (Syllabus 2022, Group II) has two sections: Section A: Operations Management (60%) and Section B: Strategic Management (40%). It carries 100 marks and the exam lasts 3 hours. Question 1 is compulsory and has 15 multiple-choice questions of 2 marks each (30 marks); candidates then answer five more descriptive questions for the other 70 marks. The exam is offline and is held in June and December. Operations research tools such as linear programming, transportation, assignment, queuing and PERT carry heavy weight, so practise the numericals until the steps are automatic. These are original A2Z Prep notes that explain the main ideas in plain language. They are not ICMAI material: read them with the ICMAI study material for your attempt and check the amendments that apply to it.

## Operations Function and Operations Planning

### Scope and modern trends
Operations management plans, organises and controls the process that converts inputs (materials, labour, machines, information) into goods and services. Modern operations are customer-focused, flexible, quality-driven and closely linked to suppliers. Recent trends include global supply chains, automation and robotics, flexible manufacturing, sustainability, mass customisation and data-driven decisions.

### Demand forecasting
- Qualitative methods: expert opinion, Delphi method, sales force estimates, market surveys.
- Time series methods: simple and weighted moving averages, exponential smoothing, trend projection by least squares.
- Causal methods: regression of demand on drivers such as price or income.

Exponential smoothing: new forecast = old forecast + α × (actual demand − old forecast), where α lies between 0 and 1. A higher α reacts faster to recent demand.

### Capacity, location and layout
Capacity planning matches the output a system can produce with expected demand, in the long term (plant size), medium term (shifts, subcontracting) and short term (overtime, scheduling). Facility location considers markets, raw materials, labour, transport, utilities and incentives, using tools such as factor rating and location break-even analysis. Layouts may be process (functional), product (line), fixed-position or cellular.

### Aggregate planning, MRP and MRP II
Aggregate planning sets overall output, workforce and inventory for the medium term, using a level strategy, a chase strategy or a mix. Material requirements planning uses the master production schedule, bill of materials and inventory records to work out net requirements of each component and when to order them. Manufacturing resource planning (MRP II) widens this to machines, labour and finance.

### Economic batch quantity
When a firm makes its own parts, the economic batch quantity balances set-up cost against holding cost, allowing for the fact that stock builds up gradually during production:
EBQ = √[2DS ÷ (H × (1 − d/p))], where D is annual demand, S is set-up cost per batch, H is holding cost per unit per year, d is the usage rate and p is the production rate.

**Worked illustration.** Annual demand 12,000 units, set-up cost ₹500 per batch, holding cost ₹6 per unit per year, production rate 48,000 units a year. EBQ = √[2 × 12,000 × 500 ÷ (6 × (1 − 12,000/48,000))] = √(1,20,00,000 ÷ 4.5) = √26,66,667, which is about 1,633 units. Without the production rate adjustment (simple EOQ) the answer would be √20,00,000, about 1,414 units.

**Remember:**
- Exponential smoothing needs only the last forecast, the last actual and α.
- Chase strategy changes output with demand; level strategy keeps output steady and uses inventory.
- MRP works from the master schedule and the bill of materials.
- EBQ is larger than EOQ because stock builds up gradually.

## Product Design, Process Selection and Design Thinking

### Product design
Good product design meets customer needs, is easy to make and service, uses standard parts, and controls cost. Tools include concurrent engineering (design and production teams work together), design for manufacture and assembly, modular design, value engineering, and quality function deployment, which translates customer needs into technical features.

### Process design and selection
Process choice depends on volume and variety:
| Process | Volume | Variety | Example |
|---|---|---|---|
| Project | One unit | Very high | Building a bridge |
| Job shop | Low | High | Tool room |
| Batch | Medium | Medium | Bakery, pharma batches |
| Mass or line | High | Low | Two-wheeler assembly |
| Continuous | Very high | Very low | Oil refinery |

Process planning then fixes the sequence of operations, machines, tools and time for each part.

### Product life cycle
Products move through introduction, growth, maturity and decline. Operations change with each stage: flexible small batches at introduction, capacity build-up in growth, cost reduction and standardisation in maturity, and rationalisation in decline.

### Design thinking
Design thinking is a human-centred way to solve problems in five stages: empathise, define, ideate, prototype and test. It encourages quick, cheap prototypes and learning from users before large investments.

**Worked illustration.** A footwear maker plans a new sandal line expected to sell 2,000 pairs a month in many designs. Volume is medium and variety is fairly high, so batch production with flexible lines fits. If one design later sells 50,000 pairs a month, a dedicated line process becomes economical.

**Remember:**
- Volume and variety together decide the process type.
- Concurrent engineering shortens time to market.
- Design thinking starts with empathy for the user, not with the solution.
- Operations strategy changes across the product life cycle.

## Production Planning and Control with Work Study

### Production planning and control
Production planning and control (PPC) decides what to make, how much, when and where, and then makes sure it happens. Its stages are planning, routing (the path of work), scheduling (timing), loading (assigning work to machines), dispatching (releasing orders) and follow-up or expediting.

### Work study
Work study has two parts.
- Method study records and examines the existing way of doing a job to develop an easier and cheaper method. Its steps are select, record, examine, develop, install and maintain. Recording tools include process charts, flow diagrams and string diagrams.
- Work measurement (time study) fixes the time a qualified worker needs for a job at a defined level of performance.

### Standard time
Normal time = observed time × rating factor. Standard time = normal time plus allowances for personal needs, fatigue and delays. Motion study, associated with Frank and Lillian Gilbreth, breaks work into basic motions (therbligs) to remove wasted movement.

**Worked illustration.** Observed time for a task is 10 minutes and the worker is rated at 110%. Normal time is 11 minutes. With allowances of 10% of normal time, standard time is 11 × 1.10, which is 12.1 minutes.

**Remember:**
- Routing is the path; scheduling is the timing; dispatching is the release.
- Method study comes before work measurement.
- Rating converts observed time to normal time.
- Allowances are added to normal time, not to observed time.

## Linear Programming, Transportation and Assignment Models

### Linear programming
Linear programming (LP) allocates limited resources to maximise profit or minimise cost when the objective and constraints are linear. Steps: define decision variables, write the objective function, write the constraints, add non-negativity. Two-variable problems are solved graphically: plot constraints, find the feasible region, and test its corner points. Larger problems use the simplex method. Shadow price shows how much the objective improves if one more unit of a scarce resource is available.

### Transportation problem
This finds the cheapest way to send goods from several sources to several destinations. If total supply equals total demand, the problem is balanced; otherwise a dummy row or column with zero cost is added. An initial solution is found by the north-west corner rule, least cost method or Vogel's approximation method (usually best), and then tested for optimality by the modified distribution (MODI) method. A solution with fewer than m + n − 1 occupied cells is degenerate.

### Assignment problem
This assigns jobs to persons or machines one to one at minimum cost (or maximum profit). The Hungarian method subtracts the row minimum from each row and the column minimum from each column, covers zeros with the fewest lines, and adjusts until the number of lines equals the order of the matrix. Unbalanced problems need a dummy row or column; maximisation problems are first converted by subtracting every value from the largest.

**Worked illustration.** Maximise Z = 30x + 40y subject to 2x + 3y ≤ 120 and 2x + y ≤ 80, with x, y ≥ 0. Corner points: (0, 0) gives 0; (40, 0) gives 1,200; (0, 40) gives 1,600; the intersection of the two lines is found by subtracting the second from the first: 2y = 40, so y = 20 and x = 30, giving 900 + 800 = 1,700. The optimum is x = 30, y = 20, with Z = 1,700.

**Remember:**
- The optimum of a two-variable LP lies at a corner of the feasible region.
- Balance a transportation problem with a dummy before solving.
- A basic feasible transportation solution needs m + n − 1 allocations.
- In the Hungarian method, optimum is reached when lines equal the matrix order.

## Scheduling, Queuing, Simulation, Line Balancing and Lean Operations

### Scheduling and Johnson's rule
For n jobs on two machines in the same order, Johnson's rule minimises total elapsed time: pick the smallest time in the table; if it is on machine 1, place the job as early as possible; if on machine 2, as late as possible; remove the job and repeat.

### Queuing models
In the single-server model with Poisson arrivals at rate λ and exponential service at rate μ (λ < μ):
- utilisation ρ = λ/μ
- average number in system L = λ/(μ − λ)
- average number in queue Lq = λ²/[μ(μ − λ)]
- average time in system W = 1/(μ − λ)
- average time in queue Wq = λ/[μ(μ − λ)]

### Simulation and line balancing
Simulation imitates a system using random numbers (Monte Carlo) when formulas are hard to apply. Line balancing groups tasks into workstations so that each station's work fits within the cycle time:
- cycle time = available production time ÷ required output
- minimum number of stations = total task time ÷ cycle time, rounded up
- line efficiency = total task time ÷ (number of stations × cycle time)

### Lean operations and JIT
Lean operations remove waste (overproduction, waiting, transport, over-processing, inventory, motion and defects). Just-in-time produces and delivers exactly what is needed, when it is needed, using pull systems such as kanban, small lots, quick set-ups, reliable suppliers and preventive maintenance.

**Worked illustration.** Five jobs take (machine 1, machine 2) hours: A (5, 2), B (1, 6), C (9, 7), D (3, 8), E (10, 4). By Johnson's rule: B goes first (1 on M1), A last (2 on M2), D second (3 on M1), E fourth (4 on M2), and C in the middle. Sequence B, D, C, E, A. Machine 1 finishes at 28 hours; machine 2 runs B 1 to 7, D 7 to 15, C 15 to 22, E 23 to 27, A 28 to 30. Total elapsed time is 30 hours.

**Remember:**
- Johnson's rule: smallest on M1 goes front, smallest on M2 goes back.
- Queuing formulas need λ less than μ.
- Cycle time comes from required output, not from the longest task alone.
- JIT is a pull system; kanban cards signal the need.

## Productivity Measurement and Quality Management

### Productivity
Productivity = output ÷ input. Partial measures relate output to one input (labour productivity, material productivity, machine productivity); total factor productivity relates output to all inputs. A productivity index compares current productivity with a base period. Employee productivity improves with training, method study and motivation; material productivity with less scrap and better yield; management productivity with better planning and decision support. Improvement methods include work study, automation, value analysis, kaizen and job enrichment.

### Total quality management
TQM is an organisation-wide approach to continuous improvement aimed at customer satisfaction. The seven basic quality tools are the check sheet, histogram, Pareto chart, cause and effect (fishbone) diagram, scatter diagram, control chart and flow chart (or stratification). The PDCA cycle (plan, do, check, act) drives improvement. Six Sigma aims at very low defect levels using the DMAIC steps.

### ISO standards
ISO 9001 sets requirements for a quality management system; ISO 14001 covers environmental management; ISO 45001 covers occupational health and safety. Certification is given by accredited bodies after audit and is kept by periodic surveillance audits.

**Worked illustration.** Last month 1,000 units were made with 250 labour hours (4 units per hour). This month 1,200 units were made with 280 hours (about 4.286 units per hour). The labour productivity index is 4.286 ÷ 4 × 100, about 107.1, an improvement of about 7.1%.

**Remember:**
- Productivity is about efficiency; production is about volume.
- Pareto chart: a few causes explain most problems.
- PDCA and kaizen mean small, continuous steps.
- ISO 9001 certifies the system, not the product.

## Project Management with PERT and CPM

### Project planning and life cycle
A project is a one-time effort with a defined start, end and objective. Its life cycle has initiation, planning, execution, monitoring and control, and closure. A work breakdown structure divides the project into manageable tasks. Gantt charts show activities as bars against time but do not show dependencies clearly. Software such as MS Project helps with scheduling, resource levelling and tracking.

### CPM
The critical path method uses single time estimates. A forward pass gives the earliest start and finish; a backward pass gives the latest start and finish. Total float = latest start − earliest start. Activities with zero total float form the critical path, the longest path through the network, which fixes project duration. Crashing reduces duration by spending more on critical activities with the lowest cost slope.

### PERT
PERT uses three estimates: optimistic (a), most likely (m) and pessimistic (b).
- expected time te = (a + 4m + b) ÷ 6
- variance = [(b − a) ÷ 6]²
Project variance is the sum of variances on the critical path. The probability of finishing by a target date uses Z = (target − expected duration) ÷ standard deviation.

**Worked illustration.** Activities: A (3 days) and B (4 days) start the project; C (5) follows A; D (2) follows B; E (3) follows both C and D. Path A, C, E takes 11 days; path B, D, E takes 9 days. The critical path is A, C, E with a duration of 11 days. E must start by day 8, so D must finish by day 8 and start by day 6, so B must start by day 2. B's total float is 2 days, and D's is also 2 days.

**Remember:**
- The critical path is the longest path, and its activities have zero float.
- PERT weights the most likely time four times.
- Add variances, not standard deviations, along the path.
- Crash the cheapest critical activity first, and recheck the critical path.

## Maintenance Economics and Spare Parts Management

### Types of maintenance
- Breakdown maintenance: repair after failure. Cheap to plan but costly in lost output and emergencies.
- Preventive maintenance: planned inspection and servicing to prevent failure.
- Routine maintenance: regular minor tasks such as cleaning, lubrication and tightening.
- Predictive or condition-based maintenance uses monitoring (vibration, temperature) to act just before failure.

The best policy minimises the total of maintenance cost and breakdown cost.

### Replacement of machines
For items that deteriorate, replace when the average annual cost is at its minimum, where average annual cost = (capital cost − resale value + cumulative running cost) ÷ number of years. Equivalently, replace when the next year's running cost exceeds the current minimum average cost. For items that fail suddenly (bulbs), group replacement may be cheaper than individual replacement.

### Spare parts management
Spares are classified by value (ABC), criticality (VED: vital, essential, desirable) and movement (FSN: fast, slow, non-moving). Insurance spares for critical machines are kept even if rarely used.

**Worked illustration.** A machine costs ₹1,00,000 with no resale value (assume). Running costs are ₹10,000, ₹15,000, ₹25,000, ₹40,000 and ₹65,000 in years 1 to 5. Average annual cost: year 1 ₹1,10,000; year 2 ₹62,500; year 3 ₹50,000; year 4 ₹47,500; year 5 ₹51,000. The minimum is at year 4, so replace at the end of the fourth year.

**Remember:**
- Breakdown maintenance looks cheap but hides lost output.
- Replace when average annual cost is lowest.
- VED is about criticality; ABC is about value.
- Preventive maintenance is a pillar of JIT and lean.

## Strategy, Vision and Performance Alignment

### Strategy and strategic management
Strategy is the long-term direction and scope of an organisation, which aims at advantage by configuring resources to meet market needs. Strategic management is the process of analysis, formulation, implementation and evaluation. Strategy works at corporate level (which businesses), business level (how to compete) and functional level (how each function supports).

### Vision, mission and culture
Vision describes what the organisation wants to become; mission states its purpose and business; objectives turn these into measurable targets. Strategy must fit the culture, or implementation fails. Objectives of strategic management include long-term survival, competitive advantage, better use of resources and alignment of everyone's effort.

### Organisational genomics and goal alignment
Organisational genomics treats the organisation as having a "DNA" made of building blocks such as decision rights, information flows, motivators and structure. Changing these blocks changes behaviour and performance. Aligning individual and organisational objectives needs clear goals, fair rewards and communication.

### Balanced scorecard and EVA
The balanced scorecard of Kaplan and Norton measures performance from four perspectives: financial, customer, internal business process, and learning and growth. Economic value added (EVA) = net operating profit after tax − (weighted average cost of capital × capital employed). EVA-driven responsibility accounting holds managers responsible for value created above the cost of capital, not just for profit.

**Worked illustration.** A division earns net operating profit after tax of ₹18 crore on capital employed of ₹100 crore, and its cost of capital is 12%. EVA = ₹18 crore − (12% × ₹100 crore) = ₹6 crore. A division with ₹15 crore profit on the same capital would add only ₹3 crore of value, though its profit is still positive.

**Remember:**
- Vision is the destination; mission is the purpose; strategy is the route.
- The balanced scorecard has four perspectives, only one of which is financial.
- EVA charges for all capital, equity included.
- Strategy fails if it clashes with culture.

## Strategic Analysis and Strategic Planning Tools

### Environmental analysis
- PESTEL scans political, economic, social, technological, environmental and legal factors.
- Porter's five forces assess industry attractiveness: rivalry among existing firms, threat of new entrants, threat of substitutes, bargaining power of buyers and bargaining power of suppliers.
- The value chain splits activities into primary (inbound logistics, operations, outbound logistics, marketing and sales, service) and support (firm infrastructure, human resource management, technology development, procurement) to find sources of cost or differentiation advantage.
- SWOC analysis lists internal strengths and weaknesses and external opportunities and challenges, at industry, sector or company level.

### Portfolio analysis and the BCG matrix
The BCG matrix places business units on relative market share (horizontal) and market growth rate (vertical):
| | High relative share | Low relative share |
|---|---|---|
| High growth | Star | Question mark |
| Low growth | Cash cow | Dog |
Cash cows fund question marks and stars; dogs are candidates for divestment.

### Stages and alternatives in strategic planning
Stages: set vision and objectives, analyse the environment and internal capabilities, generate and evaluate options, choose, implement and review. Alternatives include stability, expansion (market penetration, market development, product development and diversification, as in Ansoff's matrix, plus integration, mergers and alliances), retrenchment (turnaround, divestment, liquidation) and combinations. At business level, Porter's generic strategies are cost leadership, differentiation and focus.

**Worked illustration.** A company has a soap brand with a large share of a slowly growing market and a new herbal skincare brand with a small share of a fast-growing market. The soap brand is a cash cow; the skincare brand is a question mark. A sensible plan uses the soap brand's cash to build the skincare brand into a star, or to drop it if share cannot be gained.

**Remember:**
- Five forces judge the industry; the value chain judges the firm.
- In SWOC, strengths and weaknesses are internal, opportunities and challenges external.
- BCG uses relative market share, not absolute share.
- Ansoff: existing or new products crossed with existing or new markets.

## Strategy Formulation and Implementation

### Functional strategies
- Production strategy: capacity, technology, make or buy, quality and flexibility choices.
- Supply chain strategy: efficient (low cost for stable demand) or responsive (speed for uncertain demand).
- Marketing strategy: segmentation, targeting, positioning and the marketing mix.
- Human resource strategy: hiring, training, rewards and culture that support the chosen strategy.

### Structuring for implementation
Structure follows strategy (Chandler). Options include functional, divisional, matrix, network and team structures. Strategic business units (SBUs) group businesses with a distinct mission, competitors and markets, each run with its own strategy and manager.

### Business process re-engineering
BPR, popularised by Hammer and Champy, is the fundamental rethinking and radical redesign of business processes to achieve dramatic improvements in cost, quality, service and speed. It differs from kaizen, which seeks small continuous gains.

### Levels of control and goal congruence
Anthony's framework separates strategic planning (setting goals and policies), management control (making sure resources are used effectively to achieve goals) and task or operational control (making sure specific tasks are done efficiently). Goal congruence exists when managers, acting in their own interest, also act in the organisation's interest; well-designed measures and rewards promote it.

**Worked illustration.** A divisional manager is judged on return on investment. The division earns 20%, the company's cost of capital is 14%, and a new project offers 17%. The manager may reject it because it lowers the division's ROI, though it adds value for the company. This is a goal congruence problem; judging the manager on EVA or residual income would encourage acceptance.

**Remember:**
- Structure follows strategy.
- An SBU has its own mission, market and competitors.
- BPR is radical; kaizen is incremental.
- Poorly chosen measures break goal congruence.

## Digital Strategy and Disruptive Business Models

### Digital transformation
Digital transformation uses technologies such as cloud computing, data analytics, artificial intelligence, mobile platforms and the internet of things to change how a firm creates and delivers value, not just to automate old processes. Sources of advantage include better customer insight, faster decisions, lower transaction costs and new revenue streams.

### Innovation and disruption
Sustaining innovation improves products for existing customers. Disruptive innovation, as described by Clayton Christensen, starts with simpler, cheaper offerings for overlooked customers and then moves up-market, displacing incumbents. Digital business models include platforms that connect buyers and sellers, subscription models, freemium models, on-demand services and the sharing economy. Network effects make platforms more valuable as users grow.

### Digital and social marketing trends
Trends include search engine optimisation, content marketing, social media and influencer marketing, short video, personalisation through data, marketing automation, omnichannel experience, and attention to privacy and data protection. Metrics such as reach, engagement, conversion rate, cost per acquisition and customer lifetime value guide spending.

**Worked illustration.** A study website offers free notes and mock tests to everyone and charges for extra features. This is a freemium model: the free tier builds a large user base cheaply through search and social sharing, and a small share of users converting to paid can fund the service. Its advantage grows if more users attract more contributors and reviews, a network effect.

**Remember:**
- Digital transformation changes the business model, not just the tools.
- Disruption begins at the low end or in new markets.
- Platforms gain from network effects.
- Measure digital marketing by conversion and lifetime value, not reach alone.
