"""Karnataka II PUC Accountancy (30): theory lessons. Original explanations by A2Z Prep."""
from schoollib import *

RD = '#e03131'
L = {}

APPROP = fig(340, 190, f'''<g font-size="12"><text x="170" y="18" text-anchor="middle" font-weight="700">Profit and Loss Appropriation Account</text>
<path d="M20 28H320M170 28V180" stroke="currentColor" stroke-width="2"/><text x="90" y="44" text-anchor="middle" fill="{BL}">Dr (what goes out)</text><text x="250" y="44" text-anchor="middle" fill="{OR}">Cr (what comes in)</text>
<text x="26" y="68">Interest on capital</text><text x="26" y="90">Partner's salary / commission</text><text x="26" y="112">Transfer to reserve</text><text x="26" y="134" fill="{GR}" font-weight="700">Profit shared in ratio</text>
<text x="176" y="68">Net profit (from P&amp;L)</text><text x="176" y="90">Interest on drawings</text></g>''', 'Layout of a Profit and Loss Appropriation Account',
             'Appropriations come out of net profit on the debit side; interest on drawings is added on the credit side. Whatever is left is shared in the profit-sharing ratio.')

L['accounting-for-partnership-basic-concepts'] = ('A partnership deed sets the rules; if it is silent, the Partnership Act 1932 fills the gaps.', lesson(
    'Partners share profits under the deed; if the deed is silent, the Indian Partnership Act 1932 applies: equal shares, no interest on capital, no salary, and 6% a year on a partner\'s loan.',
    [p('<b>What a partnership is.</b> Section 4 of the Indian Partnership Act 1932 defines partnership as the relation between persons who have agreed to share the profits of a business carried on by all or any of them acting for all. Its features: two or more persons, an agreement, a lawful business, sharing of profit and <i>mutual agency</i> (each partner is an agent of the others).'),
     p('<b>The partnership deed.</b> A written agreement that records the profit-sharing ratio, capital, interest on capital and drawings, salaries and commission, and the rules for admission, retirement and dissolution. It is the first thing to apply in any question.'),
     p('<b>When the deed is silent</b> (Section 13 of the Act): profits and losses are shared <b>equally</b>; <b>no</b> interest on capital; <b>no</b> interest on drawings; <b>no</b> salary or commission to any partner; interest on a partner\'s <b>loan</b> to the firm is allowed at <b>6% a year</b>.'),
     p('<b>Capital accounts.</b> Under the <i>fixed capital</i> method the capital account changes only for fresh capital or withdrawal of capital, and all routine items (interest, salary, drawings, share of profit) go to a separate <i>current account</i>. Under the <i>fluctuating capital</i> method everything goes to the capital account, so its balance changes every year.'),
     APPROP,
     p('<b>Interest on drawings</b> is charged on the average period the money was out. If equal amounts are drawn every month: at the <i>beginning</i> of each month, average period 6½ months; in the <i>middle</i>, 6 months; at the <i>end</i>, 5½ months (for a 12-month year).'),
     p('<b>Guarantee of profit.</b> If a partner is guaranteed a minimum profit and his share falls short, the deficiency is borne by the guaranteeing partner(s) in the agreed ratio. <b>Past adjustments</b> (an item omitted in earlier years) are corrected through partners\' capital or current accounts, without reopening old accounts.')],
    ['Deed first; Act only when the deed is silent.', 'Silent deed: equal shares, no interest on capital or drawings, no salary, 6% on partner\'s loan.', 'Interest on a partner\'s loan is a charge against profit (P&L account), not an appropriation.', 'Fixed capital: two accounts per partner; fluctuating: one.', 'Interest on drawings is income of the firm: credit side of the appropriation account.'],
    ['Interest on drawings = total drawings × rate × average months ÷ 12', 'Equal monthly drawings: beginning 6½, middle 6, end 5½ months'],
    ('A and B share profits 3:2 with capitals ₹3,00,000 and ₹2,00,000. Interest on capital 10% a year; A gets a salary of ₹24,000. Profit is ₹1,20,000. Find each partner\'s share.',
     'Interest on capital: A ₹30,000, B ₹20,000.', 'Balance = 1,20,000 − 30,000 − 20,000 − 24,000 = ₹46,000.', 'Shared 3:2: A ₹27,600, B ₹18,400.',
     'Total: A = 30,000 + 24,000 + 27,600 = <b>₹81,600</b>; B = 20,000 + 18,400 = <b>₹38,400</b>.'),
    ['Allowing interest on capital when the deed is silent.', 'Debiting interest on a partner\'s loan in the appropriation account instead of the Profit and Loss account.', 'Using 6 months for drawings made at the beginning of each month (it is 6½).']))

