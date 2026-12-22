"""Round 5 of the study books: new chapters, and more parts for the books that were thin."""
READER = [
    ('norcet-mains-case-based-nursing', 'NORCET Mains: Case-Based Nursing', 'AIIMS NORCET', ['nursing2']),
    ('criminal-law-section-finder-procedure', 'Criminal Law II: Section Finder and Procedure from FIR to Judgment', 'Law', ['law2']),
    ('planning-basics-b-planning', 'Planning Basics for B.Planning (JEE Main Paper 2B)', 'JEE and NEET', ['planning']),
    ('ktet-malayalam', 'KTET Malayalam: Passages, Poems, Teaching Method and Language', 'KTET (Teacher Eligibility)', ['ktet_malayalam']),
    ('sanskrit-ctet-uptet-reet', 'Sanskrit for CTET, UPTET and REET', 'CTET (Teacher Eligibility)', ['tet_sanskrit']),
    ('marathi-grammar', 'मराठी व्याकरण: संक्षिप्त नोट्स', 'Maharashtra (MPSC)', ['marathi']),
    ('hindi-literature-teaching', 'हिंदी साहित्य और हिंदी शिक्षण', 'Hindi', ['hindi_lit']),
]
_HIST, _POL, _GEO = ['upsc_his1', 'upsc_his2', 'upsc_his3', 'cuet_his1', 'cuet_his2'], ['upsc_pol1', 'upsc_pol2', 'upsc_pol3', 'cuet_pol1', 'cuet_pol2'], ['upsc_geo1', 'upsc_geo2', 'upsc_geo3', 'cuet_geo']
_PHY, _CHE, _MAT = [f'pcm_phy{i}' for i in range(1, 5)], [f'pcm_che{i}' for i in range(1, 6)], [f'pcm_mat{i}' for i in range(1, 5)]
_BIO = [f'neet_bio{i}' for i in range(1, 6)]
WEBBOOKS = [('sof-olympiads', 'SOF Olympiads: IMO Maths and ISO Science', ['IMO', 'ISO'], None),
            ('ugc-net-kerala-set-paper-2', 'UGC NET and Kerala SET Paper II: Subject Basics', ['UGCNET', 'KSET'], None)]
