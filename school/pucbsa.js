/* II PUC Business Studies: one step-by-step animation per chapter (uses PA helpers) */
(function () {
  const { BL, OR, GR, PK, PU, TE, MU } = AN; const A = window.ANIMS = window.ANIMS || {};
  const F = (items, o) => (t) => PA.flow(t, items, o);
  A['nature-and-significance-of-management'] = { title: 'Effective vs efficient', steps: [
    { c: 'Goal: 1,000 units. Firm X makes all 1,000 but spends ₹6 lakh where ₹4 lakh was enough: effective, not efficient.', d: 5500, f: (t) => PA.bars(t, [{ l: 'Output', p: [[100, GR, '1,000 ✓']] }, { l: 'Cost', p: [[66.7, BL, '₹4 L needed'], [33.3, '#e03131', '₹2 L waste']] }], 100, { y0: 50 }) },
    { c: 'Firm Y spends only ₹3 lakh but makes 700 units: efficient, not effective.', d: 5000, f: (t) => PA.bars(t, [{ l: 'Output', p: [[700, OR, '700 of 1,000']] }], 1000, { y0: 70 }) },
    { c: 'Good management achieves both: the target, at the lowest reasonable cost.', d: 4500, f: F(['Goal|achieved', '+', 'Minimum|cost', '=', 'Well|managed'], { per: 5, bw: 58 }) }] };
  A['principles-of-management'] = { title: 'Unity of command', steps: [
    { c: 'Unity of command: each worker gets orders from one boss only.', d: 4500, f: F(['Supervisor', 'Worker'], { per: 2 }) },
    { c: 'Two bosses giving different orders to the same worker cause confusion: the principle is violated.', d: 5000, f: F(['Boss A: pack|blue boxes', 'Worker|confused', 'Boss B: pack|red boxes']) },
    { c: 'Taylor\'s functional foremanship deliberately has 8 bosses for a worker, which goes against Fayol\'s unity of command.', d: 5500, f: F(['Route clerk', 'Instruction|card clerk', 'Time & cost|clerk', 'Disciplinarian', 'Speed boss', 'Gang boss', 'Repair boss', 'Inspector'], { per: 4, bw: 76 }) }] };
  A['business-environment'] = { title: 'Five forces around a business', steps: [
    { c: 'A business sits inside economic, social, technological, political and legal forces.', d: 5500, f: F(['Economic', 'Social', 'Technological', 'Political', 'Legal', 'Business'], { per: 3 }) },
    { c: 'Classify a change by its source: interest rates rise → economic; new labelling law → legal; online grocery → technological.', d: 6000, f: (t) => PA.table(t, ['Change', 'Dimension'], [['Interest rates rise', 'Economic'], ['Health awareness grows', 'Social'], ['Online grocery booms', 'Technological'], ['New labelling law', 'Legal']], { cw: [180, 150] }) },
    { c: '1991: Liberalisation, Privatisation, Globalisation changed India\'s economic environment.', d: 5000, f: F(['Liberalisation|(fewer licences)', 'Privatisation|(smaller public sector)', 'Globalisation|(open to world)'], { bw: 104 }) }] };
  A['planning'] = { title: 'The planning process', steps: [
    { c: 'Planning moves step by step from goals to follow-up.', d: 7000, f: F(['Set|objectives', 'Develop|premises', 'Identify|alternatives', 'Evaluate', 'Select', 'Implement', 'Follow up'], { per: 4, bw: 76 }) },
    { c: 'Different kinds of plans, from broad to specific.', d: 6000, f: (t) => PA.table(t, ['Plan', 'Example'], [['Objective', 'Sales +10%'], ['Strategy', 'Enter 3 states'], ['Policy', 'Approved suppliers only'], ['Procedure', 'Steps to process an order'], ['Rule', 'No smoking'], ['Budget', 'Plan in ₹ numbers']], { cw: [110, 220] }) }] };
  A['organising'] = { title: 'Functional vs divisional', steps: [
    { c: 'Functional structure: departments by function under one head.', d: 5000, f: F(['CEO', 'Production', 'Marketing', 'Finance'], { per: 4, bw: 76 }) },
    { c: 'Divisional structure: one division per product, each with its own functions.', d: 5000, f: F(['CEO', 'Footwear|division', 'Apparel|division', 'Accessories|division'], { per: 4, bw: 76 }) },
    { c: 'Delegation: authority flows down, accountability flows up — and accountability cannot be delegated.', d: 5500, f: F(['Manager|(authority ↓)', 'Subordinate|(responsibility)', 'Reports back|(accountable ↑)']) }] };
  A['staffing'] = { title: 'From vacancy to productive employee', steps: [
    { c: 'Staffing moves through these steps.', d: 7000, f: F(['Estimate|need', 'Recruit', 'Select', 'Place and|orient', 'Train', 'Appraise', 'Promote|and pay'], { per: 4, bw: 76 }) },
    { c: 'Recruitment widens the pool (positive); selection narrows it to the best (negative).', d: 5000, f: (t) => PA.bars(t, [{ l: 'Applicants', p: [[200, BL, '200 applied']] }, { l: 'Shortlisted', p: [[40, OR, '40']] }, { l: 'Selected', p: [[5, GR, '']] }], 200, { y0: 40 }) }] };
  A['directing'] = { title: 'Maslow\'s ladder of needs', steps: [
    { c: 'People satisfy needs from the bottom up.', d: 6500, f: (t) => PA.bars(t, [{ l: 'Self-actualise', p: [[20, PU, '']] }, { l: 'Esteem', p: [[40, PK, '']] }, { l: 'Belonging', p: [[60, GR, '']] }, { l: 'Safety', p: [[80, OR, '']] }, { l: 'Physiological', p: [[100, BL, '']] }], 100, { y0: 18, h: 26, gap: 14 }) },
    { c: 'A satisfied need no longer motivates: offer the next level (recognition, growth) to keep people motivated.', d: 5000, f: F(['Pay covers|basic needs', 'Job security|→ safety', 'Recognition|→ esteem']) }] };
  A['controlling'] = { title: 'Checking against the standard', steps: [
    { c: 'Standard: resolve 90% of complaints within 48 hours.', d: 4000, f: (t) => PA.bars(t, [{ l: 'Standard', p: [[90, BL, '90%']] }], 100, { y0: 60 }) },
    { c: 'Actual: 78%. Deviation: 12 percentage points.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Standard', p: [[90, BL, '90%']] }, { l: 'Actual', p: [[78, OR, '78%']] }], 100, { y0: 40 }) },
    { c: 'Analyse the cause and correct it.', d: 6000, f: F(['Set|standards', 'Measure', 'Compare', 'Analyse', 'Correct'], { per: 5, bw: 60 }) }] };
  A['financial-management'] = { title: 'Trading on equity', steps: [
    { c: 'The firm earns 15% on ₹100 of borrowed money and pays 10% interest.', d: 5000, f: (t) => PA.bars(t, [{ l: 'Earned', p: [[15, GR, '₹15']] }, { l: 'Interest', p: [[10, OR, '₹10']] }], 20, { y0: 50 }) },
    { c: 'The extra ₹5 goes to shareholders: favourable trading on equity. If ROI fell below 10%, debt would hurt them.', d: 5500, f: (t) => PA.calc(t, ['ROI 15% − interest 10%', '= 5% extra for shareholders', 'Works only when ROI > interest rate']) }] };
  A['marketing'] = { title: 'Channels of distribution', steps: [
    { c: 'Zero level: manufacturer sells directly to the customer.', d: 4000, f: F(['Manufacturer', 'Customer'], { per: 2 }) },
    { c: 'One level: through a retailer.', d: 4000, f: F(['Manufacturer', 'Retailer', 'Customer']) },
    { c: 'Two level: wholesaler and retailer. Three level adds an agent.', d: 5000, f: F(['Manufacturer', 'Wholesaler', 'Retailer', 'Customer'], { per: 4, bw: 76 }) }] };
  A['consumer-protection'] = { title: 'Where to file a complaint', steps: [
    { c: 'The value of goods or services paid decides the forum (2021 rules).', d: 6000, f: (t) => PA.table(t, ['Value paid', 'Forum'], [['Up to ₹50 lakh', 'District Commission'], ['₹50 lakh to ₹2 crore', 'State Commission'], ['Above ₹2 crore', 'National Commission']], { cw: [160, 170] }) },
    { c: 'Appeals go up the ladder: District → State → National → Supreme Court.', d: 5500, f: F(['District', 'State', 'National', 'Supreme|Court'], { per: 4, bw: 76 }) }] };
})();