L['admission-of-a-partner'] = ('A new partner buys a share of future profits, so the old partners sacrifice and are paid for goodwill.', lesson(
    'On admission, work out the new ratio and the sacrificing ratio, compensate the old partners for goodwill in the sacrificing ratio, revalue assets and liabilities, and divide past reserves in the old ratio.',
    [p('<b>New and sacrificing ratio.</b> Sacrifice = old share − new share. Read carefully how the new partner gets his share: in the old ratio (then the sacrificing ratio equals the old ratio), equally from the old partners, or in a stated proportion.'),
     flowfig(['New|ratio', 'Sacrificing|ratio', 'Goodwill', 'Revaluation', 'Reserves', 'Capitals'], None, 'Order of steps on admission', 'A reliable order for any admission question: ratios, then goodwill, revaluation, reserves, and finally capital adjustment.', bw=52),
     p('<b>Goodwill.</b> The value of the firm\'s reputation and earning power. Methods: <i>average profit</i> (average profit × years\' purchase), <i>super profit</i> (super profit = average profit − normal profit; goodwill = super profit × years\' purchase) and <i>capitalisation</i> (capitalised value of average profit − capital employed). Under AS 26 only purchased goodwill is shown in the books, so the incoming partner\'s share of goodwill is given to the sacrificing partners in the <b>sacrificing ratio</b>.'),
     p('<b>Premium for goodwill.</b> If brought in cash: Cash Dr; To Premium for Goodwill A/c; then Premium for Goodwill Dr; To sacrificing partners\' capital A/cs. If not brought in cash: new partner\'s capital (or current) A/c Dr; To sacrificing partners\' capital A/cs.'),
     p('<b>Revaluation Account.</b> Increases in assets and decreases in liabilities are gains (credit); decreases in assets and increases in liabilities are losses (debit). The profit or loss is shared by the <b>old partners in the old ratio</b>. Reserves and accumulated profits also go to old partners in the old ratio; accumulated losses are debited to them.'),
     p('<b>Capital adjustment.</b> If capitals are to be in the new ratio, find total capital from the new partner\'s capital and share, then work out each old partner\'s required capital; the difference is brought in or withdrawn in cash (or put to current accounts).')],
    ['Sacrifice = old share − new share.', 'Goodwill to sacrificing partners in the sacrificing ratio.', 'Revaluation profit, reserves and accumulated profits belong to old partners in the old ratio.', 'Only purchased goodwill appears in the balance sheet (AS 26).'],
    ['Goodwill (super profit) = (average profit − normal profit) × years\' purchase', 'Normal profit = capital employed × normal rate ÷ 100', 'New partner\'s premium = firm\'s goodwill × his share'],
    ('A and B share 3:2. C is admitted for 1/5 share, taken equally from A and B. Find the new and sacrificing ratios.',
     'Each gives 1/10 of the firm to C.', 'A = 3/5 − 1/10 = 1/2; B = 2/5 − 1/10 = 3/10; C = 1/5.', 'New ratio = 5/10 : 3/10 : 2/10 = <b>5 : 3 : 2</b>.', 'Sacrificing ratio = 1/10 : 1/10 = <b>1 : 1</b>.'),
    ['Crediting goodwill premium to old partners in the old ratio when the sacrificing ratio is different.', 'Giving the new partner a share of revaluation profit or reserves.', 'Forgetting that a decrease in a liability is a gain.']))

