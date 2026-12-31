"""Big exams between January and June 2027 that have no guide on A2Z Prep yet (added 30 December 2026).

They are listed on pages that already exist (/upcoming-exams/, /latest-jobs/, the entrance hubs and the state pages), so that a
student who comes for one of them finds the date, the official site and the free notes that overlap. No page of their own is built:
new guides wait until Google visits recover. Rows drop off by themselves once `end` has passed.

Row: name, group (job, ug, pg, school), q (10, 12, grad, ent), state ('all' = every state), what it is for, date text, sort date, last date,
status (official = the exam body announced it; tentative = announced but may move, or known from news reports only; expected = from past years),
official site, source (name, url), related pages on this site [(code or path, label)].
"""
import datetime, html

e = lambda s: html.escape(str(s), quote=True)

ROWS = [
    ('UP Police Sub Inspector 2026', 'job', 'grad', 'Uttar Pradesh', '1,668 posts: 1,513 PAC platoon commander, 115 civil police, 40 Special Security Force. Graduates aged 21 to 28 on 1 July 2026.',
     'Apply by 4 Jan 2027', '2027-01-04', '2027-01-04', 'tentative', ('uppbpb.gov.in', 'https://uppbpb.gov.in'),
     ('Careerindia: UP Police SI 2026', 'https://www.careerindia.com/news/up-police-si-recruitment-2026-vacancies-eligibility-exam-pattern-011-69719.html'), ['UPPC', ('/study/uttar-pradesh-gk/', 'UP general knowledge')]),
    ('UPSC Combined Geo-Scientist prelims 2027', 'job', 'grad', 'all', 'Geologist, geophysicist, chemist and hydrogeologist posts. Applications closed in September 2026.',
     '10 Jan 2027', '2027-01-10', '2027-01-10', 'tentative', ('upsc.gov.in', 'https://upsc.gov.in'),
     ('FreeJobAlert: exam dates', 'https://www.freejobalert.com/exam-dates/'), ['ESE']),
    ('OICL Administrative Officer 2026', 'job', 'grad', 'all', '596 officer posts in Oriental Insurance: 200 generalist and 396 specialist.',
     'Apply by 12 Jan 2027; prelims 25 Jan, mains 7 Mar (tentative)', '2027-01-12', '2027-03-07', 'tentative', ('orientalinsurance.org.in', 'https://orientalinsurance.org.in'),
     ('FreeJobAlert: OICL AO 2026', 'https://www.freejobalert.com/articles/oicl-ao-recruitment-2026-3093319'), ['LICAAO', 'IBPSPO']),
    ('UIIC Assistant 2026', 'job', 'grad', 'all', '400 assistant posts in United India Insurance, 83 of them in Tamil Nadu. Graduates aged 21 to 30 who know the regional language.',
     'Apply by 14 Jan 2027; prelims 20 Feb', '2027-01-14', '2027-02-20', 'tentative', ('uiic.co.in', 'https://uiic.co.in'),
     ('Careerindia: UIIC Assistant 2026', 'https://www.careerindia.com/news/uiic-assistant-recruitment-2026-notification-out-for-400-posts-apply-online-070629.html'), ['IBPSCL', 'SBICL']),
    ('SSC Stenographer Grade C and D 2026: skill test', 'job', '12', 'all', '24,410 candidates qualified in the computer-based exam (5,744 for Grade C, 18,666 for Grade D).',
     'Last week of Jan 2027 (tentative)', '2027-01-25', '2027-01-31', 'tentative', ('ssc.gov.in', 'https://ssc.gov.in'),
     ('Careerindia: SSC Stenographer result', 'https://www.careerindia.com/news/ssc-stenographer-grade-c-d-result-2026-out-24-410-qualified-070607.html'), ['CHSL']),
    ('AFCAT 01/2027', 'job', 'grad', 'all', '284 officer posts in the Air Force: flying, technical and non-technical branches. Applications are closed.',
     '31 Jan 2027, 10 am to 12 noon', '2027-01-31', '2027-01-31', 'tentative', ('afcat.edcil.co.in', 'https://afcat.edcil.co.in'),
     ('SSBCrackExams: AFCAT 1 2027 exam date', 'https://ssbcrackexams.com/afcat-1-exam-date-2027/'), ['CDS', 'IAF']),
    ('RRB Station Master (CEN 08/2026)', 'job', 'grad', 'all', '1,265 posts. The railways have given only a tentative week; the exact dates come in a separate notice.',
     'First week of Feb 2027 (tentative)', '2027-02-01', '2027-02-07', 'tentative', ('rrb.indianrailways.gov.in', 'https://rrb.indianrailways.gov.in'),
     ('Sarkari Jobs: RRB Station Master CBT', 'https://www.sarkarijobs.com/news/rrb-station-master-cbt-february-2027-cen-08-2026/'), ['NTPC']),
    ('HSSC CET Group D (Haryana)', 'job', '10', 'Haryana', 'Common eligibility test for Group D jobs in Haryana, phase 1.',
     '5–7 Feb 2027 (tentative)', '2027-02-05', '2027-02-07', 'tentative', ('hssc.gov.in', 'https://hssc.gov.in'),
     ('Careers360: HSSC calendar 2027', 'https://news.careers360.com/hssc-exam-calendar-2027-out-hssc-gov-in-haryana-cet-group-d-c-je-staff-nurse-mphw-radiographer-stenor-recruitment-examinations/amp'), ['MTS']),
    ('India Post Gramin Dak Sevak (GDS)', 'job', '10', 'all', 'No exam: selection is by Class 10 marks. The last January round had 28,740 posts, with applications from 31 January 2026.',
     'Next notice expected Jan–Feb 2027', '2027-01-31', '2027-02-28', 'expected', ('indiapostgdsonline.gov.in', 'https://indiapostgdsonline.gov.in'),
     ('Careers360: GDS 2026', 'https://news.careers360.com/india-post-recruitment-2026-notification-out-for-gds-bpm-abpm-28740-vacancies-registration-begin-from-january-31-class-10-mark'), ['MTS']),
    ('UPSC Indian Economic and Statistical Service 2027', 'job', 'grad', 'all', 'For postgraduates in economics or statistics.',
     'Notification 10 Feb; exam from 18 June 2027', '2027-02-10', '2027-06-20', 'official', ('upsc.gov.in', 'https://upsc.gov.in/examination-calendar'),
     ('UPSC: examination calendar', 'https://www.upsc.gov.in/examination-calendar'), []),
    ('Tamil Nadu police (TNUSRB)', 'job', '10', 'Tamil Nadu', 'The state approved 34,000 police posts in November 2026. The board’s planner lists Sub Inspector (Technical), band constable, common and joint recruitment one after another.',
     'Feb, Mar, June and Aug 2027 (planner, tentative)', '2027-02-15', '2027-08-31', 'tentative', ('tnusrb.tn.gov.in', 'https://tnusrb.tn.gov.in'),
     ('Adda247: TNUSRB annual planner', 'https://www.adda247.com/exams/tn/tnusrb-police-annual-planner-2026/'), ['TNG4']),
    ('MP Primary and Secondary Teacher selection (MPESB)', 'job', '12', 'Madhya Pradesh', 'About 8,000 primary and 6,000 secondary teacher posts in the board’s 2027 calendar. Group 4 posts (about 1,000) are listed for March.',
     'April 2027 (tentative)', '2027-04-15', '2027-04-30', 'tentative', ('esb.mp.gov.in', 'https://esb.mp.gov.in'),
     ('FreeJobAlert: MPESB calendar 2027', 'https://www.freejobalert.com/articles/mpesb-exam-calendar-2027-3087941'), ['CTET', 'MPPC']),
    ('Bihar teacher recruitment, TRE 4.0 (BPSC)', 'job', 'grad', 'Bihar', '33,320 posts and more than 9.5 lakh applications. The education minister said April 2027; BPSC has not published the date.',
     'April 2027 (as reported)', '2027-04-16', '2027-04-30', 'tentative', ('bpsc.bihar.gov.in', 'https://bpsc.bihar.gov.in'),
     ('Patrika: TRE 4 in April 2027', 'https://www.patrika.com/national-news/bihar-tre-4-exam-date-april-2027-bpsc-teacher-vacancy-21347291'), ['BSTET', 'CTET']),
    # entrance tests after Class 12
    ('GUJCET 2027', 'ug', 'ent', 'Gujarat', 'Engineering and pharmacy in Gujarat.', '28 Mar 2027', '2027-03-28', '2027-03-28', 'official', ('gseb.org', 'https://www.gseb.org'),
     ('Masai: engineering exam calendar 2027', 'https://www.masaischool.com/resources/engineering-entrance-exam-calendar-2027'), ['JEEM']),
    ('MHT CET 2027', 'ug', 'ent', 'Maharashtra', 'Engineering, pharmacy and agriculture in Maharashtra. Two attempts for each group.',
     'PCB 8–13 Apr and 6–8 May; PCM 16–26 Apr and 10–15 May (tentative)', '2027-04-08', '2027-05-15', 'tentative', ('cetcell.mahacet.org', 'https://cetcell.mahacet.org'),
     ('Careers360: engineering exams 2027', 'https://engineering.careers360.com/articles/upcoming-engineering-exams'), ['JEEM', 'NEET']),
    ('KCET 2027', 'ug', 'ent', 'Karnataka', 'Engineering, agriculture, pharmacy and other courses in Karnataka. Apply from 10 January to 10 February.',
     '16–17 Apr 2027', '2027-04-16', '2027-04-17', 'official', ('cetonline.karnataka.gov.in/kea', 'https://cetonline.karnataka.gov.in/kea/'),
     ('Deccan Herald: CET on April 16, 17', 'https://www.deccanherald.com/india/karnataka/karnataka-common-entrance-testcet-on-april-16-17-application-window-open-from-january-10-to-february-10-4266786'), ['JEEM', 'NEET']),
    ('SRMJEEE 2027', 'ug', 'ent', 'all', 'B.Tech at SRM. Phase 1 applications close on 2 April.', '17–18 Apr and 19–20 June 2027', '2027-04-17', '2027-06-20', 'official', ('srmist.edu.in', 'https://www.srmist.edu.in'),
     ('Masai: engineering exam calendar 2027', 'https://www.masaischool.com/resources/engineering-entrance-exam-calendar-2027'), ['JEEM']),
    ('BITSAT 2027', 'ug', 'ent', 'all', 'B.E. at BITS Pilani, Goa and Hyderabad.', '20–22 Apr and 27–29 May 2027 (as reported)', '2027-04-20', '2027-05-29', 'tentative', ('bitsadmission.com', 'https://www.bitsadmission.com'),
     ('Shiksha: BITSAT 2027 dates', 'https://www.shiksha.com/news/engineering-bitsat-exam-dates-2027-announced-check-session-wise-schedule-here-blogId-249870'), ['JEEM']),
    ('KEAM 2027', 'ug', 'ent', 'Kerala', 'Engineering and pharmacy in Kerala. Applications usually open in January.', '21–26 Apr 2027 (reported, not yet confirmed)', '2027-04-21', '2027-04-26', 'tentative',
     ('cee.kerala.gov.in', 'https://cee.kerala.gov.in'), ('KollegeApply: KEAM 2027 dates', 'https://news.kollegeapply.com/news/keam-2027-exam-date-reported-for-april-21-to-26-official-confirmation-awaited'), ['JEEM', ('/school/class-12/', 'Class 12 lessons')]),
    ('VITEEE 2027', 'ug', 'ent', 'all', 'B.Tech at VIT. Applications close on 31 March.', '27 Apr – 2 May 2027 (tentative)', '2027-04-27', '2027-05-02', 'tentative', ('viteee.vit.ac.in', 'https://viteee.vit.ac.in'),
     ('Masai: engineering exam calendar 2027', 'https://www.masaischool.com/resources/engineering-entrance-exam-calendar-2027'), ['JEEM']),
    ('COMEDK UGET 2027', 'ug', 'ent', 'Karnataka', 'Private engineering colleges in Karnataka.', '8 May 2027', '2027-05-08', '2027-05-08', 'official', ('comedk.org', 'https://www.comedk.org'),
     ('Masai: engineering exam calendar 2027', 'https://www.masaischool.com/resources/engineering-entrance-exam-calendar-2027'), ['JEEM']),
    ('CUSAT CAT 2027', 'ug', 'ent', 'Kerala', 'Engineering, science, law and management at Cochin University.', '8–10 May 2027 (tentative)', '2027-05-08', '2027-05-10', 'tentative', ('admissions.cusat.ac.in', 'https://admissions.cusat.ac.in'),
     ('SuperTutor: exam calendar 2027', 'https://supertutor.in/resources/blog/exam-calendar-2027/'), ['JEEM']),
    ('AP EAPCET and TG EAPCET 2027', 'ug', 'ent', 'Andhra Pradesh and Telangana', 'Engineering, agriculture and pharmacy in the two states.', 'Expected May 2027; dates not announced', '2027-05-15', '2027-05-31', 'expected',
     ('cets.apsche.ap.gov.in', 'https://cets.apsche.ap.gov.in'), ('SuperTutor: exam calendar 2027', 'https://supertutor.in/resources/blog/exam-calendar-2027/'), ['JEEM', 'NEET']),
    ('IISER Aptitude Test 2027', 'ug', 'ent', 'all', 'BS-MS science degree at the seven IISERs.', '6 June 2027', '2027-06-06', '2027-06-06', 'official', ('iiseradmission.in', 'https://www.iiseradmission.in'),
     ('Masai: engineering exam calendar 2027', 'https://www.masaischool.com/resources/engineering-entrance-exam-calendar-2027'), ['JEEM', 'NEET']),
    ('CBSE Class 10 board exam 2027', 'school', 'ent', 'all', 'First of the two board exams for Class 10. Mathematics is on 17 February and Science on 22 February.',
     '16 Feb – 9 Mar 2027', '2027-02-16', '2027-03-09', 'official', ('cbse.gov.in', 'https://www.cbse.gov.in'),
     ('News On AIR: CBSE 2027 date sheet', 'https://newsonair.gov.in/cbse-releases-2027-board-exam-date-sheet-exams-begin-16th-february/'), [('/school/class-10/board-exam/', 'Class 10 board revision'), ('/school/class-10/', 'Class 10 lessons')]),
    ('CBSE Class 12 board exam 2027', 'school', 'ent', 'all', 'Board exams for all Class 12 streams.',
     '16 Feb – 9 Apr 2027', '2027-02-16', '2027-04-09', 'official', ('cbse.gov.in', 'https://www.cbse.gov.in'),
     ('News On AIR: CBSE 2027 date sheet', 'https://newsonair.gov.in/cbse-releases-2027-board-exam-date-sheet-exams-begin-16th-february/'), [('/school/class-12/', 'Class 12 lessons')]),
    ('Kerala SSLC 2027', 'school', 'ent', 'Kerala', 'Class 10 public exam of the Kerala state board. Results are expected in the first week of May.',
     '1–30 Mar 2027 (as reported)', '2027-03-01', '2027-03-30', 'tentative', ('pareekshabhavan.kerala.gov.in', 'https://pareekshabhavan.kerala.gov.in'),
     ('Onmanorama: SSLC exam dates', 'https://www.onmanorama.com/news/kerala/2026/11/13/sslc-and-higher-secondary-exam-date.html'), [('/school/class-10/', 'Class 10 lessons')]),
    ('Navodaya (JNVST) Class 9 and Class 11 lateral entry', 'school', 'ent', 'all', 'Entry to vacant seats in Jawahar Navodaya Vidyalayas. Applications are closed.', '10 Apr 2027 (as reported)', '2027-04-10', '2027-04-10', 'tentative',
     ('navodaya.gov.in', 'https://navodaya.gov.in'), ('AglaSem: Navodaya 2027', 'https://schools.aglasem.com/?p=123828'), ['AISSEE']),
]


