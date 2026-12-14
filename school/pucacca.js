/* II PUC Accountancy: one step-by-step animation per chapter (uses PA helpers) */
(function () {
  const { BL, OR, GR, PK, PU, TE, MU } = AN; const A = window.ANIMS = window.ANIMS || {};
  A['accounting-for-partnership-basic-concepts'] = { title: 'Sharing ₹1,20,000 of profit', steps: [
    { c: 'Profit ₹1,20,000. First the deed\'s appropriations: interest on capital (A ₹30,000, B ₹20,000) and A\'s salary ₹24,000.', d: 5000, f: (t) => PA.bars(t, [{ l: 'Profit', p: [[30, BL, 'Int A'], [20, OR, 'Int B'], [24, PU, 'Salary'], [46, GR, 'Balance']] }], 120, { y0: 60, title: '₹ thousand' }) },
    { c: 'The balance ₹46,000 is shared 3 : 2. A gets ₹27,600 and B ₹18,400.', d: 5000, f: (t) => PA.bars(t, [{ l: 'Balance', p: [[27.6, BL, 'A 27.6'], [18.4, OR, 'B 18.4']] }], 46, { y0: 60 }) },
    { c: 'Totals: A = 30,000 + 24,000 + 27,600 = ₹81,600; B = 20,000 + 18,400 = ₹38,400. They add up to ₹1,20,000.', d: 5000, f: (t) => PA.bars(t, [{ l: 'A', p: [[81.6, BL, '₹81,600']] }, { l: 'B', p: [[38.4, OR, '₹38,400']] }], 120, { y0: 50 }) }] };
  A['admission-of-a-partner'] = { title: 'C joins for 1/5, taken equally', steps: [
    { c: 'A and B share 3 : 2, so A has 6/10 and B 4/10.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Before', p: [[6, BL, 'A 6/10'], [4, OR, 'B 4/10']] }], 10, { y0: 50 }) },
    { c: 'C needs 2/10 (= 1/5). A and B each give up 1/10: sacrificing ratio 1 : 1.', d: 5000, f: (t) => PA.bars(t, [{ l: 'After', p: [[5, BL, 'A 5/10'], [3, OR, 'B 3/10'], [2, GR, 'C 2/10']] }], 10, { y0: 50 }) },
    { c: 'New ratio 5 : 3 : 2. C\'s premium for goodwill goes to A and B in the sacrificing ratio 1 : 1.', d: 5000, f: (t) => PA.flow(t, ['C brings|premium', 'Premium for|Goodwill A/c', 'A and B|1 : 1']) }] };
  A['retirement-death-of-a-partner'] = { title: 'B retires from A, B, C (5 : 3 : 2)', steps: [
    { c: 'Old shares: A 5/10, B 3/10, C 2/10.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Old', p: [[5, BL, 'A'], [3, OR, 'B'], [2, GR, 'C']] }], 10, { y0: 50 }) },
    { c: 'A and C now share 3 : 2, i.e. 6/10 and 4/10. A gains 1/10, C gains 2/10: gaining ratio 1 : 2.', d: 5000, f: (t) => PA.bars(t, [{ l: 'New', p: [[6, BL, 'A 6/10'], [4, GR, 'C 4/10']] }], 10, { y0: 50 }) },
    { c: 'B\'s goodwill ₹18,000 is debited to A ₹6,000 and C ₹12,000, and credited to B.', d: 5000, f: (t) => PA.tacc(t, 'Journal: goodwill on retirement', [['A\'s Capital', '6,000'], ['C\'s Capital', '12,000']], [['B\'s Capital', '18,000']], { tot: '18,000' }) }] };
  A['dissolution-of-partnership-firm'] = { title: 'Building a Realisation Account', steps: [
    { c: 'Transfer book values in: assets on the debit side, outside liabilities on the credit side.', d: 4500, f: (t) => PA.tacc(t, 'Realisation Account', [['Assets', '2,40,000']], [['Creditors', '90,000']]) },
    { c: 'Record what actually happens: cash from assets (credit), creditors paid and expenses (debit).', d: 5500, f: (t) => PA.tacc(1, 'Realisation Account', [['Assets', '2,40,000'], ['Cash: creditors', '84,000'], ['Cash: expenses', '6,000']], [['Creditors', '90,000'], ['Cash: assets', '2,10,000']]) },
    { c: 'Debits ₹3,30,000, credits ₹3,00,000: a realisation loss of ₹30,000 goes to partners\' capitals.', d: 5000, f: (t) => PA.tacc(1, 'Realisation Account', [['Assets', '2,40,000'], ['Cash: creditors', '84,000'], ['Cash: expenses', '6,000']], [['Creditors', '90,000'], ['Cash: assets', '2,10,000'], ['Loss to partners', '30,000']], { tot: '3,30,000' }) }] };
  A['accounting-for-share-capital'] = { title: 'Money on a share, stage by stage', steps: [
    { c: 'A ₹10 share issued at ₹2 premium: ₹3 on application, ₹5 on allotment (with premium), ₹4 on call.', d: 5000, f: (t) => PA.bars(t, [{ l: '₹12', p: [[3, BL, 'App 3'], [5, OR, 'Allot 5'], [4, GR, 'Call 4']] }], 12, { y0: 60 }) },
    { c: 'Of the ₹5 allotment, ₹3 is capital and ₹2 goes to Securities Premium.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Allotment', p: [[3, OR, 'Capital 3'], [2, PU, 'Premium 2']] }], 5, { y0: 60 }) },
    { c: 'If the call is not paid, the share can be forfeited: Share Forfeiture gets the capital already received.', d: 5000, f: (t) => PA.flow(t, ['Call|unpaid', 'Forfeit|shares', 'Credit money|received', 'Gain to|Capital Reserve'], { per: 2 }) }] };
  A['issue-and-redemption-of-debentures'] = { title: 'Discount now, premium later', steps: [
    { c: 'A ₹100 debenture issued at 5% discount: the company receives ₹95.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Issue', p: [[95, BL, '₹95 cash'], [5, RD(), '₹5']] }], 110, { y0: 60 }) },
    { c: 'It is redeemable at 10% premium: the company will repay ₹110.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Redeem', p: [[100, BL, 'Face ₹100'], [10, OR, '₹10']] }], 110, { y0: 60 }) },
    { c: 'Loss on issue = discount ₹5 + premium ₹10 = ₹15 per debenture, written off over its life.', d: 5000, f: (t) => PA.calc(t, ['Discount on issue = ₹5', 'Premium on redemption = ₹10', 'Loss on issue = ₹15 per debenture']) }] };
  function RD() { return '#e03131'; }
  A['financial-statements-of-a-company'] = { title: 'Where does it go in Schedule III?', steps: [
    { c: 'Equity and Liabilities come first: shareholders\' funds, non-current liabilities, current liabilities.', d: 5000, f: (t) => PA.flow(t, ['Shareholders\'|funds', 'Non-current|liabilities', 'Current|liabilities']) },
    { c: 'Then Assets: non-current assets, then current assets.', d: 4500, f: (t) => PA.flow(t, ['Non-current|assets', 'Current|assets'], { per: 2 }) },
    { c: 'Sort: trade receivables → current assets; 5-year loan → long-term borrowings; goodwill → intangible assets.', d: 5500, f: (t) => PA.table(t, ['Item', 'Head'], [['Trade receivables', 'Current assets'], ['5-year bank loan', 'Long-term borrowings'], ['Goodwill', 'Intangible assets'], ['Loose tools', 'Inventories']], { cw: [150, 180] }) }] };
  A['analysis-of-financial-statements'] = { title: 'Comparative statement in action', steps: [
    { c: 'Revenue grows from ₹4,00,000 to ₹5,00,000: +25%.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Revenue Y1', p: [[4, BL, '4.0 L']] }, { l: 'Revenue Y2', p: [[5, BL, '5.0 L']] }], 6, { y0: 40 }) },
    { c: 'Expenses grow from ₹2,40,000 to ₹3,30,000: +37.5%, faster than revenue.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Expenses Y1', p: [[2.4, OR, '2.4 L']] }, { l: 'Expenses Y2', p: [[3.3, OR, '3.3 L']] }], 6, { y0: 40 }) },
    { c: 'So expenses take a bigger slice of revenue: 60% → 66%. The margin is shrinking.', d: 5000, f: (t) => PA.table(t, ['', 'Year 1', 'Year 2', 'Change'], [['Revenue', '4,00,000', '5,00,000', '+25%'], ['Expenses', '2,40,000', '3,30,000', '+37.5%'], ['Expenses % revenue', '60%', '66%', '↑']], { cw: [140, 60, 60, 70], hl: 2 }) }] };
  A['accounting-ratios'] = { title: 'Current ratio vs quick ratio', steps: [
    { c: 'Current assets ₹6,00,000 against current liabilities ₹3,00,000: current ratio 2 : 1.', d: 4500, f: (t) => PA.bars(t, [{ l: 'Current assets', p: [[6, BL, '6.0 L']] }, { l: 'Current liab.', p: [[3, OR, '3.0 L']] }], 6.5, { y0: 50 }) },
    { c: 'Take out inventory ₹1,50,000 and prepaid ₹30,000: quick assets ₹4,20,000.', d: 5000, f: (t) => PA.bars(t, [{ l: 'Current assets', p: [[4.2, GR, 'Quick 4.2 L'], [1.5, MU, 'Inv'], [0.3, PK, '']] }], 6.5, { y0: 60 }) },
    { c: 'Quick ratio = 4,20,000 ÷ 3,00,000 = 1.4 : 1.', d: 4500, f: (t) => PA.calc(t, ['Quick assets = 6,00,000 − 1,50,000 − 30,000', '= 4,20,000', 'Quick ratio = 4,20,000 ÷ 3,00,000 = 1.4 : 1']) }] };
  A['cash-flow-statement'] = { title: 'From profit to operating cash', steps: [
    { c: 'Start with net profit before tax: ₹2,00,000.', d: 4000, f: (t) => PA.calc(t, ['Net profit before tax', '₹2,00,000']) },
    { c: 'Add back depreciation (no cash left) and take out the gain on sale (it belongs to investing).', d: 5000, f: (t) => PA.calc(t, ['2,00,000', '+ depreciation 30,000', '− gain on sale 10,000', '= ₹2,20,000 before working capital']) },
    { c: 'Receivables rose by ₹25,000: cash not yet collected, so subtract. Cash generated = ₹1,95,000.', d: 5000, f: (t) => PA.calc(t, ['2,20,000', '− increase in receivables 25,000', 'Cash generated = ₹1,95,000']) }] };
})();