L['retirement-death-of-a-partner'] = ('When a partner leaves, the remaining partners gain his share, pay him for goodwill and settle his account.', lesson(
    'On retirement or death, find the gaining ratio, credit the outgoing partner with his share of goodwill (debited to gaining partners), revalue, share reserves in the old ratio and settle the amount due.',
    [p('<b>Gaining ratio.</b> Gain = new share − old share, for each continuing partner. If no new ratio is given, the continuing partners keep their old relative ratio, and the gaining ratio equals their old ratio.'),
     p('<b>Goodwill.</b> The retiring partner\'s share of goodwill is credited to his capital account and debited to the gaining partners in the <b>gaining ratio</b>. Any goodwill already in the books is first written off among all partners (including the retiring one) in the old ratio.'),
     p('<b>Revaluation and reserves.</b> As on admission, but now all partners, including the outgoing partner, share revaluation profit or loss, reserves and accumulated profits in the <b>old ratio</b>.'),
     p('<b>Amount due.</b> Capital + share of goodwill + share of revaluation profit and reserves + interest on capital, salary and share of current year\'s profit (if any) − drawings and interest on drawings. It is paid in cash or transferred to the retiring partner\'s loan account (paid in instalments with interest).'),
     p('<b>Death of a partner.</b> The same steps, but the amount is paid to the <b>executors</b>. His share of profit from the last balance sheet date to the date of death is estimated on a <i>time basis</i> (last year\'s profit × months ÷ 12) or a <i>turnover basis</i> (sales to date × profit rate), and debited to a Profit and Loss Suspense Account.')],
    ['Gaining ratio = new share − old share.', 'Goodwill: debit gainers, credit the outgoing partner.', 'Revaluation and reserves: all old partners in the old ratio.', 'Death: profit to date of death through P&L Suspense; balance to executors.'],
    ['Share of profit till death (time basis) = last year\'s profit × months ÷ 12 × his share'],
    ('A, B and C share 5:3:2. B retires; A and C will share 3:2. Firm\'s goodwill ₹60,000. Find the gaining ratio and the goodwill entry.',
     'A gains 3/5 − 5/10 = 1/10; C gains 2/5 − 2/10 = 2/10.', 'Gaining ratio = <b>1 : 2</b>.', 'B\'s share of goodwill = 60,000 × 3/10 = ₹18,000.', 'A\'s Capital Dr ₹6,000; C\'s Capital Dr ₹12,000; To B\'s Capital ₹18,000.'),
    ['Using the sacrificing ratio for goodwill on retirement.', 'Leaving the retiring partner out of reserves and revaluation.', 'Forgetting interest on the outstanding loan balance to the retiring partner.']))

REAL = fig(340, 180, f'''<g font-size="12"><text x="170" y="18" text-anchor="middle" font-weight="700">Realisation Account</text><path d="M20 28H320M170 28V170" stroke="currentColor" stroke-width="2"/>
<text x="26" y="50">Assets (book value)</text><text x="26" y="72">Liabilities paid off</text><text x="26" y="94">Realisation expenses</text><text x="26" y="140" fill="{GR}">Profit to partners</text>
<text x="176" y="50">Liabilities (book value)</text><text x="176" y="72">Cash from assets sold</text><text x="176" y="94">Assets taken by partners</text><text x="176" y="140" fill="{RD}">Loss to partners</text></g>''',
           'Layout of a Realisation Account', 'Book values are transferred in, actual cash flows are recorded, and the difference is realisation profit or loss for the partners.')

