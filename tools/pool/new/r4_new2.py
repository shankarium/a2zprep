"""Round 4, set 2: law, nursing, dental, biology, insurance and agriculture questions."""
ITEMS = []
GA, LAW, MED = 'General Awareness', 'Legal Reasoning', 'Medical Sciences'
def rows(ex, s, t, sec, txt, lv='M'):
    for ln in txt.strip().split('\n'):
        p = [x.strip() for x in ln.split('|')]
        if len(p) != 6: raise SystemExit(f'bad row {len(p)}: {ln[:90]}')
        ITEMS.append(dict(ex=ex, s=s, t=t, sec=sec, q=p[0], o=p[1:5], m=p[5] if p[5][-1] in '.!?)' else p[5] + '.', lv=lv))
L = (['CLATPG'], LAW)
rows(*L, 'Constitutional law', None, """
The basic structure doctrine was laid down in:|Kesavananda Bharati v State of Kerala|Golaknath v State of Punjab|A. K. Gopalan v State of Madras|Shankari Prasad v Union of India|A 13-judge bench held in 1973 that Parliament cannot destroy the basic structure.
In which case did the Supreme Court hold the right to privacy to be a fundamental right?|K. S. Puttaswamy v Union of India (2017)|M. P. Sharma v Satish Chandra|Kharak Singh v State of UP|ADM Jabalpur v Shivkant Shukla|A nine-judge bench placed it under Article 21.
The expanded meaning of "procedure established by law" as fair, just and reasonable came from:|Maneka Gandhi v Union of India|A. K. Gopalan v State of Madras|Minerva Mills v Union of India|Indira Sawhney v Union of India|The 1978 decision linked Articles 14, 19 and 21.
The 50% ceiling on reservations and the creamy layer rule were stated in:|Indra Sawhney v Union of India|M. R. Balaji v State of Mysore only|Champakam Dorairajan|Ashoka Kumar Thakur only|The nine-judge bench decided it in 1992.
The collegium system for appointing judges grew out of the:|Second and Third Judges Cases|First Judges Case|Habeas Corpus case|Berubari opinion|The cases of 1993 and 1998 gave primacy to the opinion of the Chief Justice with senior judges.
The National Judicial Appointments Commission was struck down in:|2015|2010|2012|2018|The 99th Amendment was held to harm judicial independence.
Which writ is issued to a person holding a public office without authority?|Quo warranto|Mandamus|Certiorari|Prohibition|It asks by what warrant the person holds the office.
Which writ quashes an order already passed by a lower court without jurisdiction?|Certiorari|Prohibition|Mandamus|Habeas corpus|Prohibition stops proceedings before the order is made.
The doctrine that a law made before the Constitution becomes unenforceable to the extent it breaks fundamental rights, but is not dead, is:|eclipse|severability|waiver|colourable legislation|Bhikaji Narain Dhakras applied it.
When only the invalid part of a law is struck down, the court uses the doctrine of:|severability|eclipse|pith and substance|laches|The rest survives if it can stand alone.
To decide whether a law falls in the Union or State List, courts look at its true nature. This is the doctrine of:|pith and substance|eclipse|basic structure|pleasure|Incidental overlap does not make the law invalid.
Which Article gives the Supreme Court power to do complete justice?|Article 142|Article 32|Article 136|Article 141|Article 141 makes its law binding on all courts.
Special leave to appeal is granted under:|Article 136|Article 131|Article 143|Article 226|It is a discretionary power of the Supreme Court.
Which case held that President's Rule under Article 356 is open to judicial review?|S. R. Bommai v Union of India|Minerva Mills v Union of India|Waman Rao v Union of India|Kihoto Hollohan v Zachillhu|The 1994 judgment also called secularism part of the basic structure.
Guidelines against sexual harassment at the workplace were first given in:|Vishaka v State of Rajasthan|Shayara Bano v Union of India|Mary Roy v State of Kerala|Lata Singh v State of UP|The 1997 guidelines held the field until the Act of 2013.
Instant triple talaq was set aside in:|Shayara Bano v Union of India|Shah Bano's case|Danial Latifi v Union of India|Sarla Mudgal v Union of India|The Supreme Court decided it by a 3:2 majority in 2017.
Consensual relations between adults of the same sex were decriminalised in:|Navtej Singh Johar v Union of India|Suresh Koushal v Naz Foundation|NALSA v Union of India|Joseph Shine v Union of India|The Court read down Section 377 IPC in 2018.
The offence of adultery was struck down in:|Joseph Shine v Union of India|Navtej Singh Johar v Union of India|Sowmithri Vishnu v Union of India|Yusuf Abdul Aziz v State of Bombay|Section 497 IPC was held unconstitutional in 2018.
Section 66A of the Information Technology Act was struck down in:|Shreya Singhal v Union of India|Anuradha Bhasin v Union of India|PUCL v Union of India|Romesh Thappar v State of Madras|It was vague and curbed free speech.
Fundamental Duties were added by the:|42nd Amendment|44th Amendment|24th Amendment|86th Amendment|The 86th Amendment added the eleventh duty.
The right to property stopped being a fundamental right by the:|44th Amendment|42nd Amendment|25th Amendment|1st Amendment|It is now a legal right under Article 300A.
Electoral bonds were held unconstitutional in 2024 mainly for violating:|the voters' right to information|the right to property|freedom of trade|the right to equality of parties only|The Association for Democratic Reforms case relied on Article 19(1)(a).
""")
rows(*L, 'Jurisprudence', None, """
"Law is the command of the sovereign backed by a sanction" is the view of:|John Austin|H. L. A. Hart|Savigny|Roscoe Pound|This is the imperative theory of analytical positivism.
The pure theory of law with a Grundnorm was given by:|Hans Kelsen|John Austin|Jeremy Bentham|Salmond|Each norm takes validity from a higher norm.
The view that law is a union of primary and secondary rules belongs to:|H. L. A. Hart|Lon Fuller|Ronald Dworkin|Hans Kelsen|Hart set it out in The Concept of Law.
"Law grows with the growth and strengthens with the strength of the people" sums up the:|historical school|analytical school|natural law school|realist school|Savigny saw law as the spirit of the people.
Social engineering through law is linked with:|Roscoe Pound|Henry Maine|Austin|Ihering only|Law balances competing interests in society.
"The movement of progressive societies has been from status to contract" was said by:|Henry Maine|Savigny|Blackstone|Dicey|It appears in his Ancient Law.
In Hohfeld's scheme, the correlative of a right is a:|duty|no-right|liability|disability|A liberty is matched by a no-right in the other person.
The part of a judgment that binds later courts is the:|ratio decidendi|obiter dicta|dissent|headnote|Obiter remarks have only persuasive value.
A decision given in ignorance of a binding law is:|per incuriam|sub judice|res judicata|ultra vires|It need not be followed as a precedent.
The principle that courts should stand by earlier decisions is:|stare decisis|res judicata|audi alteram partem|lis pendens|Res judicata bars the same parties from fighting the same issue again.
Dworkin criticised positivism for ignoring:|principles|commands|customs|codes|He argued that judges also apply principles, not only rules.
""")
rows(*L, 'Law of contract', None, """
An advertisement offering a reward to anyone who uses a product and falls ill was held to be a valid offer in:|Carlill v Carbolic Smoke Ball Co.|Balfour v Balfour|Harvey v Facey|Felthouse v Bindley|It was a general offer accepted by performance.
A husband's promise of a monthly allowance was held not enforceable, for want of legal intent, in:|Balfour v Balfour|Carlill v Carbolic Smoke Ball Co.|Hadley v Baxendale|Tweddle v Atkinson|Domestic arrangements are presumed not to be contracts.
The rule on remoteness of damage in contract comes from:|Hadley v Baxendale|Donoghue v Stevenson|Rylands v Fletcher|Ashby v White|Section 73 of the Indian Contract Act follows it.
An offer lapses if the acceptance is:|conditional|absolute|in writing|quick|A changed acceptance is a counter-offer.
Consent caused by coercion makes a contract:|voidable at the option of the party forced|void|illegal|valid for both|The innocent party may accept or avoid it.
A contract to do an act that later becomes impossible is:|void when it becomes impossible|voidable|valid|illegal from the start|Section 56 covers frustration.
An agreement in restraint of trade in India is generally:|void|voidable|valid if reasonable in every case|unenforceable only by one side|Section 27 allows an exception for sale of goodwill.
Under Section 25, an agreement without consideration is valid when it is:|made in writing and registered out of natural love and affection between near relatives|oral and between friends|for a large sum|made with a minor|Past voluntary service and a time-barred debt are the other exceptions.
A person who finds goods and takes them into custody has the duties of a:|bailee|owner|seller|agent|Section 71 of the Contract Act says so.
Damages fixed in advance in the contract are governed by:|Section 74|Section 23|Section 10|Section 62|The court gives reasonable compensation up to the sum named.
""")
rows(*L, 'Law of torts', None, """
The neighbour principle in negligence comes from:|Donoghue v Stevenson|Rylands v Fletcher|Ashby v White|Bourhill v Young|The case concerned a snail in a ginger beer bottle.
Strict liability for the escape of dangerous things was laid down in:|Rylands v Fletcher|M. C. Mehta v Union of India|Donoghue v Stevenson|Scott v London Dock Co.|It allows defences such as an act of God.
Absolute liability without exceptions was laid down in India in:|M. C. Mehta v Union of India|Rylands v Fletcher|Municipal Corporation of Delhi v Subhagwanti|State of Rajasthan v Vidhyawati|The Oleum gas leak case set it out.
A wrong without damage that is still actionable is:|injuria sine damno|damnum sine injuria|res ipsa loquitur|volenti non fit injuria|Ashby v White on the right to vote is the example.
Loss suffered without violation of a legal right is:|damnum sine injuria|injuria sine damno|ex turpi causa|actio personalis|The Gloucester Grammar School case is the example.
"The thing speaks for itself" is the maxim:|res ipsa loquitur|volenti non fit injuria|ubi jus ibi remedium|respondeat superior|Negligence is inferred from the event itself.
A master's liability for a servant's wrong in the course of employment is:|vicarious liability|strict liability|absolute liability|joint tort only|The maxim is respondeat superior.
Complete restraint of a person's movement without lawful reason is:|false imprisonment|battery|assault|trespass to goods|Even a short total restraint is enough.
Causing fear of immediate force is:|assault|battery|nuisance|defamation|Battery needs actual contact.
Defamation in a permanent form such as writing is:|libel|slander|malice|innuendo|Slander is spoken. Indian criminal law makes no such difference.
""")
rows(*L, 'Criminal law', None, """
The Bharatiya Nyaya Sanhita replaced the Indian Penal Code from:|1 July 2024|1 January 2024|15 August 2023|1 April 2025|The three new criminal laws began on the same day.
The Code of Criminal Procedure was replaced by the:|Bharatiya Nagarik Suraksha Sanhita, 2023|Bharatiya Nyaya Sanhita, 2023|Bharatiya Sakshya Adhiniyam, 2023|Criminal Law Amendment Act, 2013|The Sakshya Adhiniyam replaced the Evidence Act.
Murder is punished under which section of the BNS?|Section 103|Section 101|Section 302|Section 100|Section 101 defines murder; Section 302 was the old IPC number.
Which new punishment did the BNS add for some minor offences?|Community service|Exile|Whipping|Forfeiture of citizenship|It applies to offences such as petty theft in set cases.
A guilty mind is expressed by the term:|mens rea|actus reus|corpus delicti|locus standi|Both a guilty act and a guilty mind are normally needed.
The right of private defence of the body may extend to causing death when the attack causes fear of:|death or grievous hurt|simple hurt|theft in the open|defamation|Rape, kidnapping and acid attack are also covered.
A child below what age is never criminally liable in India?|7 years|10 years|12 years|14 years|From 7 to 12 years, liability depends on maturity.
Under the BNSS, a statement to a police officer during investigation can be used in court mainly to:|contradict the witness|convict the accused directly|replace oral evidence|grant bail|It is not substantive evidence.
An accused must be produced before a magistrate within:|24 hours of arrest|48 hours|7 days|15 days|Article 22 gives the same right; travel time is excluded.
A first information report filed at any police station regardless of area is called:|a zero FIR|a counter FIR|a chargesheet|a general diary|The BNSS gives it a statutory base.
Bail granted in expectation of arrest is:|anticipatory bail|default bail|interim bail|regular bail|The Sessions Court or High Court may grant it.
Under the BSA, a confession made to a police officer is:|not provable against the accused|always provable|conclusive|a dying declaration|The part leading to discovery of a fact can be proved.
""")
rows(*L, 'Administrative law', None, """
"No one should be a judge in his own cause" is the rule against:|bias|delay|delegation|secrecy|The Latin form is nemo judex in causa sua.
"Hear the other side" is the meaning of:|audi alteram partem|nemo dat quod non habet|ignorantia juris|de minimis|A fair hearing needs notice and a chance to reply.
The rule of law as a principle of the English constitution was explained by:|A. V. Dicey|Montesquieu|Locke|Wade|He spoke of supremacy of law and equality before law.
Separation of powers is most closely linked with:|Montesquieu|Dicey|Austin|Rousseau|He wrote The Spirit of the Laws.
When the legislature gives its law-making power to the executive within limits, it is:|delegated legislation|judicial legislation|a constitutional amendment|an ordinance|Essential legislative functions cannot be delegated.
Unreasonableness so extreme that no sensible authority could reach the decision is called:|Wednesbury unreasonableness|promissory estoppel|legitimate expectation|proportionality|It comes from an English case of 1948.
A promise by the Government on which a citizen acted may be enforced under:|promissory estoppel|res judicata|laches|double jeopardy|Motilal Padampat Sugar Mills is a leading case.
""")
rows(*L, 'International law', None, """
The International Court of Justice has how many judges?|15|9|11|21|They serve nine-year terms.
"Agreements must be kept" is the principle of:|pacta sunt servanda|rebus sic stantibus|jus cogens|opinio juris|It is the base of treaty law.
A rule of international law from which no departure is allowed is:|jus cogens|lex ferenda|comity|soft law|The bans on genocide and slavery are examples.
The sources of international law are listed in Article 38 of the:|Statute of the ICJ|UN Charter|Vienna Convention on the Law of Treaties|Geneva Convention|They are treaties, custom, general principles, and decisions and writings.
The territorial sea of a coastal state extends up to:|12 nautical miles|3 nautical miles|24 nautical miles|200 nautical miles|The exclusive economic zone goes up to 200 nautical miles.
Practice of states plus the belief that it is binding creates:|custom|treaty|comity|soft law|The belief element is opinio juris.
Handing over an accused person to another state for trial is:|extradition|asylum|deportation|exile|It is normally based on a treaty.
""")
rows(*L, 'Family law', None, """
The Hindu Marriage Act was passed in:|1955|1937|1956|1961|The Hindu Succession Act came in 1956.
Daughters became coparceners by birth through the amendment of:|2005|1956|1976|2015|Vineeta Sharma v Rakesh Sharma held in 2020 that the father need not have been alive in 2005.
Divorce by mutual consent under the Hindu Marriage Act is in:|Section 13B|Section 9|Section 10|Section 24|The couple must have lived apart for at least one year.
Restitution of conjugal rights is provided in which section of the Hindu Marriage Act?|Section 9|Section 5|Section 13|Section 25|It was upheld in Saroj Rani v Sudarshan Kumar Chadha.
A Muslim marriage during the iddat period of the wife is:|irregular|void|valid in every way|punishable with death|It becomes regular once the bar is gone.
Mahr in Muslim law is payable to the:|wife|husband|wife's father|Qazi|It is a mark of respect and a debt on the husband.
""")
rows(*L, 'Environmental and intellectual property law', None, """
The polluter pays principle was applied by the Supreme Court in:|Indian Council for Enviro-Legal Action v Union of India|Vishaka v State of Rajasthan|Olga Tellis v Bombay Municipal Corporation|Hussainara Khatoon v State of Bihar|Vellore Citizens' Welfare Forum also relied on it.
The National Green Tribunal was set up under an Act of:|2010|1986|1997|2002|It decides civil cases on environment.
The Environment (Protection) Act of 1986 followed the:|Bhopal gas tragedy|Chernobyl accident|Kedarnath flood|Oleum leak only|It is an umbrella law.
A patent in India lasts for:|20 years from filing|10 years|14 years|60 years|It cannot be renewed after that.
Copyright in a literary work lasts for the life of the author plus:|60 years|50 years|70 years|20 years|The count starts from the year after death.
A trade mark is registered for:|10 years, renewable|20 years, not renewable|60 years|life|It can be renewed again and again.
Compulsory licensing of a patent was first granted in India for the drug:|Nexavar (sorafenib)|Glivec|Crocin|Remdesivir|Natco received it in 2012.
""")
# ---------------------------------------------------------------- CLAT UG: short principle and fact questions
rows(['CLAT'], LAW, 'Principle and facts', None, """
Principle: A person is liable if he enters another's land without permission. Facts: Rohan's kite falls in Sita's garden and he climbs the wall to take it back, harming nothing. Is Rohan liable?|Yes, because he entered without permission|No, because he harmed nothing|No, because the kite was his|Yes, but only if Sita was at home|Trespass to land needs no proof of damage.
Principle: An offer must be communicated before it can be accepted. Facts: A returns a lost dog to its owner, not knowing that a reward was offered. Can A claim the reward?|No, because he did not know of the offer|Yes, because he did the act|Yes, because the owner benefited|No, because dogs are not goods|One cannot accept an offer one does not know about.
Principle: A master is liable for wrongs done by a servant in the course of employment. Facts: A driver on delivery duty hits a cyclist through careless driving. Who can be sued?|Both the driver and the employer|Only the driver|Only the cyclist|No one, as it was an accident|The act was done while doing the master's work.
Principle: A master is not liable for acts of a servant outside his employment. Facts: On his day off, a driver borrows his employer's car without asking and hits a wall. Is the employer liable?|No, the act was outside employment|Yes, because the car is his|Yes, because he employs the driver|No, because walls cannot sue|The use was not for the employer's work.
Principle: A person who consents to a risk cannot sue for harm from it. Facts: A spectator at a cricket match is hurt by a six. Can he sue the batter?|No, he accepted the ordinary risk of the game|Yes, he was injured|Yes, the batter was careless|No, because he had no ticket|This is the maxim volenti non fit injuria.
Principle: An agreement with a minor is void. Facts: Aman, 16, borrows ₹20,000 from Bela by promising to repay in a year. Can Bela sue on the promise?|No, the agreement is void|Yes, once Aman turns 18|Yes, because he received money|No, because it was not written|A minor's agreement cannot be enforced or ratified later.
Principle: Theft is taking movable property out of a person's possession, dishonestly and without consent. Facts: Dev cuts and carries away a tree standing on Esha's land, to sell it. Has he committed theft?|Yes, once cut the tree became movable|No, a tree is immovable|No, trees belong to nature|Yes, only if Esha saw him|Severing the tree from land makes it movable.
Principle: Nothing is an offence if done by accident without criminal intent, during a lawful act done with care. Facts: While chopping wood carefully, the axe head flies off and kills a passer-by. Is the person guilty?|No, it was an accident in a lawful act done with care|Yes, a person died|Yes, axes are dangerous|No, because the passer-by was at fault|All parts of the exception are met.
Principle: Whoever defames another by a false statement that lowers his reputation is liable. Facts: X writes to Y alone that Y is a thief. Is X liable for defamation in civil law?|No, the statement was not shared with a third person|Yes, it was false|Yes, Y felt hurt|No, because letters are private property|Publication to someone other than the person defamed is needed.
Principle: Consideration may move from the promisee or any other person. Facts: A gives land to her daughter on the condition that the daughter pays ₹5,000 a year to A's brother. The daughter promises the brother in writing to pay. Can the brother enforce it?|Yes, consideration from A is enough|No, the brother gave nothing|No, family promises never bind|Yes, only if he pays A|Chinnaya v Ramayya is the Indian authority.
Principle: A contract is voidable if consent was obtained by fraud. Facts: A seller paints over cracks and says the house has no defect. The buyer relies on it. What can the buyer do?|Cancel the contract|Nothing, the buyer should have checked|Only complain to a neighbour|Treat the seller as a thief|Active hiding of a known defect is fraud.
Principle: Mere silence as to facts is not fraud unless there is a duty to speak. Facts: A sells a horse by auction to a stranger and says nothing about its unsound mind. Is it fraud?|No, there was no duty to speak|Yes, silence is always fraud|Yes, horses need certificates|No, because it was cheap|The Contract Act gives this illustration, where the buyer is not the seller's daughter.
Principle: Occupiers must take reasonable care for the safety of lawful visitors. Facts: A shop leaves a wet floor without a sign and a customer slips. Is the shop liable?|Yes, it failed to take reasonable care|No, the customer should look down|No, floors get wet|Yes, only if the customer bought something|A simple warning would have met the duty.
Principle: Self-defence must be in proportion to the threat. Facts: A slaps B. B responds by stabbing A. Can B claim self-defence?|No, the response was out of proportion|Yes, A attacked first|Yes, B was angry|No, because slaps are lawful|The harm caused went far beyond what was needed.
Principle: Necessity excuses harm done in good faith to avoid greater harm. Facts: To stop a fire from spreading, villagers pull down a hut. Are they liable?|No, they acted in good faith to avoid greater harm|Yes, they destroyed property|Yes, unless the owner agreed|No, because huts are cheap|Saving life and property was the greater need.
Principle: Money paid by mistake must be returned. Facts: A bank credits ₹10,000 to the wrong customer, who spends it. Must he repay?|Yes, he received it by mistake|No, the bank was careless|No, he has spent it|Yes, only if he is rich|Section 72 of the Contract Act applies.
Principle: No person can be punished twice for the same offence. Facts: P is convicted of theft and later dismissed from his job for the same act. Is this double punishment?|No, dismissal is a departmental action, not a second prosecution|Yes, both follow one act|Yes, he lost his income|No, because theft is minor|Article 20(2) covers prosecution and punishment by a court.
Principle: An invitation to offer is not an offer. Facts: A shop displays a coat at ₹500 by mistake. A customer insists on buying it at that price. Must the shop sell?|No, a display is only an invitation to offer|Yes, the price tag is a promise|Yes, the customer is always right|No, because coats are movable|The customer makes the offer and the shop may refuse.
Principle: Nuisance is an unreasonable interference with another's enjoyment of land. Facts: A factory runs loud machines every night next to homes. What can the residents claim?|An injunction against the noise|The ownership of the factory|Nothing, business is lawful|Jail for all workers|Continuous noise at night is an unreasonable interference.
Principle: A person who owes a duty of care and breaks it is liable for the foreseeable harm. Facts: A surgeon leaves a cotton swab inside a patient. Is the surgeon liable?|Yes, this is a clear breach of duty|No, surgery has risks|No, the patient gave consent|Yes, only if the patient dies|Consent to surgery is not consent to carelessness.
Principle: Ignorance of law is no excuse. Facts: A tourist breaks a wildlife rule he had never heard of. Can he escape punishment?|No, ignorance of law is no defence|Yes, he is a tourist|Yes, no one told him|No, unless he pays double|Mistake of fact may excuse, mistake of law does not.
Principle: An agreement to do an unlawful act is void. Facts: M pays N ₹50,000 to get him a government job by influence. N fails. Can M recover the money in court?|No, the agreement was unlawful|Yes, N broke his promise|Yes, with interest|No, because it was a gift|Courts do not help either party to an illegal agreement.
Principle: Acceptance must be given in the manner asked for. Facts: An offer says "reply by email only". The other side sends a letter by post. The offeror objects at once. Is there a contract?|No, the acceptance was not in the manner asked for|Yes, a letter is more formal|Yes, silence is acceptance|No, because letters are slow|The offeror insisted on the set manner in time.
Principle: A child below seven years cannot commit an offence. Facts: A six-year-old takes a toy from a shop. Can the child be tried for theft?|No, the child is below seven|Yes, theft is theft|Yes, if the parents agree|No, because toys are cheap|The law treats such a child as unable to form criminal intent.
""")
# ---------------------------------------------------------------- nursing
N = (['NORCET'], MED)
rows(*N, 'Fundamentals of nursing', None, """
The most effective way to prevent hospital-acquired infection is:|hand hygiene|wearing shoe covers|giving antibiotics to all|closing windows|WHO teaches five moments for hand hygiene.
The first step of the nursing process is:|assessment|diagnosis|planning|evaluation|The order is assessment, diagnosis, planning, implementation and evaluation.
The normal respiratory rate of a resting adult is:|12 to 20 breaths a minute|5 to 10|25 to 30|30 to 40|A rate above 20 is tachypnoea.
The best angle for an intramuscular injection is:|90 degrees|15 degrees|30 degrees|45 degrees|Intradermal injections use 10 to 15 degrees.
Which site is preferred for an intramuscular injection in an infant?|Vastus lateralis|Dorsogluteal|Deltoid|Abdomen|The gluteal muscle is poorly developed in infants.
Which position is best for a patient with severe breathlessness?|Fowler's|Trendelenburg|Prone|Lithotomy|Sitting up lets the lungs expand.
For a rectal enema, the patient is placed in:|left lateral position|right lateral position|sitting position|prone position|The sigmoid colon lies on the left, so fluid flows in by gravity.
Before a nasogastric feed, the nurse must first:|check the position of the tube|give water quickly|lay the patient flat|remove the tube|A misplaced tube can send feed to the lungs.
A stage 2 pressure injury shows:|partial-thickness skin loss|intact red skin|full-thickness loss with fat seen|exposed bone|Intact redness is stage 1; bone or muscle is seen in stage 4.
A patient at risk of pressure injury in bed should be turned about every:|2 hours|8 hours|12 hours|24 hours|The schedule is adjusted to the patient's need.
How many ml are there in one teaspoon used for medicines?|5|10|15|2|A tablespoon is 15 ml.
A patient must receive 1,000 ml of fluid in 8 hours. The drop factor is 20 drops/ml. What is the drip rate?|42 drops a minute|21 drops a minute|60 drops a minute|125 drops a minute|1,000 × 20 ÷ 480 minutes = 41.7, about 42.
An order is for 0.25 g of a drug. Tablets are 125 mg each. How many tablets are given?|2|1|4|½|0.25 g = 250 mg, and 250 ÷ 125 = 2.
Which waste goes into the yellow bag under India's biomedical waste rules?|Human anatomical waste and soiled dressings|Glass vials|Plastic tubing|Needles|Red is for recyclable plastic, white for sharps and blue for glass.
Used needles are thrown into a:|white puncture-proof container|yellow bag|black bag|red bag|They should not be recapped.
""")
rows(*N, 'Medical-surgical nursing', None, """
The first sign of low oxygen in the blood is often:|restlessness|cyanosis|slow pulse|coma|Cyanosis is a late sign.
Which finding suggests deep vein thrombosis?|Swelling and pain in one calf|Cold pale feet on both sides|Rash on the leg|Joint clicking|One leg is usually larger and warm.
A patient with chronic lung disease who retains carbon dioxide should usually have an oxygen saturation target of:|88 to 92%|98 to 100%|70 to 80%|95 to 99%|Too much oxygen can worsen carbon dioxide retention in such patients.
The early sign of increased intracranial pressure is:|change in level of consciousness|fixed dilated pupils|slow pulse|decerebrate posture|The other signs come later.
The highest score on the Glasgow Coma Scale is:|15|10|12|20|The lowest score is 3.
A classic symptom of myocardial infarction is:|crushing chest pain spreading to the left arm|pain relieved by food|itching|leg cramps|Sweating and nausea are often present.
Which test is most specific for heart muscle damage?|Troponin|ESR|Amylase|Bilirubin|It rises within hours and stays raised for days.
Before giving digoxin, the nurse checks the:|apical pulse for one full minute|temperature|weight only|urine colour|The dose is held if the adult pulse is below 60 and the doctor is told.
The antidote for heparin overdose is:|protamine sulphate|vitamin K|naloxone|flumazenil|Vitamin K reverses warfarin.
Which insulin can be given intravenously?|Regular insulin|Glargine|NPH|Detemir|Long-acting insulins are not given into a vein.
Cold sweats, tremor and confusion in a patient on insulin suggest:|hypoglycaemia|hyperglycaemia|ketoacidosis|dehydration|Give quick sugar if the patient can swallow.
Rapid deep breathing with a fruity smell suggests:|diabetic ketoacidosis|hypoglycaemia|asthma|uraemia|This is Kussmaul breathing.
After thyroid surgery, tingling around the mouth suggests low:|calcium|potassium|sodium|iron|The parathyroid glands may have been harmed.
A water-seal chest drain that bubbles all the time suggests:|an air leak|normal working|a blocked tube|low suction only|Rise and fall with breathing is normal.
The rule of nines is used to estimate:|the area of a burn|blood loss|fluid intake|the depth of coma|Each adult arm is 9% and each leg 18%.
In the Parkland formula, half of the 24-hour fluid is given in the first:|8 hours from the time of the burn|12 hours|16 hours|4 hours|The other half is given over the next 16 hours.
A patient on dialysis through an arteriovenous fistula should not have, in that arm:|blood pressure taken|a watch in view|gentle exercise|washing|Compression may clot the fistula. Injections are also avoided.
Which diet is advised in hepatic encephalopathy to lower ammonia along with lactulose?|Planned protein with enough calories|High salt|Raw meat|No fluids|Long protein restriction is no longer advised.
""")
rows(*N, 'Community and child health nursing', None, """
BCG vaccine is given to newborns by which route?|Intradermal|Intramuscular|Subcutaneous|Oral|It is given on the left upper arm.
The pentavalent vaccine protects against diphtheria, pertussis, tetanus, hepatitis B and:|Haemophilus influenzae type b|measles|polio|rotavirus|It is given at 6, 10 and 14 weeks in India.
Exclusive breastfeeding is advised for the first:|6 months|3 months|9 months|12 months|Other foods are added after that while breastfeeding goes on.
The cold chain keeps most vaccines between:|2 and 8 °C|−20 and −10 °C|10 and 15 °C|0 and 1 °C|Freezing harms several vaccines.
Koplik spots are seen in:|measles|chickenpox|mumps|rubella|They appear inside the cheek before the rash.
The anterior fontanelle usually closes by about:|18 months|3 months|6 months|36 months|The posterior one closes by 2 to 3 months.
An infant normally doubles its birth weight by:|5 to 6 months|1 month|12 months|24 months|It triples by about one year.
The best measure to treat dehydration from diarrhoea at home is:|oral rehydration solution with zinc|antibiotics|fruit juice|fasting|Feeding should go on.
The incubation period means the time from:|infection to the first symptom|symptom to cure|cure to relapse|birth to vaccination|It helps to fix the quarantine period.
The number of new cases of a disease in a period is its:|incidence|prevalence|mortality|virulence|Prevalence counts old and new cases.
""")
rows(*N, 'Obstetric and psychiatric nursing', None, """
By Naegele's rule, a last period on 10 January gives an expected date of delivery of:|17 October|10 October|17 September|3 October|Add 7 days and 9 months.
The normal fetal heart rate is:|110 to 160 beats a minute|60 to 100|80 to 100|170 to 200|A steady fall below 110 needs attention.
The drug of choice to prevent and treat fits in eclampsia is:|magnesium sulphate|diazepam|phenytoin|furosemide|Check knee jerks, breathing and urine output during use.
The antidote for magnesium sulphate toxicity is:|calcium gluconate|protamine|vitamin K|atropine|Loss of the knee jerk is an early warning.
Heavy bleeding soon after birth with a soft uterus is due to:|uterine atony|cervical tear|a bladder stone|infection|Massage the uterus and give oxytocics as ordered.
The APGAR score is recorded at:|1 and 5 minutes after birth|10 and 30 minutes|1 and 6 hours|birth only|It covers colour, pulse, grimace, activity and breathing.
Folic acid before and in early pregnancy helps to prevent:|neural tube defects|cleft foot|jaundice|anaemia in the father|It is started before conception where possible.
A patient who hears voices that others do not hear has:|auditory hallucination|delusion|illusion|obsession|A delusion is a fixed false belief.
A patient on lithium should have:|regular blood level checks|a salt-free diet|no water|daily X-rays|The safe range is narrow, and salt and water intake should stay steady.
The best reply to a patient who says "No one cares about me" is:|"You are feeling alone. Tell me more about it."|"That is not true."|"Cheer up."|"Why do you say such things?"|Reflecting the feeling opens the talk.
""")
# ---------------------------------------------------------------- dental
D = (['NEETMDS'], MED)
rows(*D, 'Oral pathology and oral medicine', None, """
The most common malignant tumour of the oral cavity is:|squamous cell carcinoma|melanoma|osteosarcoma|lymphoma|Tobacco, areca nut and alcohol are the main causes.
"Tennis court" cells... the finding of thin, sawtooth rete ridges with a band of lymphocytes is typical of:|lichen planus|leukoplakia|pemphigus vulgaris|candidiasis|Civatte bodies may also be seen.
Tzanck cells are seen in:|pemphigus vulgaris|lichen planus|leukoedema|fibroma|The split in pemphigus is above the basal layer.
The direct immunofluorescence pattern in pemphigus vulgaris is:|intercellular "fishnet"|linear at the basement membrane|granular|nuclear|IgG binds to desmoglein.
Wickham's striae are seen in:|lichen planus|leukoplakia|oral submucous fibrosis|erythema multiforme|They are fine white lines, often on the buccal mucosa.
Reed–Sternberg cells are diagnostic of:|Hodgkin lymphoma|Burkitt lymphoma|multiple myeloma|leukaemia|They look like owl's eyes.
A "starry sky" appearance on histology is seen in:|Burkitt lymphoma|ameloblastoma|pleomorphic adenoma|Warthin tumour|Macrophages stand out among sheets of dark cells.
The most common salivary gland tumour is:|pleomorphic adenoma|Warthin tumour|mucoepidermoid carcinoma|adenoid cystic carcinoma|It occurs most often in the parotid gland.
A "Swiss cheese" pattern with perineural spread is typical of:|adenoid cystic carcinoma|pleomorphic adenoma|Warthin tumour|oncocytoma|This is the cribriform pattern.
The cyst linked with the crown of an unerupted tooth is:|dentigerous cyst|radicular cyst|lateral periodontal cyst|nasopalatine cyst|It attaches at the cementoenamel junction.
The most common cyst of the jaws is:|radicular cyst|dentigerous cyst|odontogenic keratocyst|nasolabial cyst|It arises at the root end of a non-vital tooth.
Multiple odontogenic keratocysts are part of:|Gorlin–Goltz syndrome|Peutz–Jeghers syndrome|Gardner syndrome|Sjögren syndrome|Basal cell carcinomas and rib anomalies are other signs.
A "soap bubble" or "honeycomb" look in the posterior mandible suggests:|ameloblastoma|odontoma|cementoblastoma|osteoma|It is a locally aggressive odontogenic tumour.
"Ground glass" bone on a radiograph is typical of:|fibrous dysplasia|osteomyelitis|Paget disease late stage|osteosarcoma|The edges blend with normal bone.
A "sun ray" appearance suggests:|osteosarcoma|osteoma|fibrous dysplasia|odontoma|New bone forms at right angles to the surface.
Blue sclera and brittle bones with opalescent teeth suggest:|osteogenesis imperfecta|osteopetrosis|cleidocranial dysplasia|hypophosphatasia|The defect lies in type I collagen.
Oral submucous fibrosis is strongly linked with:|areca nut chewing|alcohol alone|vitamin C excess|hard brushing|It causes stiffness and reduced mouth opening.
Hairy leukoplakia is caused by:|Epstein–Barr virus|HPV 16|Candida|herpes simplex virus 1|It is seen on the side of the tongue in weak immunity.
Trigeminal neuralgia is first treated with:|carbamazepine|aspirin|penicillin|prednisolone|The pain is short, sharp and triggered by touch.
Bilateral parotid swelling with dry eyes and dry mouth suggests:|Sjögren syndrome|mumps|sialolithiasis|ranula|A labial gland biopsy helps in diagnosis.
""")
ITEMS[-19]['q'] = 'Sawtooth rete ridges with a band of lymphocytes under the epithelium are typical of:'
rows(*D, 'Conservative dentistry and endodontics', None, """
The bacteria most linked with the start of dental caries are:|Streptococcus mutans|Lactobacillus acidophilus|Actinomyces viscosus|Porphyromonas gingivalis|Lactobacilli matter more in the progress of caries.
Enamel begins to dissolve at a critical pH of about:|5.5|7.0|4.0|6.8|Root surfaces dissolve at a higher pH, about 6.2 to 6.7.
A cavity on the pits and fissures of a molar is Black's:|Class I|Class II|Class III|Class V|Class V is on the gingival third of a smooth surface.
A cavity on the proximal surface of an incisor that does not involve the incisal edge is:|Class III|Class IV|Class II|Class VI|Class IV involves the incisal angle.
The acid used to etch enamel is:|37% phosphoric acid|10% citric acid|5% hydrochloric acid|50% sulphuric acid|Etching makes tiny pores for resin tags.
Sodium hypochlorite is used in root canals mainly because it:|dissolves tissue and kills bacteria|removes the smear layer fully|hardens dentin|seals the apex|EDTA removes the inorganic part of the smear layer.
The core material used most often to fill root canals is:|gutta-percha|silver amalgam|zinc phosphate|composite resin|It is used with a sealer.
MTA is used for:|root-end filling and perforation repair|temporary fillings only|bleaching|impressions|It sets in moisture and is kind to tissue.
Sharp pain that stops as soon as the cold stimulus is removed suggests:|reversible pulpitis|irreversible pulpitis|pulp necrosis|apical abscess|Lingering pain points to irreversible pulpitis.
Pain on biting that is sharp on release suggests:|cracked tooth|dentin hypersensitivity|pericoronitis|fluorosis|A bite test on single cusps helps.
The maxillary first molar's extra canal is usually in the:|mesiobuccal root|distobuccal root|palatal root|none|It is called MB2.
Glass ionomer cement releases:|fluoride|chloride|mercury|eugenol|It also bonds chemically to tooth structure.
The gamma-2 phase of dental amalgam is the:|weakest and most prone to corrosion|strongest|hardest|only phase with silver|High-copper alloys nearly remove it.
""")
rows(*D, 'Periodontics', None, """
The probing depth of a healthy gingival sulcus is about:|1 to 3 mm|4 to 6 mm|7 to 9 mm|0 mm only|Deeper readings suggest a pocket.
Which bacterium belongs to the "red complex"?|Porphyromonas gingivalis|Streptococcus sanguinis|Veillonella parvula|Streptococcus mutans|The others are Tannerella forsythia and Treponema denticola.
The most common drug linked with gingival overgrowth among these is:|phenytoin|paracetamol|amoxicillin|metformin|Ciclosporin and nifedipine can also cause it.
Clinical attachment level is measured from the:|cementoenamel junction|gingival margin|incisal edge|mucogingival junction|Probing depth is measured from the gingival margin.
The principal fibres that resist vertical chewing forces most are the:|oblique fibres|apical fibres|alveolar crest fibres|horizontal fibres|They are also the most numerous.
Punched-out painful papillae with bad breath suggest:|necrotising gingivitis|chronic gingivitis|desquamative gingivitis|pericoronitis|Stress, smoking and poor immunity raise the risk.
Subgingival calculus is best removed with:|curettes|explorers|a probe|burnishers|Gracey curettes are area-specific.
Biologic width is about:|2 mm|5 mm|0.5 mm|8 mm|It is the junctional epithelium plus the connective tissue attachment.
A Miller class I recession:|does not reach the mucogingival junction and has no bone loss between teeth|has severe bone loss|goes past the junction with tooth malposition|always needs extraction|Full root coverage can be expected.
Guided tissue regeneration uses a barrier to keep out:|epithelium|bone cells|periodontal ligament cells|blood|It gives time for ligament cells to grow back.
""")
rows(*D, 'Orthodontics and pedodontics', None, """
In Angle's class I occlusion, the mesiobuccal cusp of the upper first molar meets the lower first molar's:|buccal groove|distal pit|mesial edge|lingual cusp|This is the key of occlusion.
A child's profile with a retruded lower jaw is most often seen in Angle's:|class II|class I|class III|class IV|The lower molar is distal to its normal relation.
The primary teeth number:|20|24|28|32|There are no premolars in the primary set.
The first permanent tooth to erupt is usually the:|first molar|canine|second premolar|third molar|It erupts at about six years.
Leeway space is the difference in size between:|primary canine and molars and their successors|upper and lower arches|incisors only|first and second molars|It is larger in the lower arch.
Space lost early after loss of a primary second molar is prevented by a:|space maintainer|night guard|full crown|denture|A band and loop is a common type.
A knocked-out permanent tooth is best kept in:|milk|tap water|dry tissue|alcohol|Replanting within 30 minutes gives the best result.
Early childhood caries usually spares the:|lower incisors|upper incisors|upper molars|lower molars|The tongue and saliva protect them.
The ideal water fluoride level advised to prevent caries is about:|0.7 to 1 ppm|5 ppm|10 ppm|0.01 ppm|Higher levels during tooth formation cause fluorosis.
Pulpotomy means removal of the:|coronal pulp|whole pulp|root tip|crown|The root pulp is kept alive.
The centre of resistance of a single-rooted tooth lies at about:|one-third to half of the root length from the alveolar crest|the incisal edge|the apex|the crown centre|A force through it moves the tooth bodily.
Light continuous orthodontic force causes mainly:|frontal resorption|undermining resorption|ankylosis|necrosis of the pulp|Heavy force cuts blood flow and causes hyalinisation.
""")
rows(*D, 'Prosthodontics and dental materials', None, """
The Kennedy class with bilateral free-end saddles is:|class I|class II|class III|class IV|Class II is a unilateral free-end saddle.
The Kennedy class that has no modification is:|class IV|class I|class II|class III|It crosses the midline in front of the remaining teeth.
The post-dam area lies at the:|posterior border of the upper denture|labial flange|lower ridge crest|buccal shelf|It gives a better seal for retention.
The primary stress-bearing area of the lower complete denture is the:|buccal shelf|ridge crest|lingual flange|retromolar pad only|Its bone lies at right angles to the force.
Alginate impressions must be poured soon because they:|lose or take up water|melt|harden the stone|release gas|Shrinkage is by syneresis and swelling by imbibition.
Which impression material has the best dimensional stability?|Addition silicone|Alginate|Condensation silicone|Agar|It gives off no by-product on setting.
The ratio of water to powder in dental stone affects its:|strength|colour only|smell|taste|More water makes it weaker.
The Bennett angle relates to the movement of the:|non-working condyle|working condyle|incisors|tongue|It is seen in side movement of the jaw.
Porcelain bonds to metal in a crown mainly through:|a chemical bond with the oxide layer|glue|screws|air pressure|Mechanical and compressive bonding also help.
The minimum clearance for a full metal crown on the functional cusp is about:|1.5 mm|0.2 mm|4 mm|5 mm|About 1 mm is enough on the other cusps.
""")
rows(*D, 'Oral surgery and radiology', None, """
The nerve most at risk in removing a lower third molar is the:|inferior alveolar nerve|facial nerve|infraorbital nerve|greater palatine nerve|The lingual nerve is also at risk.
Dry socket usually begins how long after extraction?|2 to 4 days|at once|2 weeks|1 month|Loss of the clot exposes the bone.
Ludwig's angina involves the submandibular, sublingual and:|submental spaces|parotid spaces|buccal spaces|temporal spaces|It can block the airway, so this comes first.
The commonest site of a mandibular fracture from a blow to the chin is the:|condyle|coronoid|ramus|symphysis lingual plate|The force passes back to the condylar neck.
A Le Fort II fracture is also known as:|pyramidal fracture|Guérin fracture|craniofacial separation|blow-out fracture|Le Fort III is craniofacial separation.
The adult maximum dose of lignocaine with adrenaline is about:|7 mg/kg|2 mg/kg|15 mg/kg|20 mg/kg|Without adrenaline it is about 4.5 mg/kg.
The local anaesthetic nerve block for all lower teeth on one side is the:|inferior alveolar nerve block|infraorbital block|mental block|posterior superior alveolar block|The buccal nerve needs a separate injection for soft tissue near the molars.
On a bitewing radiograph, one best sees:|proximal caries and crestal bone|root tips|the maxillary sinus|the condyle|It shows upper and lower crowns together.
The paralleling technique places the film:|parallel to the long axis of the tooth|at right angles to the tooth|against the palate only|outside the mouth|It gives less distortion than the bisecting technique.
The SLOB rule helps to find:|whether an object is buccal or lingual|the size of a cyst|bone density|the age of a patient|Same lingual, opposite buccal.
The cells most sensitive to radiation are those that:|divide often and are immature|are fully mature|are in muscle|are in nerve|This is the law of Bergonié and Tribondeau.
""")
# ---------------------------------------------------------------- insurance, agriculture
rows(['LICAAO'], GA, 'Insurance awareness', 'Insurance and Financial Market Awareness', """
Insurance in India is regulated by:|IRDAI|SEBI|RBI|PFRDA|Its head office is in Hyderabad.
Life Insurance Corporation of India was formed in:|1956|1935|1969|1972|About 245 insurers and provident societies were merged.
General insurance business in India was nationalised with effect from:|1973|1956|1991|1999|The Act was passed in 1972.
The duty to disclose all material facts is the principle of:|utmost good faith|indemnity|subrogation|proximate cause|Both the insurer and the insured are bound by it.
The principle that the insured should not make a profit from a loss is:|indemnity|insurable interest|contribution|utmost good faith|It does not apply to life insurance, as life has no fixed price.
After paying a claim, the insurer takes over the insured's rights against a third party. This is:|subrogation|contribution|assignment|nomination|It stops double recovery.
When two insurers share a loss on the same risk, the principle is:|contribution|subrogation|indemnity only|waiver|Each pays its share of the loss.
Insurable interest in life insurance must exist:|at the time of taking the policy|only at the time of claim|never|after five years|In marine insurance it is needed at the time of loss.
The nearest and most effective cause of a loss is the:|proximate cause|remote cause|root cause|moral hazard|Claims depend on whether this cause is covered.
A person who decides whether to accept a risk and at what premium is the:|underwriter|actuary|surveyor|agent|An actuary works out the rates from data.
Insurance bought by an insurer to cover its own risk is:|reinsurance|double insurance|co-insurance|group insurance|GIC Re is the Indian reinsurer.
The amount paid when a policyholder gives up a policy before maturity is the:|surrender value|sum assured|bonus|claim amount|It is payable once the policy has run for a set time.
A policy with reduced cover after premiums stop is a:|paid-up policy|lapsed policy|void policy|new policy|The sum assured is reduced in proportion.
The free-look period in life insurance lets a buyer:|return the policy after reading it|skip the first premium|change the nominee free|get a double bonus|The present rules allow 30 days.
A plan that gives cover and invests in market-linked funds is a:|ULIP|term plan|annuity|endowment without profits|The policyholder bears the investment risk.
A policy that covers a group of employees under one contract is:|group insurance|joint life policy|whole life policy|money-back policy|The employer holds the master policy.
A money-back policy pays:|part of the sum assured at set intervals|only on death|only on maturity|only hospital bills|The rest is paid at the end with bonus.
An accident benefit added to a basic policy for extra premium is a:|rider|bonus|loading|deductible|Critical illness cover is another example.
Pradhan Mantri Jeevan Jyoti Bima Yojana gives life cover of:|₹2 lakh|₹1 lakh|₹5 lakh|₹30,000|The yearly premium is ₹436.
Pradhan Mantri Suraksha Bima Yojana covers:|accidental death and disability|any death|hospital bills|crop loss|The yearly premium is ₹20 for cover of ₹2 lakh.
The part of a claim that the insured pays himself is the:|deductible|premium|bonus|commission|A higher deductible lowers the premium.
An increase in risk caused by careless behaviour of the insured is:|moral hazard|physical hazard|pure risk|speculative risk|The person takes less care because he is insured.
Which risk can be insured?|Pure risk|Speculative risk|Loss in gambling|Fall in fashion|A pure risk has only loss or no loss.
The insurance ombudsman hears complaints of:|individual policyholders|insurers against the government|brokers only|foreign insurers|It is a free service and works within set limits.
The certificate issued as proof of a temporary cover before the policy is a:|cover note|proposal form|endorsement|prospectus|A change to a policy is made by an endorsement.
""")
rows(['NABARD'], GA, 'Agriculture and rural development', 'Agriculture and Rural Development', """
Which soil is most suited to cotton in India?|Black soil|Laterite soil|Desert soil|Peaty soil|It holds moisture well and is also called regur.
The rabi season crops are sown in:|October to December|June to July|March to April|August|Wheat, gram and mustard are rabi crops.
A short-season crop grown between rabi and kharif is called:|zaid|jhum|ratoon|cover crop|Watermelon and cucumber are examples.
Growing two or more crops on the same field at the same time is:|intercropping|crop rotation|monoculture|fallowing|It lowers the risk of total loss.
The crop that adds nitrogen to soil is:|a legume|wheat|maize|cotton|Root nodules hold Rhizobium bacteria.
Urea contains about what share of nitrogen?|46%|18%|60%|12%|It is the most used nitrogen fertiliser in India.
DAP mainly supplies nitrogen and:|phosphorus|potassium|zinc|sulphur|Its grade is 18-46-0.
Vermicompost is made with the help of:|earthworms|bees|algae|termites|It improves soil structure as well as nutrients.
Drip irrigation is best known for:|saving water at the root zone|flooding the field|raising salinity|cooling the air|It also allows fertiliser to be given with water.
The Green Revolution in India mainly raised the output of:|wheat and rice|pulses|cotton|oilseeds|High-yield seeds, irrigation and fertiliser drove it.
Operation Flood is linked with:|milk|fish|eggs|oilseeds|Verghese Kurien led it through the NDDB.
The Blue Revolution refers to:|fisheries|dairy|poultry|honey|The Yellow Revolution was for oilseeds.
Minimum support prices are recommended by the:|Commission for Agricultural Costs and Prices|NITI Aayog|FCI|NABARD|The Union Cabinet gives the final approval.
The body that buys and stores foodgrains for the central pool is:|FCI|NAFED|APEDA|TRIFED|It was set up in 1965.
Soil with a pH below 7 is:|acidic|alkaline|neutral|saline only|Lime is added to correct strong acidity.
Gypsum is used to improve:|alkaline (sodic) soil|acidic soil|sandy soil|peat|Calcium replaces the sodium.
The National Rural Livelihoods Mission works mainly through:|women's self-help groups|private banks|contractors|schools|It is also called DAY-NRLM.
Watershed management aims to conserve:|soil and water|electricity|minerals|labour|It treats land from ridge to valley.
Negotiable warehouse receipts help farmers to:|borrow against stored produce|avoid harvest|get free seed|sell land|They need not sell at the low harvest price.
The e-NAM platform links:|agricultural markets online|banks|seed companies|railway stations|It began in April 2016.
The breed Murrah is a:|buffalo|cow|goat|sheep|It is known for high milk yield.
Jersey and Holstein Friesian are breeds of:|cattle|poultry|goat|pig|They are used in crossbreeding for milk.
The scientific rearing of bees is:|apiculture|sericulture|pisciculture|viticulture|Sericulture is the rearing of silkworms.
A farmer producer company is owned by its:|farmer members|sponsor bank|state government|traders|It gives small farmers better bargaining power.
The Kisan Credit Card scheme was started in:|1998|1982|2004|2015|It was based on a NABARD model scheme.
Zero tillage means sowing:|without ploughing the field|with double ploughing|only after rain|in nursery beds|It saves time, fuel and soil moisture.
Which nutrient shortage first turns the older leaves yellow?|Nitrogen|Iron|Calcium|Boron|Nitrogen moves from old leaves to new ones.
Khaira disease of rice is due to lack of:|zinc|iron|boron|copper|Zinc sulphate is sprayed to correct it.
Contour ploughing is done to:|reduce soil erosion on slopes|dry the field|kill weeds with heat|raise salinity|Furrows run across the slope.
The Rural Infrastructure Development Fund is managed by:|NABARD|RBI|SIDBI|FCI|Banks that miss priority sector targets put money in it.
Mixed farming means:|raising crops and livestock together|growing two crops|using two fertilisers|farming by two families|Manure and fodder are shared between them.
A tensiometer measures:|soil moisture tension|rainfall|wind speed|soil colour|It shows when to irrigate.
""")
