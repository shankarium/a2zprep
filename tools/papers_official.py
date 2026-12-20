"""Past-paper sources: official exam bodies only (checked 11 Dec 2026).

PAPERS[code] = (links, note). links are (title, url) on the exam body's own website.
note says where papers are not published, so the site never sends students to coaching sites for them.
Reuse: only Kerala PSC allows copies without asking; the others allow reproduction only with permission,
so A2Z Prep links to the official files instead of hosting copies.
"""

UPSC_L = [('UPSC (official): question papers, 2025 and 2026', 'https://www.upsc.gov.in/exam-documents/question-papers/'),
          ('UPSC (official): archived question papers, earlier years', 'https://www.upsc.gov.in/archived-exam-documents/question-papers/')]
UPSC_N = 'UPSC publishes every paper as a scanned PDF. Open a row, then View or Download.'
KPSC_L = [('Kerala PSC (official): previous question papers, 2014 onwards', 'https://www.keralapsc.gov.in/previous-question-papers')]
KPSC_N = 'Kerala PSC publishes the OMR question paper and its answer key for each exam. Filter by year and search for the post.'

SSC_N = ('SSC does not publish past papers. Each paper is shown only to candidates, after login, with their responses and the answer key, '
         'for a few days after the exam. Papers sold or posted elsewhere are rebuilt from memory by coaching sites.')
RRB_N = ('The RRBs do not publish past papers. Candidates see their paper, responses and the answer key after login for about a week after the exam. '
         'Papers posted elsewhere are rebuilt from memory by coaching sites.')
BANK_N = ('{b} does not publish past papers or answer keys. Every "previous paper" found online is rebuilt from memory by coaching sites, '
          'so this mock test and the topic practice are the closest official-pattern practice.')
NTA_LOGIN = ('NTA shows the paper only to candidates, after login, with their recorded responses during the answer key window. '
             'The public archive has final answer keys only.')
NOT_FOUND = '{b} has no public archive of past question papers that we could find. It publishes answer keys and notices on its website.'