WEB_PARTS = {
    'sof-olympiads': [('Part 1: Reasoning and Achievers Section', ['olympiad']), ('Part 2: Maths up to Class 5', ['aissee6_maths']), ('Part 3: Maths of Classes 6 to 8', ['aissee9_maths']), ('Part 4: Science of Classes 6 to 8', ['aissee9_science']), ('Part 5: Maths of Classes 9 and 10', ['maths_a', 'maths_b', 'maths_c']), ('Part 6: Science of Classes 9 and 10', ['science'])],
    'ugc-net-kerala-set-paper-2': [('Commerce', ['cuetpg_com', 'ca_acc', 'cuet_acc', 'cuet_bst']), ('Economics', ['cuet_eco1', 'cuet_eco2', 'upsc_eco1', 'upsc_eco2', 'ca_eco']), ('Management', ['cuetpg_mgt', 'cai_p6b']), ('History', _HIST), ('Political Science', _POL), ('Geography', _GEO), ('Law', ['csx_p1', 'law', 'law2', 'ca_law']),
                                    ('Education', ['ctet_cdp1', 'ctet_cdp2', 'ctet_lang']), ('Psychology', ['cuet_psy']), ('Sociology', ['cuet_soc']), ('English', ['cuetpg_eng']), ('Computer Science', ['cuetpg_cs', 'gate_cs']),
                                    ('Mathematics (Kerala SET)', ['cuetpg_math', 'jam_math'] + _MAT), ('Physics (Kerala SET)', ['jam_phy'] + _PHY), ('Chemistry (Kerala SET)', _CHE), ('Botany and Zoology (Kerala SET)', _BIO)],
}
WEB_SCOPE = {'sof-olympiads': 'SOF IMO and ISO, Classes 1 to 10', 'ugc-net-kerala-set-paper-2': 'the basics of the main Paper II subjects of UGC NET and Kerala SET, at Class 12 to degree level'}
WEBBOOK_OF = {'IMO': 'sof-olympiads', 'ISO': 'sof-olympiads'}
MORE = {  # parts added to books that already exist
    'aiims-norcet': [('Part 2: Case-Based Nursing for the Mains', ['nursing2']), ('Part 3: Basic Medical Sciences', ['pgmed_basic'])],
    'neet-mds': [('Part 3: More Basic and Clinical Medical Sciences', ['pgmed_basic', 'pgmed_clin'])],
    'rpsc-apo': [('Part 4: Section Finder and Procedure from FIR to Judgment', ['law2']), ('Part 5: More General Hindi', ['hindi_deep']), ('Part 6: More English Practice Notes', ['pool_eng1'])],
    'upsssc-auditor': [('Part 6: More Accounting', ['ca_acc']), ('Part 7: Commerce, Costing and Auditing', ['cuetpg_com']), ('Part 8: More on Uttar Pradesh', ['up_deep'])],
    'iit-jam': [('Part 3: Mathematics: More Topics', ['cuetpg_math', 'gate_em']), ('Part 4: Physics: the Base', _PHY), ('Part 5: Chemistry (CY): the Base', _CHE), ('Part 6: Biotechnology (BT): the Base', _BIO), ('Part 7: Economics (EN): the Base', ['ca_eco', 'cuet_eco1', 'cuet_eco2'])],
    'bihar-stet': [('Part 4: Subject: Mathematics', _MAT), ('Part 5: Subject: Physics and Chemistry', _PHY + _CHE), ('Part 6: Subject: Biology', _BIO), ('Part 7: Subject: Social Science', _HIST + _POL + _GEO), ('Part 8: Subject: Hindi and English', ['hindi', 'hindi_deep', 'hindi_lit', 'english'])],
    'jee-main': [('Part 4: Planning (Paper 2B)', ['planning'])],
    'mpsc-group-c': [('Part 10: Marathi and English (Mains Paper 1)', ['marathi', 'english'])],
    'ktet': [('Part 6: Malayalam: Passages, Teaching and Language', ['ktet_malayalam']), ('Part 7: Tamil', ['tn_tamil1', 'tn_tamil2'])],
    'ctet': [('Sanskrit as a CTET Language', ['tet_sanskrit'])],
    'uptet': [('Sanskrit as Language II', ['tet_sanskrit'])],
    'reet': [('Sanskrit as a REET Language', ['tet_sanskrit'])],
    'maha-tet': [('Part 6: Marathi', ['marathi'])],
    'upessc-tgt': [('Part 9: Hindi Literature and Teaching', ['hindi_lit'])],
    'dsssb-teacher': [('Part 6: Subject Papers: Mathematics and Science', _MAT + _PHY + _CHE), ('Part 7: Subject Papers: Social Science and Hindi', _HIST + _GEO + ['hindi_lit'])],
    'kvs-nvs-teacher': [('Part 6: Subject Papers: Mathematics and Science', _MAT + _PHY + _CHE), ('Part 7: Subject Papers: Social Science and Hindi', _HIST + _GEO + ['hindi_lit'])],
    'htet': [('Part 6: Subject Papers: Mathematics, Science, Social Science and Hindi', _MAT + _PHY + _CHE + _HIST + ['hindi_lit'])],
    'clat-pg': [('Part 10: Criminal Law: Section Finder and Procedure', ['law2'])],
}
def extend(parts, n4):
    for k, v in MORE.items():
        have = {f for _, fs in parts[k] for f in fs}; new = [(t, [f for f in fs if f not in have]) for t, fs in v]; parts[k] = list(parts[k]) + [(t, fs) for t, fs in new if fs]
    n4.CODES |= {'IMO', 'ISO'}
    n4._OWN.update({'IMO': [(r'achievers|logical', ['olympiad']), (r'math', ['aissee6_maths', 'aissee9_maths'])], 'ISO': [(r'achievers|logical', ['olympiad']), (r'science', ['aissee9_science', 'science'])]})
