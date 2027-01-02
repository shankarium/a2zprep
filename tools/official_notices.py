"""Official notices read in full text, put first in each guide's Sources (January 2027).
Each entry was opened and compared with the guide on the date given; only what the notice itself says was added."""

READ = '2027-01-02'
SRC = {
    'UPPC': [('UPPRPB (official): Constable Civil Police and SSF direct recruitment 2026 notice, 10 December 2026 (Hindi)',
              'https://uppbpb.gov.in/FilesUploaded/Notice/Notice_Constable_2026eb1b9005-fc79-4111-bc25-4b935dc60727.pdf')],
    'GRPD': [('RRB (official): Level 1 detailed notice, CEN 09/2025', 'https://www.rrbcdg.gov.in/uploads/2025/09-LVL1/092025-CEN.pdf')],
    'IBPSCL': [('IBPS (official): CRP Customer Service Associates XVI notification, 2026', 'https://www.ibps.in/wp-content/uploads/Notification_CRP_CSA_XVI-Final.pdf')],
    'CTET': [('CBSE (official): CTET September 2026 information bulletin',
              'https://cdnbbsr.s3waas.gov.in/s3443dec3062d0286986e21dc0631734c9/uploads/2026/05/202605111250310617.pdf')],
}


def apply(G, checked):
    for k, xs in SRC.items():
        have = {x[1] for x in G[k].get('src') or []}
        G[k]['src'] = [list(x) for x in xs if x[1] not in have] + (G[k].get('src') or [])
        checked[k] = READ
    u = G['UPPC']
    u['qual'] = 'Class 12 (intermediate) pass when you apply. Candidates still waiting for the Class 12 result cannot apply. One Time Registration (OTR) comes before the form.'
    u['phys'] = u['phys'].replace('chest 79–84 cm;', 'chest 79–84 cm (77–82 cm ST);')
    u['select'] = ['Written exam (150 questions, 300 marks); minimum 30% for General, 25% for OBC and EWS, 20% for SC and ST'] + u['select'][1:]