PAPERS = {
    'CGL': ([], SSC_N), 'CHSL': ([], SSC_N), 'MTS': ([], SSC_N), 'GD': ([], SSC_N), 'SELPOST': ([], SSC_N), 'CPO': ([], SSC_N), 'DPC': ([], SSC_N),
    'NTPC': ([], RRB_N), 'GRPD': ([], RRB_N), 'ALP': ([], RRB_N), 'RRBJE': ([], RRB_N), 'TECH': ([], RRB_N),
    'IBPSCL': ([], BANK_N.format(b='IBPS')), 'IBPSPO': ([], BANK_N.format(b='IBPS')), 'IBPSRRB': ([], BANK_N.format(b='IBPS')),
    'SBICL': ([], BANK_N.format(b='SBI')), 'SBIPO': ([], BANK_N.format(b='SBI')),
    'UPSC': (UPSC_L, UPSC_N + ' Prelims GS Paper I and CSAT are listed under Civil Services (Preliminary) Examination.'),
    'NDA': (UPSC_L, UPSC_N + ' Look for National Defence Academy and Naval Academy Examination (I) and (II).'),
    'CDS': (UPSC_L, UPSC_N + ' Look for Combined Defence Services Examination (I) and (II).'),
    'CAPF': (UPSC_L, UPSC_N + ' Look for Central Armed Police Forces (ACs) Examination.'),
    'ESE': (UPSC_L, UPSC_N + ' Look for Engineering Services (Preliminary) Examination.'),
    'CTET': ([('CTET (official, CBSE): question papers by session, Dec 2018 to Feb 2026', 'https://ctet.nic.in/archive/'),
              ('CTET (official): final answer keys', 'https://ctet.nic.in/previous-year-final-answer-key/')],
             'CBSE posts each session\'s Paper I and Paper II booklets on its CTET site.'),
    'KLDC': (KPSC_L, KPSC_N), 'KLDEG': (KPSC_L, KPSC_N), 'KLSI': (KPSC_L, KPSC_N),
    'TNG4': ([('TNPSC (official): question booklets with answer keys, by year', 'https://tnpsc.gov.in/english/answerkeys.aspx')],
             'TNPSC publishes each Group 4 booklet with the correct answers marked.'),
    'BPSC': ([('BPSC (official): question booklets', 'https://bpsc.bihar.gov.in/question-booklets/')],
             'BPSC posts the booklets for its exams, including the CCE Prelims General Studies paper.'),
    'MPSCC': ([('MPSC (official): previous question papers', 'https://mpsc.gov.in/prev_que_papers/9')],
              'Search the list for Group C to find the papers.'),
    'RPAPO': ([('RPSC (official): previous question papers', 'https://rpsc.rajasthan.gov.in/previousquestionpapers.aspx')],
              'RPSC lists its papers, including the APO preliminary and main exams.'),
    'RJCET': ([('RSSB (official website): question papers and answer keys', 'https://rssb.rajasthan.gov.in')],
              'RSSB posts question papers and answer keys under its Question Papers menu.'),
    'JEEM': ([('JEE Main (official, NTA): 2025 question papers', 'https://jeemain.nta.nic.in/question-papers-2025/'),
              ('JEE Main (official, NTA): 2026 archive', 'https://jeemain.nta.nic.in/2026-archive/')],
             'NTA publishes selected shifts. Pair each paper with the final answer key on the same site.'),
    'JEEA': ([('JEE Advanced (official): past papers 2007 to 2026', 'https://jeeadv.ac.in/archive.html')],
             'Both papers of every year, in English and Hindi.'),
    'GATE': ([('GATE (official, IIT Madras): question papers and answer keys', 'https://gate2027.iitm.ac.in/download'),
              ('GATE 2026 (official, IIT Guwahati): papers and keys', 'https://gate2026.iitg.ac.in/QPs-answer-keys.html')],
             'Every paper with its answer key, 2021 to 2026.'),
    'JAM': ([('JAM (official, IIT Kharagpur): question papers and answer keys', 'https://jam.iitkgp.ac.in/download.html')],
            'All seven subjects, 2022 to 2026.'),
    'NEET': ([('NEET UG (official, NTA): archive', 'https://neet.nta.nic.in/archive/')],
             'NTA has made only the 2020 booklets public. For later years it publishes the final answer keys only.'),
    'CUET': ([], NTA_LOGIN), 'CUETPG': ([], NTA_LOGIN), 'UGCNET': ([('UGC NET Bureau (official, ugcnetonline.in): question papers with answer keys, June 2009 to July 2018', 'https://www.ugcnetonline.in/previous_question_papers.php')],
               'These are the papers from before NTA took over the exam (sessions June 2009 to July 2018), on the UGC NET Bureau website, all subjects, Paper I and Paper II. For NTA sessions from December 2018 onwards: ' + NTA_LOGIN), 'CSIRNET': ([], NTA_LOGIN),
    'CMAT': ([], 'NTA does not publish recent CMAT papers. The official CMAT website has a free mock test.'),
    'AISSEE': ([('AISSEE 2019 Class IX question paper, Set A (official, NTA)', 'https://nta.ac.in/Download/ExamPaper/Paper_20201111094721.pdf')],
               'This is the only AISSEE booklet NTA has made public. For other years NTA publishes the final answer keys.'),
    'CLAT': ([('CLAT 2026 (official): provisional answer keys with the question booklet', 'https://clat2026.consortiumofnlus.ac.in/clat-2026/notifications/Provisional-answer-keys-and-Objection-notification.pdf')],
             'The Consortium of NLUs attaches the question booklets to each year\'s provisional answer key notice.'),
    'CLATPG': ([('CLAT 2026 (official): provisional answer keys with the question booklets', 'https://clat2026.consortiumofnlus.ac.in/clat-2026/notifications/Provisional-answer-keys-and-Objection-notification.pdf')],
               'The same notice carries the UG and PG booklets.'),
    'CAF': ([('ICAI (official): Foundation question papers', 'https://www.icai.org/post/question-papers-foundation-course'),
             ('ICAI (official): Foundation suggested answers', 'https://www.icai.org/post/suggested-answer-foundation-course')],
            'Every attempt from June 2024, all four papers, with ICAI\'s suggested answers.'),
    'CAT': ([], 'The IIMs do not publish CAT papers. Earlier papers are offered only inside the official CAT mock test on the TCS iON site.'),
    'XAT': ([], 'XLRI does not publish past XAT papers.'),
    'SNAP': ([], 'Symbiosis does not publish past SNAP papers.'),
    'NEETPG': ([], 'NBEMS does not publish NEET PG question papers or answer keys.'),
    'MPPC': ([], 'MPESB shows the paper and responses only to candidates, after login.'),
    'UPPC': ([], NOT_FOUND.format(b='The UP Police Recruitment and Promotion Board')),
    'UPPET': ([], NOT_FOUND.format(b='UPSSSC')), 'UPAUD': ([], NOT_FOUND.format(b='UPSSSC')),
    'UPTGT': ([], NOT_FOUND.format(b='UPESSC')),
    'KTET': ([], NOT_FOUND.format(b='Kerala Pareeksha Bhavan')),
    'KSET': ([], NOT_FOUND.format(b='The LBS Centre')),
    'AGNI': ([], NOT_FOUND.format(b='The Indian Army')), 'NAVY': ([], NOT_FOUND.format(b='The Indian Navy')),
    'IAF': ([], NOT_FOUND.format(b='The Indian Air Force')),
    'MPPSC': ([('MPPSC (official): State Service Preliminary Exam 2020, General Studies Paper I', 'https://mppsc.mp.gov.in/uploads/oldquestionpaper/SSE_2020_Paper_I.pdf')],
              'MPPSC posts old question papers as PDFs on its official website, mppsc.mp.gov.in. The link above is one example; look for other years and papers on the same site.'),
}

# Teacher exams from the December 2026 gap release
from teacher_exams import PAPERS as _TCH_PAPERS
PAPERS.update(_TCH_PAPERS)