L['dissolution-of-partnership-firm'] = ('On dissolution the firm closes: assets are sold, liabilities paid, and partners settled through a Realisation Account.', lesson(
    'Dissolution of the firm ends the business; a Realisation Account shows the profit or loss on selling assets and paying liabilities, and partners\' accounts are then settled in cash.',
    [p('<b>Dissolution of partnership vs dissolution of firm.</b> A change in the relationship (admission, retirement) dissolves the <i>partnership</i>, but the firm continues. Dissolution of the <i>firm</i> closes the business. It happens by agreement, compulsorily (e.g. insolvency of all or all but one partner, business becoming unlawful), on notice in a partnership at will, on certain contingencies, or by court order.'),
     REAL,
     p('<b>Entries.</b> Transfer all assets (except cash/bank and fictitious assets) to the debit and outside liabilities to the credit of Realisation Account. Record cash from assets sold (credit), liabilities paid (debit), expenses (debit), and assets taken over by partners (credit, debit the partner). Unrecorded assets sold are credited; unrecorded liabilities paid are debited.'),
     p('<b>Order of payment (Section 48).</b> Outside creditors first; then partners\' loans (advances); then partners\' capitals; any surplus is shared in the profit ratio. Losses are met first from profits, then capital, then partners personally.'),
     p('<b>Closing.</b> Accumulated profits and reserves go to partners\' capitals in the profit ratio; fictitious assets (e.g. accumulated loss) are debited. Realisation profit or loss is transferred to capitals. Finally partners bring in or receive cash so that the Cash/Bank Account closes.')],
    ['Realisation Account uses book values in and actual amounts out.', 'Partner\'s loan is paid before capitals but after outsiders.', 'Asset taken by a partner: debit his capital, credit Realisation.', 'Cash account must close with nil balance.'],
    ['Realisation profit = credits (liabilities transferred + cash from assets + assets taken) − debits (assets transferred + liabilities paid + expenses)'],
    ('Assets of ₹2,40,000 and creditors of ₹90,000 are transferred. Assets realise ₹2,10,000, creditors are paid ₹84,000 and expenses are ₹6,000. Find realisation profit or loss.',
     'Debits: 2,40,000 + 84,000 + 6,000 = ₹3,30,000.', 'Credits: 90,000 + 2,10,000 = ₹3,00,000.', 'Debit exceeds credit by ₹30,000: <b>realisation loss ₹30,000</b>, shared in the profit ratio.'),
    ['Transferring cash or partner\'s loan to the Realisation Account.', 'Crediting a liability paid instead of debiting it.', 'Paying capitals before partners\' loans.']))

SHARES = fig(340, 150, f'''<g font-size="12">{''.join(f'<rect x="{20 + i * 12}" y="{30 + i * 22}" width="{300 - i * 24}" height="18" rx="4" fill="{c}" fill-opacity=".25" stroke="{c}"/><text x="{170}" y="{43 + i * 22}" text-anchor="middle">{t}</text>' for i, (t, c) in enumerate([('Authorised capital (maximum allowed)', BL), ('Issued capital (offered to public)', OR), ('Subscribed capital (taken up)', GR), ('Called-up capital (asked for)', PK), ('Paid-up capital (actually received)', PU)]))}</g>''',
             'Nested kinds of share capital', 'Each kind is part of the one above: authorised ⊇ issued ⊇ subscribed ⊇ called-up ⊇ paid-up.')

L['accounting-for-share-capital'] = ('A company raises capital by issuing shares; money comes in stages and may be forfeited if calls are unpaid.', lesson(
    'Shares are issued at par or at a premium, money is received on application, allotment and calls; oversubscription is handled by rejection or pro-rata allotment, and unpaid shares may be forfeited and reissued.',
    [SHARES,
     p('<b>Issue of shares.</b> Money is received in instalments: application, allotment and calls. Each stage has two entries: the amount due (Share Allotment Dr; To Share Capital) and the receipt (Bank Dr; To Share Allotment). A <b>premium</b> is credited to the Securities Premium Account, usually with allotment; Section 52 of the Companies Act 2013 restricts its use (e.g. fully paid bonus shares, writing off preliminary expenses or discount on debentures, buy-back). Shares cannot be issued at a discount, except sweat equity shares (Section 53).'),
     p('<b>Oversubscription.</b> When applications exceed shares offered, the company rejects some (money refunded) and/or makes <b>pro-rata</b> allotment; excess application money is adjusted against allotment (and calls, if the terms allow) and any balance refunded.'),
     p('<b>Calls in arrears and in advance.</b> Unpaid calls go to Calls-in-Arrears Account (shown as a deduction from called-up capital). Money received before it is called is Calls-in-Advance (a liability). Under Table F, interest may be charged up to 10% a year on arrears and paid up to 12% on advances, if the articles allow.'),
     p('<b>Forfeiture.</b> Share Capital Dr (called-up amount); To unpaid calls; To Share Forfeiture (amount received on capital). If the premium has been received, Securities Premium stays; if unpaid, the premium credited earlier is debited back. <b>Reissue</b> may be at a discount up to the forfeited amount; the balance of forfeiture on reissued shares is a <b>capital reserve</b>.'),
     p('<b>Balance sheet.</b> Share capital is shown under Shareholders\' Funds, with details in the Notes to Accounts (authorised, issued, subscribed and fully paid, subscribed but not fully paid, less calls in arrears, add forfeited shares).')],
    ['Two entries for each stage: amount due and amount received.', 'Premium goes to Securities Premium, not Share Capital.', 'Forfeiture credit = capital money received (not premium).', 'Gain on reissue transferred to Capital Reserve.'],
    ['Forfeited amount per share − discount on reissue = capital reserve per reissued share'],
    ('100 shares of ₹10 (₹8 called up) are forfeited: ₹5 per share was received on capital; the ₹1 premium due on allotment was unpaid. Find the forfeiture credit.',
     'Share Capital is debited with the called-up ₹8 × 100 = ₹800.', 'Unpaid premium (₹100) is reversed by debiting Securities Premium.', 'Share Forfeiture is credited with capital received: 100 × ₹5 = <b>₹500</b>.'),
    ['Crediting Share Capital with premium.', 'Including unpaid premium in Share Forfeiture.', 'Transferring all forfeiture to Capital Reserve even when only some shares are reissued.']))

