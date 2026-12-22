"""Round 4, set 6: criminal law for RPSC APO (BNS, BNSS, BSA)."""
from r4_new2 import rows as _r, ITEMS as _I
ITEMS = []
def rows(ex, s, t, sec, txt):
    a = len(_I); _r(ex, s, t, sec, txt); ITEMS.extend(_I[a:]); del _I[a:]
L = (['RPAPO'], 'Legal Reasoning')
rows(*L, 'Bharatiya Nyaya Sanhita', None, """
The Bharatiya Nyaya Sanhita, 2023 came into force on:|1 July 2024|1 January 2024|25 December 2023|26 January 2025|It replaced the Indian Penal Code, 1860.
How many sections does the Bharatiya Nyaya Sanhita, 2023 have?|358|511|531|170|The IPC had 511 sections; the BNSS has 531 and the BSA 170.
Which punishment is new in the BNS and was not in the IPC?|community service|fine|forfeiture of property|simple imprisonment|Section 4 lists it for some petty offences.
Murder is defined in the BNS in section:|101|103|100|105|Section 103 gives the punishment for murder.
Punishment for murder is given in which section of the BNS?|103|302|101|109|It was section 302 of the IPC.
Murder by a group of five or more persons on grounds such as race, caste or community is dealt with in the BNS in section:|103(2)|111|113|191|Each member may be punished with death or life imprisonment, and fine.
Theft is defined in the BNS in section:|303|378|304|309|It was section 378 of the IPC.
'Snatching' as a separate offence is in section:|304 of the BNS|303 of the BNS|308 of the BNS|379 of the IPC|It was not a separate offence in the IPC.
Dacoity needs at least how many persons acting together?|five|two|three|seven|It is robbery by five or more persons, section 310 of the BNS.
Extortion is defined in the BNS in section:|308|309|316|318|It is putting a person in fear of injury and so dishonestly inducing delivery of property.
Cheating is defined in the BNS in section:|318|420|316|336|It was section 415, with section 420 for the graver form, in the IPC.
Criminal breach of trust is dealt with in the BNS in section:|316|318|308|324|It needs entrustment of property followed by dishonest use.
Organised crime is dealt with in the BNS in section:|111|113|152|61|Section 112 deals with petty organised crime.
A 'terrorist act' is made an offence in the BNS by section:|113|111|147|226|The definition is close to that in the UAPA.
Acts endangering the sovereignty, unity and integrity of India are punished in the BNS by section:|152|124A|150|197|The word 'sedition' of section 124A of the IPC is not used.
Dowry death is dealt with in the BNS in section:|80|85|304|64|The death must be within seven years of marriage.
Cruelty by the husband or his relative is punished in the BNS by section:|85|80|498|74|Section 86 explains what cruelty means.
Criminal conspiracy is in which section of the BNS?|61|45|34|49|It was section 120A and 120B of the IPC.
An act done by several persons in furtherance of a common intention is now covered by:|section 3(5) of the BNS|section 34 of the BNS|section 190 of the BNS|section 61 of the BNS|It was section 34 of the IPC.
Attempt to murder is in which section of the BNS?|109|307|103|110|It was section 307 of the IPC.
Defamation is dealt with in the BNS in section:|356|499|351|324|Community service is one of its punishments.
Nothing is an offence which is done by a child under the age of:|seven years|ten years|twelve years|sixteen years|This is section 20 of the BNS; from seven to twelve the maturity of the child matters.
The right of private defence of the body begins when:|a reasonable apprehension of danger to the body arises|the first blow lands|the police are told|a serious injury is caused|It lasts as long as the apprehension lasts.
""")
rows(*L, 'Bharatiya Nagarik Suraksha Sanhita', None, """
The first information in a cognizable case is recorded under which section of the BNSS?|173|154|190|210|It may be given orally or by electronic communication, irrespective of the area where the offence took place.
An FIR given by electronic communication must be signed by the informant within:|three days|24 hours|seven days|fifteen days|It is taken on record once it is signed.
Anticipatory bail is dealt with in the BNSS in section:|482|438|480|528|It was section 438 of the CrPC.
The inherent powers of the High Court are saved by which section of the BNSS?|528|482|483|531|It was section 482 of the CrPC.
Maintenance of wives, children and parents is in which section of the BNSS?|144|125|138|163|It was section 125 of the CrPC.
Under section 176(3) of the BNSS a forensic expert must visit the scene in offences punishable with:|seven years or more|three years or more|ten years only|any term|States were given time to bring this in.
The police report on completion of investigation is sent under which section of the BNSS?|193|173|187|210|It was section 173 of the CrPC.
In an offence punishable with death, life imprisonment or ten years or more, default bail becomes due if the investigation is not complete in:|90 days|60 days|180 days|45 days|For other offences the period is 60 days.
An arrested person must be produced before the nearest magistrate within:|24 hours|48 hours|12 hours|72 hours|The time of the journey is not counted; Article 22 of the Constitution also says so.
Trial and judgment in the absence of a proclaimed offender is provided in the BNSS in section:|356|299|84|262|It was not in the CrPC in this form.
A confession before a magistrate is recorded under which section of the BNSS?|183|180|164|23|The magistrate must first explain that the person is not bound to confess.
The recording of search and seizure through audio-video electronic means is required by which section of the BNSS?|105|100|94|185|The recording is sent to the magistrate without delay.
Plea bargaining is not open for an offence punishable with imprisonment of more than:|seven years|three years|five years|ten years|It also does not cover offences against women or children under 14.
""")
rows(*L, 'Bharatiya Sakshya Adhiniyam', None, """
The Bharatiya Sakshya Adhiniyam, 2023 replaced the:|Indian Evidence Act, 1872|Code of Criminal Procedure, 1973|Oaths Act, 1969|Specific Relief Act, 1963|It has 170 sections.
A confession made to a police officer is, under section 23 of the BSA:|not provable against the accused|conclusive proof|always admissible|admissible if in writing|A part that leads to the discovery of a fact may be proved.
A dying declaration is relevant under which section of the BSA?|26|32|23|39|It was section 32 of the Evidence Act.
The certificate needed for electronic records is dealt with in the BSA in section:|63|65|57|61|It was section 65B of the Evidence Act.
Primary evidence is described in the BSA in section:|57|58|60|74|Secondary evidence is in section 58.
Which rule about the number of witnesses is correct?|No particular number is needed to prove a fact|At least two are needed|At least three are needed|One is never enough|This is section 139 of the BSA; evidence is weighed, not counted.
A leading question is one that:|suggests the answer the person asking wants|is asked first|is asked by the judge|has no answer|It may be asked in cross-examination.
The burden of proving a plea of alibi lies on the:|accused|prosecution|court|police|A person must prove a fact that he wishes the court to believe.
Under section 118 of the BSA the court presumes dowry death if, soon before her death, the woman was subjected to:|cruelty or harassment for dowry|any quarrel|divorce proceedings|poverty|The court 'shall presume' it once this is shown.
The opinion of experts is relevant under which section of the BSA?|39|45|26|63|It was section 45 of the Evidence Act.
""")