def live(B, groups=None, state=None):
    out = [r for r in ROWS if r[7] >= B['TODAY_ISO'] and (not groups or r[1] in groups)]
    if state: out = [r for r in out if state in r[3]]
    return sorted(out, key=lambda r: r[6])


def _rel(B, r):
    L = []
    for x in r[11]:
        if isinstance(x, tuple):
            if B['os'].path.exists(B['os'].path.join(B['ROOT'], x[0].strip('/'), 'index.html')): L.append((x[0], x[1]))
        elif x in B['SLUG']:
            L.append((f'/{B["SLUG"][x]}/', f'{B["SHORT"][x]} guide'))
            if x in B['BOOKS'] and len(L) < 3: L.append((B['BOOKS'][x], f'{B["SHORT"][x]} notes'))
    return ''.join(f'<a href="{u}">{e(t)}</a>' for u, t in L[:3])


def panel(B, title, intro, groups=None, state=None):
    """Table of these exams for a page that already exists."""
    L = live(B, groups, state)
    if not L: return ''
    li = ''
    for r in L:
        lab, cls = B['ST_LABEL'][r[8]]
        rel = _rel(B, r)
        li += (f'<li class="uprow"><div class="upwhen num">{e(r[5])}</div><div class="upwhat"><b>{e(r[0])}</b> · {e(r[4])} <span class="upst {cls}">{lab}</span> '
               f'<a class="upsrc" href="{e(r[10][1])}" rel="nofollow noopener" target="_blank">source</a>'
               f'<div class="small" style="margin-top:4px">Official site: <a href="{e(r[9][1])}" rel="nofollow noopener" target="_blank">{e(r[9][0])}</a>' + '</div>' + (f'<div class="uplinks">{rel}</div>' if rel else '') + '</div></li>')
    return f'<div class="panel" id="more-exams"><h2>{e(title)}</h2><p class="muted" style="margin-top:4px">{e(intro)}</p><ul class="uplist">{li}</ul></div>'