L['issue-and-redemption-of-debentures'] = ('Debentures are borrowed money: issued at par, premium or discount and repaid (redeemed) at par or premium.', lesson(
    'A debenture acknowledges a debt; it carries fixed interest, can be issued at par, premium or discount and redeemed at par or premium, and any loss on issue is written off.',
    [p('<b>Debentures vs shares.</b> Debenture holders are creditors who receive fixed interest whether or not there is profit, and are repaid on redemption; shareholders are owners who get dividends from profit and have voting rights.'),
     T([['At par', 'At par', 'Bank Dr; To Debentures'], ['At discount', 'At par', 'Bank Dr, Discount on Issue Dr; To Debentures'], ['At par', 'At premium', 'Bank Dr, Loss on Issue Dr; To Debentures, To Premium on Redemption'], ['At premium', 'At par', 'Bank Dr; To Debentures, To Securities Premium']], ['Issued', 'Redeemable', 'Entry (in short)']),
     p('<b>Loss on issue.</b> Discount on issue and premium payable on redemption are a capital loss. Write them off first from Securities Premium, and any balance from the Statement of Profit and Loss, over the life of the debentures.'),
     p('<b>Other issues.</b> Debentures may be issued to vendors for assets (consideration other than cash) or as <b>collateral security</b> for a loan (shown as a note under the loan, or recorded with Debentures Suspense Account). Interest on debentures is a charge against profit, after deducting tax at source as applicable.'),
     p('<b>Redemption.</b> Debentures may be redeemed in a lump sum at maturity, in instalments, by purchase in the open market or by conversion into shares. The Companies Act and Rules require a Debenture Redemption Reserve in certain cases; follow your textbook for the current requirement.')],
    ['Debenture holders are creditors; interest is a charge, not an appropriation.', 'Premium on redemption is a liability recorded at the time of issue.', 'Loss on issue written off from Securities Premium first.'],
    ['Interest = face value × rate (not issue price)'],
    ('A company issues 1,000 10% debentures of ₹100 at a 5% discount, redeemable at a 10% premium. Pass the issue entry.',
     'Bank = 1,000 × ₹95 = ₹95,000. Debentures = ₹1,00,000. Premium on redemption = ₹10,000.', 'Loss on issue = discount ₹5,000 + premium ₹10,000 = ₹15,000.',
     '<b>Bank Dr 95,000; Loss on Issue of Debentures Dr 15,000; To 10% Debentures 1,00,000; To Premium on Redemption 10,000.</b>', 'Annual interest = 10% of ₹1,00,000 = ₹10,000.'),
    ['Calculating interest on the issue price.', 'Recording premium on redemption only at maturity.', 'Treating debenture interest as an appropriation of profit.']))

