"""Study chapters and books added in the December 2026 3x push: Andhra Pradesh GK (APPSC Group 1) and IIT JAM."""
READER = [
    ('andhra-pradesh-gk', 'Andhra Pradesh: History, Geography, Polity, Economy and Culture', 'Andhra Pradesh (APPSC)', ['ap_gk']),
    ('iit-jam-mathematics', 'IIT JAM Mathematics: Core Concepts and Results', 'IIT JAM', ['jam_math']),
    ('iit-jam-physics', 'IIT JAM Physics: Core Concepts and Results', 'IIT JAM', ['jam_phy']),
]
WEBBOOKS = [
    ('appsc-group-1', 'APPSC Group 1: Andhra Pradesh and General Studies', ['APG1'], None),
    ('iit-jam', 'IIT JAM: Mathematics and Physics', ['JAM'], None),
]
WEB_PARTS = {
    'appsc-group-1': [('Part 1: Andhra Pradesh', ['ap_gk']), ('Part 2: Indian History', ['history']), ('Part 3: Indian Polity', ['polity']),
                      ('Part 4: Social Justice, Society and International Relations', ['society', 'upsc_ir1']), ('Part 5: Indian Economy and Planning', ['economy', 'planning']),
                      ('Part 6: Geography and Environment', ['ga1', 'ga5', 'upsc_env1']), ('Part 7: Science and Technology', ['science', 'upsc_sci1', 'upsc_sci2']),
                      ('Part 8: Mental Ability (Paper II)', ['upsc_csat1', 'reasoning', 'maths_a', 'maths_b']), ('Part 9: Current Affairs', ['current'])],
    'iit-jam': [('Part 1: Mathematics (MA)', ['jam_math']), ('Part 2: Physics (PH)', ['jam_phy'])],
}
WEB_SCOPE = {'appsc-group-1': 'both APPSC Group 1 prelims papers, general studies and general aptitude, with a full chapter on Andhra Pradesh',
             'iit-jam': 'the IIT JAM Mathematics (MA) and Physics (PH) syllabi: core definitions, theorems, formulae and worked examples'}
WEBBOOK_OF = {'APG1': 'appsc-group-1', 'JAM': 'iit-jam'}
WEB_COVER = {
    'APG1': {'History and culture': ['History of the Andhra Region', 'Art, Culture and Heritage of Andhra Pradesh'],
             'Constitution, polity, social justice and international relations': ['Polity and Administration of Andhra Pradesh'],
             'Indian and Andhra Pradesh economy and planning': ['Economy and Infrastructure of Andhra Pradesh'],
             'Geography': ['Geography of Andhra Pradesh', 'Andhra Pradesh at a Glance']},
    'JAM': {'Biotechnology (BT), Chemistry (CY), Economics (EN), Geology (GG), Mathematics (MA), Mathematical Statistics (MS), Physics (PH)':
            ['Sequences and Series of Real Numbers', 'Real Analysis: Functions of One Variable', 'Functions of Two or Three Variables', 'Integral Calculus',
             'Differential Equations (JAM)', 'Vector Calculus', 'Group Theory', 'Linear Algebra', 'Mathematical Methods', 'Mechanics and General Properties of Matter',
             'Oscillations, Waves and Optics', 'Electricity and Magnetism', 'Kinetic Theory and Thermodynamics', 'Modern Physics', 'Solid State Physics, Devices and Electronics']},
}
