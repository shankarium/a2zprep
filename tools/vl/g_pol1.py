from _kit import sc, q, summary, facts, GA
TOPIC = 'Indian Polity and Governance: Constitution and Political System'; PART = 1; SUBJ = GA
TITLE = 'Indian Polity (part 1): The Constitution and Fundamental Rights'
LEAD = 'Making of the Constitution, the Preamble, Fundamental Rights, Directive Principles and Fundamental Duties.'
SCENES = [
 facts('Making the Constitution', 'India\'s Constitution was written by the Constituent Assembly.', [
    ('Dr Rajendra Prasad was the President of the Constituent Assembly.', 'President of the Assembly: Dr Rajendra Prasad'),
    ('Dr B. R. Ambedkar chaired the Drafting Committee.', 'Drafting Committee chair: Dr B. R. Ambedkar'),
    ('The Constitution was adopted on 26 November 1949 and came into force on 26 January 1950, now Republic Day.', 'Adopted 26 Nov 1949 · in force 26 Jan 1950')]),
 q('Who chaired the Drafting Committee of the Constitution?', ['Dr Rajendra Prasad', 'Dr B. R. Ambedkar', 'Jawaharlal Nehru', 'Sardar Patel'], 1, 'Dr B. R. Ambedkar was the chairman of the Drafting Committee.'),
 facts('The Preamble', 'The Preamble describes India as a sovereign, socialist, secular, democratic republic.', [
    ('The words socialist and secular were added by the 42nd Amendment in 1976.', '"Socialist", "secular" added: 42nd Amendment, 1976'),
    ('It promises justice, liberty, equality and fraternity.', 'Justice · Liberty · Equality · Fraternity')]),
 facts('Fundamental Rights', 'Fundamental Rights are in Part 3, Articles 12 to 35.', [
    ('Article 14 gives equality before the law. Article 17 abolishes untouchability.', 'Art 14: equality · Art 17: untouchability abolished'),
    ('Article 21 protects life and personal liberty.', 'Art 21: life and liberty'),
    ('Article 32, the right to constitutional remedies, lets you go to the Supreme Court. Dr Ambedkar called it the heart and soul of the Constitution.', 'Art 32: constitutional remedies')]),
 q('Which Article abolishes untouchability?', ['Article 14', 'Article 17', 'Article 21', 'Article 32'], 1, 'Article 17 abolishes untouchability.'),
 facts('Directive Principles and Duties', 'Two more parts guide the state and citizens.', [
    ('Directive Principles of State Policy are in Part 4. They guide the government but cannot be enforced in court.', 'DPSP: Part IV · not enforceable in court'),
    ('Fundamental Duties are in Part 4A, Article 51A. They were added by the 42nd Amendment in 1976.', 'Duties: Part IVA, Art 51A · 42nd Amendment'),
    ('There are now 11 Fundamental Duties.', '11 Fundamental Duties')]),
 q('Fundamental Duties are given in which Article?', ['Article 32', 'Article 51A', 'Article 44', 'Article 368'], 1, 'Fundamental Duties are listed in Article 51A (Part IVA).'),
 summary(('Adopted 26 November 1949, in force 26 January 1950.', '26 Nov 1949 · 26 Jan 1950'),
         ('Fundamental Rights are Articles 12 to 35; Article 32 is the heart and soul.', 'Arts 12–35 · Art 32'),
         ('Directive Principles are in Part 4; Duties in Article 51A.', 'DPSP Part IV · Duties 51A')),
]