L['financial-statements-of-a-company'] = ('A company presents its Balance Sheet and Statement of Profit and Loss in the format of Schedule III to the Companies Act 2013.', lesson(
    'Schedule III (Division I) fixes the vertical format: Equity and Liabilities, then Assets, with current and non-current items separated using the 12-month or operating-cycle test.',
    [T([['I. Equity and Liabilities', '1 Shareholders\' funds (share capital, reserves and surplus); 2 Share application money pending allotment; 3 Non-current liabilities (long-term borrowings, etc.); 4 Current liabilities (short-term borrowings, trade payables, other current liabilities, short-term provisions)'],
        ['II. Assets', '1 Non-current assets (property, plant and equipment and intangible assets; non-current investments; long-term loans and advances; other non-current assets); 2 Current assets (current investments, inventories, trade receivables, cash and cash equivalents, short-term loans and advances, other current assets)']], ['Part', 'Main heads']),
     p('<b>Current or non-current?</b> An item is current if it is expected to be realised or settled within the company\'s operating cycle or within 12 months of the balance sheet date, or held mainly for trading. Example: the part of a long-term loan repayable in the next 12 months is shown under "Other current liabilities" (current maturities of long-term debt).'),
     p('<b>Statement of Profit and Loss.</b> Revenue from operations + other income = total income; less expenses (cost of materials consumed, purchases of stock-in-trade, changes in inventories, employee benefit expense, finance costs, depreciation and amortisation, other expenses) = profit before tax; less tax = profit for the period.'),
     p('<b>Notes to accounts.</b> Details of each head (e.g. share capital, reserves) are given in notes, and the main statements show only totals with note numbers.'),
     p('<b>Limitations.</b> Financial statements record historical costs, ignore non-money factors (staff skill, brand), involve estimates, and can be window-dressed.')],
    ['Balance sheet order: Equity and Liabilities first, then Assets.', 'Current = within 12 months or the operating cycle.', 'Interest on borrowings goes under finance costs.', 'Calls in arrears reduce subscribed capital in the notes.'],
    None,
    ('Classify: (a) 90-day trade receivables, (b) a 5-year bank loan, (c) goodwill, (d) loose tools.',
     '(a) Current assets: trade receivables.', '(b) Non-current liabilities: long-term borrowings (any part due within 12 months goes to current liabilities).', '(c) Non-current assets: intangible assets.', '(d) Current assets: inventories.'),
    ['Showing calls in advance as part of share capital (it is a current liability).', 'Putting the whole long-term loan under non-current even when an instalment is due within 12 months.']))

L['analysis-of-financial-statements'] = ('Analysis turns raw statements into comparisons over time and across firms.', lesson(
    'Comparative and common-size statements, ratios and cash flow statements help users judge profitability, solvency and efficiency; analysis has limits because it rests on historical, estimated figures.',
    [p('<b>Objectives.</b> Assess earning capacity (profitability), ability to pay short-term debts (liquidity), long-term stability (solvency), efficiency, and to compare with past years and other firms.'),
     T([['Comparative statement', 'Two or more years side by side: absolute change and % change', 'Trend over time'], ['Common-size statement', 'Every item as % of a base (revenue = 100 for P&L; total assets = 100 for balance sheet)', 'Structure; comparison with other firms'], ['Ratio analysis', 'Relationship between two related figures', 'Liquidity, solvency, activity, profitability'], ['Cash flow statement', 'Sources and uses of cash', 'Liquidity'], ['Trend analysis', 'Index each year to a base year (= 100)', 'Direction over several years']], ['Tool', 'What it shows', 'Best for']),
     p('<b>Comparative statement working.</b> Absolute change = current year − previous year; percentage change = absolute change ÷ previous year × 100.'),
     p('<b>Common-size working.</b> Item ÷ base × 100. A rising expense percentage with flat revenue warns of falling margins.'),
     p('<b>Limitations.</b> Ignores price-level changes and qualitative factors, depends on accounting policies, and is only as good as the underlying statements.')],
    ['Vertical analysis = common-size; horizontal analysis = comparative.', 'Percentage change uses the earlier year as base.', 'Different accounting policies make comparisons harder.'],
    ['% change = (current − previous) ÷ previous × 100', 'Common-size % = item ÷ base × 100'],
    ('Revenue rises from ₹4,00,000 to ₹5,00,000 and operating expenses from ₹2,40,000 to ₹3,30,000. Comment.',
     'Revenue change = ₹1,00,000 = 25%.', 'Expense change = ₹90,000 = 37.5%.', 'Expenses as % of revenue: 60% → 66%.', '<b>Expenses are growing faster than revenue, so the operating margin is shrinking.</b>'),
    ['Using the current year as base for % change.', 'Mixing up common-size bases for the balance sheet and P&L.']))

RATIOS = fig(340, 170, f'''<g font-size="12">{''.join(f'<rect x="{20 + (i % 2) * 160}" y="{20 + (i // 2) * 74}" width="150" height="64" rx="10" fill="{c}" fill-opacity=".12" stroke="{c}"/><text x="{95 + (i % 2) * 160}" y="{42 + (i // 2) * 74}" text-anchor="middle" font-weight="700" fill="{c}">{h}</text><text x="{95 + (i % 2) * 160}" y="{62 + (i // 2) * 74}" text-anchor="middle">{s}</text>' for i, (h, s, c) in enumerate([('Liquidity', 'current, quick', BL), ('Solvency', 'debt-equity, interest cover', OR), ('Activity', 'turnover ratios', GR), ('Profitability', 'GP, NP, operating, ROI', PK)]))}</g>''',
             'Four families of accounting ratios', 'Liquidity asks "can it pay soon?", solvency "is it safe long term?", activity "how fast do assets work?", profitability "how much does it earn?"')

L['accounting-ratios'] = ('Ratios compress statements into a few numbers about liquidity, solvency, activity and profitability.', lesson(
    'Learn each ratio\'s formula, what goes in the numerator and denominator, and what a high or low value means.',
    [RATIOS,
     T([['Current ratio', 'Current assets ÷ current liabilities', '2 : 1 is the traditional norm'], ['Quick (liquid) ratio', 'Quick assets ÷ current liabilities; quick assets = current assets − inventories − prepaid expenses', '1 : 1'],
        ['Debt-equity', 'Long-term debts ÷ shareholders\' funds', 'Lower = safer'], ['Total assets to debt', 'Total assets ÷ long-term debts', 'Higher = safer'], ['Proprietary ratio', 'Shareholders\' funds ÷ total assets', 'Share financed by owners'],
        ['Interest coverage', 'Net profit before interest and tax ÷ interest on long-term debt', 'Times interest is covered']], ['Ratio', 'Formula', 'Reading']),
     T([['Inventory turnover', 'Cost of revenue from operations ÷ average inventory'], ['Trade receivables turnover', 'Net credit revenue from operations ÷ average trade receivables'], ['Trade payables turnover', 'Net credit purchases ÷ average trade payables'], ['Working capital turnover', 'Revenue from operations ÷ working capital'],
        ['Gross profit ratio', 'Gross profit ÷ net revenue from operations × 100'], ['Operating ratio', '(Cost of revenue from operations + operating expenses) ÷ net revenue from operations × 100'], ['Net profit ratio', 'Net profit ÷ net revenue from operations × 100'], ['Return on investment', 'Net profit before interest and tax ÷ capital employed × 100']], ['Activity and profitability ratios', 'Formula']),
     p('<b>Average</b> means (opening + closing) ÷ 2. <b>Cost of revenue from operations</b> = opening inventory + net purchases + direct expenses − closing inventory, or revenue from operations − gross profit. <b>Capital employed</b> = shareholders\' funds + non-current liabilities (or non-current assets + working capital).'),
     p('<b>Effect of transactions.</b> For a current ratio above 1, a transaction that changes current assets and current liabilities by the same amount changes the ratio: paying a creditor in cash (both fall) <i>raises</i> it; buying stock on credit (both rise) <i>lowers</i> it.')],
    ['Quick assets leave out inventory and prepaid expenses.', 'Turnover ratios use cost for inventory and credit revenue for receivables.', 'Operating ratio + operating profit ratio = 100%.', 'ROI uses profit before interest and tax.'],
    ['Inventory turnover = cost of revenue ÷ average inventory', 'Operating profit ratio = 100 − operating ratio'],
    ('Current assets ₹6,00,000 include inventory ₹1,50,000 and prepaid expenses ₹30,000. Current liabilities ₹3,00,000. Find the current and quick ratios.',
     'Current ratio = 6,00,000 ÷ 3,00,000 = <b>2 : 1</b>.', 'Quick assets = 6,00,000 − 1,50,000 − 30,000 = ₹4,20,000.', 'Quick ratio = 4,20,000 ÷ 3,00,000 = <b>1.4 : 1</b>.'),
    ['Using sales instead of cost of revenue for inventory turnover.', 'Including inventory in quick assets.', 'Using net profit after tax for ROI.']))

CF = fig(340, 120, f'''<g font-size="12">{''.join(f'<rect x="{10 + i * 110}" y="20" width="100" height="70" rx="10" fill="{c}" fill-opacity=".14" stroke="{c}"/><text x="{60 + i * 110}" y="44" text-anchor="middle" font-weight="700" fill="{c}">{h}</text><text x="{60 + i * 110}" y="64" text-anchor="middle" font-size="10">{s}</text><text x="{60 + i * 110}" y="78" text-anchor="middle" font-size="10">{s2}</text>' for i, (h, s, s2, c) in enumerate([('Operating', 'day-to-day trading', 'profit, working capital', BL), ('Investing', 'long-term assets', 'and investments', OR), ('Financing', 'owners and lenders', 'shares, loans, dividend', GR)]))}</g>''',
         'Three kinds of cash flow', 'AS 3 classifies every cash flow as operating, investing or financing. Net change = sum of the three.')

L['cash-flow-statement'] = ('A cash flow statement explains why cash went up or down, split into operating, investing and financing activities (AS 3).', lesson(
    'Start from net profit before tax, add back non-cash and non-operating items, adjust for working capital changes to get cash from operations; then list investing and financing flows.',
    [CF,
     p('<b>Cash and cash equivalents.</b> Cash in hand, demand deposits, and short-term highly liquid investments readily convertible into known amounts of cash with insignificant risk of change in value, usually with a maturity of three months or less from the date of acquisition.'),
     p('<b>Operating activities (indirect method).</b> Net profit before tax and extraordinary items; <i>add</i> depreciation, amortisation, loss on sale of fixed assets, interest expense; <i>less</i> gain on sale of assets, interest and dividend received. That gives operating profit before working capital changes. Then: increase in current assets − (subtract), decrease + ; increase in current liabilities + , decrease − . Less income tax paid.'),
     p('<b>Investing activities.</b> Purchase or sale of fixed assets and long-term investments; interest and dividend received (for a non-financial company).'),
     p('<b>Financing activities.</b> Issue of shares or debentures, raising or repaying long-term loans, interest paid, dividend paid.'),
     p('<b>Check.</b> Operating + investing + financing = closing cash and cash equivalents − opening cash and cash equivalents.')],
    ['Depreciation is added back because it uses no cash.', 'Increase in a current asset uses cash: subtract it.', 'Interest paid is financing; interest received is investing (non-financial companies).', 'Bank overdraft or short-term deposits beyond 3 months are not cash equivalents unless the definition is met.'],
    ['Cash from operations = NPBT + non-cash & non-operating charges − non-operating income ± working capital changes − tax paid'],
    ('NPBT ₹2,00,000; depreciation ₹30,000; gain on sale of machinery ₹10,000; trade receivables rose by ₹25,000. Find cash generated from operations.',
     'Start: ₹2,00,000.', 'Add depreciation: +30,000. Less gain on sale: −10,000. Operating profit before working capital changes = ₹2,20,000.', 'Less increase in receivables: −25,000.', '<b>Cash generated from operations = ₹1,95,000.</b>'),
    ['Adding an increase in receivables.', 'Showing the sale proceeds of machinery under operating activities.', 'Treating dividend paid as operating.']))
