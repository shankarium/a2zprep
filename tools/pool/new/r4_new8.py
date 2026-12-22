"""Round 4, set 8: MBBS subjects (FMGE, NEET PG, INI-CET)."""
ITEMS = []
def add(t, txt):
    for r in txt.strip().split('\n'):
        p = r.split('|'); assert len(p) == 6 and len(set(p[1:5])) == 4, r
        ITEMS.append(dict(ex=['FMGE', 'NEETPG', 'INICET'], s='Medical Sciences', t=t, sec=None, q=p[0], o=p[1:5], m=p[5], lv='M'))
add('Anatomy', '''
The nerve damaged in a fracture of the surgical neck of the humerus is most often the|axillary nerve|radial nerve|median nerve|ulnar nerve|It winds round the surgical neck and supplies the deltoid.
Wrist drop follows injury to the|radial nerve|median nerve|ulnar nerve|musculocutaneous nerve|The nerve lies in the spiral groove of the humerus.
'Claw hand' of the ring and little fingers is due to a lesion of the|ulnar nerve|radial nerve|axillary nerve|median nerve in the forearm|The medial two lumbricals and the interossei are paralysed.
Winging of the scapula is due to injury to the|long thoracic nerve|thoracodorsal nerve|suprascapular nerve|dorsal scapular nerve|It supplies the serratus anterior.
Foot drop results from injury to the|common peroneal nerve|tibial nerve|femoral nerve|obturator nerve|It winds round the neck of the fibula.
A positive Trendelenburg sign points to weakness of the|gluteus medius and minimus|gluteus maximus|quadriceps|iliopsoas|The superior gluteal nerve supplies them.
The appendix is supplied by the appendicular artery, a branch of the|ileocolic artery|right colic artery|middle colic artery|inferior mesenteric artery|The ileocolic arises from the superior mesenteric artery.
Which structure passes through the foramen ovale?|mandibular nerve|maxillary nerve|middle meningeal artery|facial nerve|The maxillary nerve goes through the foramen rotundum and the middle meningeal artery through the foramen spinosum.
The left recurrent laryngeal nerve hooks round the|arch of the aorta|right subclavian artery|left subclavian artery|pulmonary trunk|The right one hooks round the right subclavian artery.
The thoracic duct opens at the junction of the|left subclavian and internal jugular veins|right subclavian and internal jugular veins|two brachiocephalic veins|azygos vein and superior vena cava|It drains lymph from most of the body.
The oesophageal opening of the diaphragm is at the level of|T10|T8|T12|L1|The vena cava passes at T8 and the aorta at T12.
Meckel's diverticulum is a remnant of the|vitellointestinal duct|allantois|urachus|paramesonephric duct|It lies on the antimesenteric border of the ileum.
''')
add('Physiology', '''
Surfactant is made by|type II pneumocytes|type I pneumocytes|alveolar macrophages|goblet cells|It lowers surface tension and prevents collapse of the alveoli.
The oxygen dissociation curve shifts to the right with|a rise in 2,3-BPG|a fall in temperature|a rise in pH|carbon monoxide|Acidity, carbon dioxide and warmth also shift it to the right.
Most of the filtered sodium is reabsorbed in the|proximal convoluted tubule|loop of Henle|distal tubule|collecting duct|About two-thirds is taken back there.
ADH acts mainly on the|collecting duct|glomerulus|proximal tubule|thin descending limb|It puts aquaporin-2 channels in the cell membrane.
The normal glomerular filtration rate in a young adult is about|125 mL/min|60 mL/min|650 mL/min|25 mL/min|It falls with age.
The 'c' wave of the jugular venous pulse is due to|bulging of the tricuspid valve|atrial contraction|filling of the atrium|opening of the tricuspid valve|The 'a' wave is due to atrial contraction.
The dicrotic notch on the aortic pressure curve is caused by|closure of the aortic valve|opening of the aortic valve|closure of the mitral valve|atrial systole|It marks the end of ejection.
Intrinsic factor is secreted by|parietal cells|chief cells|G cells|mucous neck cells|It is needed to absorb vitamin B12 in the terminal ileum.
Gastrin is released from|G cells of the antrum|S cells of the duodenum|I cells of the duodenum|D cells|S cells release secretin and I cells cholecystokinin.
The hormone that causes milk ejection is|oxytocin|prolactin|oestrogen|progesterone|Prolactin causes milk production.
The resting membrane potential of a large nerve fibre is close to the equilibrium potential of|potassium|sodium|calcium|chloride only|The resting membrane is most permeable to potassium.
Pacinian corpuscles detect|vibration|steady touch|pain|cold|They adapt fast.
''')
add('Biochemistry', '''
The rate-limiting enzyme of glycolysis is|phosphofructokinase-1|hexokinase|pyruvate kinase|aldolase|Fructose 2,6-bisphosphate activates it.
The rate-limiting enzyme of cholesterol synthesis is|HMG-CoA reductase|HMG-CoA synthase|squalene synthase|acetyl-CoA carboxylase|Statins inhibit it.
Von Gierke disease is due to lack of|glucose-6-phosphatase|acid maltase|muscle phosphorylase|debranching enzyme|It causes fasting low sugar and a large liver.
Phenylketonuria is usually due to lack of|phenylalanine hydroxylase|tyrosinase|homogentisate oxidase|cystathionine synthase|Tyrosine becomes an essential amino acid.
Dark urine on standing, with arthritis and dark cartilage, suggests|alkaptonuria|albinism|phenylketonuria|cystinuria|Homogentisate oxidase is lacking.
Lesch–Nyhan syndrome is due to lack of|HGPRT|adenosine deaminase|xanthine oxidase|PRPP synthetase|There is high uric acid with self-injury and movement problems.
Tay–Sachs disease is due to lack of|hexosaminidase A|glucocerebrosidase|sphingomyelinase|alpha-galactosidase A|Glucocerebrosidase is lacking in Gaucher disease.
Vitamin C is needed for the hydroxylation of|proline and lysine|glycine and alanine|serine|tryptophan only|Weak collagen leads to scurvy.
Wernicke's encephalopathy is due to lack of|thiamine|riboflavin|niacin|biotin|It is seen in chronic alcohol use.
Pellagra shows dermatitis, diarrhoea and|dementia|deafness|diabetes|dysphagia|It is due to lack of niacin.
''')
add('Pathology', '''
Caseous necrosis is typical of|tuberculosis|myocardial infarction|acute pancreatitis|stroke|Infarcts of the heart show coagulative necrosis, and those of the brain liquefactive.
Reed–Sternberg cells are seen in|Hodgkin lymphoma|Burkitt lymphoma|multiple myeloma|hairy cell leukaemia|They are often positive for CD15 and CD30.
The Philadelphia chromosome is|t(9;22)|t(8;14)|t(15;17)|t(14;18)|It gives the BCR–ABL fusion of chronic myeloid leukaemia.
Auer rods are found in|acute myeloid leukaemia|acute lymphoblastic leukaemia|chronic lymphocytic leukaemia|chronic myeloid leukaemia|They are common in the promyelocytic type.
Bence Jones proteins in urine suggest|multiple myeloma|nephrotic syndrome|haemolysis|gout|They are free light chains.
Psammoma bodies are seen in|papillary carcinoma of the thyroid|follicular carcinoma of the thyroid|small cell carcinoma of the lung|basal cell carcinoma|They also occur in meningioma and serous tumours of the ovary.
The tumour marker of hepatocellular carcinoma is|alpha-fetoprotein|CA-125|PSA|calcitonin|Calcitonin is raised in medullary carcinoma of the thyroid.
Aschoff bodies are found in|rheumatic heart disease|infective endocarditis|syphilitic aortitis|hypertrophic cardiomyopathy|Anitschkow cells are part of them.
'Spike and dome' on silver stain is typical of|membranous nephropathy|minimal change disease|IgA nephropathy|post-streptococcal glomerulonephritis|There are subepithelial deposits.
Effacement of foot processes as the only change is seen in|minimal change disease|membranous nephropathy|lupus nephritis|Alport syndrome|It is the most common cause of nephrotic syndrome in children.
Owl-eye inclusions are typical of infection with|cytomegalovirus|herpes simplex virus|rabies virus|adenovirus|Negri bodies are seen in rabies.
A microcytic anaemia with low ferritin is due to|iron deficiency|thalassaemia trait|anaemia of chronic disease|sideroblastic anaemia|Ferritin is normal or high in the others.
''')
add('Pharmacology', '''
The drug of choice for paroxysmal supraventricular tachycardia after vagal manoeuvres fail is|adenosine|lignocaine|digoxin|amiodarone|It acts for a few seconds and blocks the AV node.
A dry cough is a known effect of|enalapril|losartan|amlodipine|atenolol|Bradykinin builds up with ACE inhibitors.
The antidote for paracetamol poisoning is|N-acetylcysteine|flumazenil|naloxone|fomepizole|It restores glutathione.
The antidote for methanol poisoning is|fomepizole|physostigmine|pralidoxime|glucagon|It blocks alcohol dehydrogenase; ethanol is the alternative.
Red man syndrome is linked with the rapid infusion of|vancomycin|gentamicin|ceftriaxone|linezolid|It is due to release of histamine.
Grey baby syndrome is caused by|chloramphenicol|tetracycline|erythromycin|sulphonamides|The newborn liver cannot conjugate it.
Which drug commonly causes gingival hyperplasia?|phenytoin|valproate|carbamazepine|levetiracetam|Ciclosporin and nifedipine also cause it.
The mechanism of omeprazole is|inhibition of H⁺/K⁺ ATPase|block of H₂ receptors|block of M₁ receptors|neutralising of acid|It binds the pump irreversibly.
Methotrexate toxicity is treated with|folinic acid|folic acid alone|vitamin B6|mesna|Leucovorin bypasses dihydrofolate reductase.
Haemorrhagic cystitis due to cyclophosphamide is prevented by|mesna|amifostine|dexrazoxane|leucovorin|Mesna binds acrolein in the urine.
The first-line drug class for long-term control of persistent asthma is|inhaled corticosteroids|short-acting beta agonists|oral theophylline|antihistamines|They treat the inflammation.
Aspirin acts on platelets by|irreversible inhibition of cyclo-oxygenase|block of the P2Y12 receptor|block of glycoprotein IIb/IIIa|activation of antithrombin|Clopidogrel blocks P2Y12.
''')
add('Microbiology', '''
The culture medium used for Mycobacterium tuberculosis is|Löwenstein–Jensen medium|MacConkey agar|Thayer–Martin medium|Sabouraud agar|Colonies take weeks to appear.
'Rice water' stools with darting organisms point to|Vibrio cholerae|Shigella|Salmonella Typhi|Campylobacter|TCBS agar gives yellow colonies.
Weil–Felix test is used for|rickettsial infections|typhoid|brucellosis|syphilis|It uses antigens of Proteus.
The vector of kala-azar is the|sandfly|tsetse fly|rat flea|Anopheles mosquito|Phlebotomus argentipes carries it in India.
The infective stage of the malaria parasite for humans is the|sporozoite|merozoite|gametocyte|trophozoite|The female Anopheles injects it.
Autoinfection is typical of|Strongyloides stercoralis|Ascaris lumbricoides|Ancylostoma duodenale|Trichuris trichiura|It can be overwhelming in people with low immunity.
India ink preparation is used to see|Cryptococcus neoformans|Candida albicans|Histoplasma capsulatum|Aspergillus fumigatus|The capsule stands out as a clear halo.
A 'drumstick' appearance of spores is typical of|Clostridium tetani|Clostridium perfringens|Bacillus anthracis|Clostridium botulinum|The spore is round and terminal.
The first marker to appear in blood in acute hepatitis B is|HBsAg|anti-HBs|anti-HBc IgG|anti-HBe|Anti-HBs shows recovery or vaccination.
A catalase-positive, coagulase-positive coccus in clusters is|Staphylococcus aureus|Staphylococcus epidermidis|Streptococcus pyogenes|Enterococcus faecalis|Streptococci are catalase negative.
''')
add('Medicine', '''
A 'water hammer' pulse is typical of|aortic regurgitation|aortic stenosis|mitral stenosis|pericardial effusion|The pulse pressure is wide.
A mid-diastolic rumbling murmur with an opening snap suggests|mitral stenosis|mitral regurgitation|aortic stenosis|ventricular septal defect|The most common cause is rheumatic heart disease.
Pulsus paradoxus is typical of|cardiac tamponade|aortic regurgitation|atrial fibrillation|left ventricular failure|Systolic pressure falls by more than 10 mmHg on breathing in.
Electrical alternans on an ECG suggests|a large pericardial effusion|acute myocardial infarction|hyperkalaemia|pulmonary embolism|The heart swings in the fluid.
The most common site of thrombus that causes pulmonary embolism is the|deep veins of the leg|superficial veins of the arm|right atrium|renal veins|Proximal leg veins are the main source.
Kayser–Fleischer rings are seen in|Wilson disease|haemochromatosis|primary biliary cholangitis|alpha-1 antitrypsin deficiency|Copper collects in Descemet's membrane.
The best first test for hypothyroidism is|serum TSH|total T3|thyroid scan|anti-TPO antibody|TSH rises early in primary disease.
Diabetes mellitus is diagnosed when HbA1c is at least|6.5%|5.7%|6.0%|7.5%|A fasting glucose of 126 mg/dL or more is also diagnostic.
Tender red nodules on the shins with bilateral hilar lymph nodes suggest|sarcoidosis|tuberculosis only|lymphoma only|silicosis|This is Löfgren syndrome when joint pain is also present.
Sudden 'worst headache of life' with neck stiffness suggests|subarachnoid haemorrhage|migraine|tension headache|sinusitis|A non-contrast CT of the head is the first test.
Ascending weakness with loss of reflexes and raised protein with normal cells in CSF suggests|Guillain–Barré syndrome|myasthenia gravis|poliomyelitis|multiple sclerosis|Campylobacter infection may come before it.
The drug of choice for absence seizures is|ethosuximide|carbamazepine|phenytoin|gabapentin|The EEG shows 3 Hz spike and wave.
''')
add('Surgery', '''
Charcot's triad is fever, jaundice and|right upper abdominal pain|low blood pressure|confusion|a palpable mass|It points to acute cholangitis; shock and confusion make Reynolds' pentad.
The most common cause of small bowel obstruction in adults is|adhesions|hernia|tumour|gallstones|They follow earlier surgery.
'Coffee bean' sign on an abdominal X-ray is seen in|sigmoid volvulus|intussusception|pyloric stenosis|perforation|The loop points up from the pelvis.
Free gas under the diaphragm on an erect film shows|perforation of a hollow organ|intestinal obstruction|ascites|subphrenic abscess only|A perforated peptic ulcer is a common cause.
The most common type of thyroid cancer is|papillary|follicular|medullary|anaplastic|It has the best outlook.
A tense, painful calf with pain on passive stretch after a tibial fracture needs|urgent fasciotomy|elevation above the head|a tighter cast|massage|It is compartment syndrome.
In burns, the fluid used in the Parkland formula is|Ringer's lactate|5% dextrose|whole blood|dextran|The volume is 4 mL × kg × % of burn.
Sentinel lymph node biopsy is commonly used in|breast cancer and melanoma|lung cancer|hepatocellular carcinoma|sarcoma|It shows if the first draining node has tumour.
A varicocele is more common on the left as the left testicular vein drains into the|left renal vein|inferior vena cava|internal iliac vein|inferior mesenteric vein|It joins at a right angle.
Tension pneumothorax is first treated by|immediate needle or finger decompression|a chest X-ray|oxygen alone|thoracotomy|It is a clinical diagnosis.
''')
add('Obstetrics and Gynaecology', '''
The normal position of implantation of the ovum is the|upper posterior wall of the uterus|cervix|ampulla of the tube|lower segment|Fertilisation takes place in the ampulla.
The most common site of ectopic pregnancy is the|ampulla of the tube|isthmus|ovary|cervix|The isthmus tends to rupture earlier.
hCG in pregnancy peaks at about|8 to 10 weeks|2 weeks|20 weeks|36 weeks|It then falls to a lower level.
Bishop score is used to judge|readiness of the cervix for induction|fetal lung maturity|pelvic size|blood loss|It looks at dilatation, effacement, station, consistency and position.
The most common cause of female pelvic pain with nodules in the uterosacral ligament is|endometriosis|fibroid|dermoid cyst|cystitis|Pain is often worse with periods.
Screening for cancer of the cervix is mainly for infection with|human papillomavirus|herpes simplex virus|HIV|cytomegalovirus|Types 16 and 18 cause most cases.
A 'snowstorm' appearance on ultrasound with very high hCG suggests|hydatidiform mole|twin pregnancy|missed abortion|fibroid|The uterus is often large for dates.
The diagnosis of PCOS by the Rotterdam criteria needs|any two of three features|all three features|only ultrasound|only raised LH|The features are irregular ovulation, high androgens and polycystic ovaries.
''')
add('Paediatrics', '''
The most common congenital heart disease is|ventricular septal defect|tetralogy of Fallot|transposition of the great arteries|coarctation of the aorta|Tetralogy is the most common cyanotic type after infancy.
'Boot-shaped' heart on X-ray is seen in|tetralogy of Fallot|transposition of the great arteries|total anomalous pulmonary venous return|atrial septal defect|It is due to right ventricular hypertrophy.
A machinery murmur is typical of|patent ductus arteriosus|atrial septal defect|ventricular septal defect|pulmonary stenosis|It is heard through systole and diastole.
The drug used to close a patent ductus in a preterm baby is|indomethacin or ibuprofen|prostaglandin E1|digoxin|furosemide only|Prostaglandin E1 keeps the duct open.
A child who can walk alone, say a few words and drink from a cup is usually about|15 months|6 months|9 months|3 years|Walking alone begins at about 12 to 15 months.
The most common cause of bronchiolitis in infants is|respiratory syncytial virus|influenza virus|Mycoplasma|pneumococcus|It is seen mainly below 2 years.
Bilious vomiting in a newborn must be treated as|malrotation with volvulus until ruled out|normal|reflux|milk allergy|It needs urgent imaging.
Kawasaki disease is treated with aspirin and|intravenous immunoglobulin|oral penicillin|cyclosporine only|heparin|It lowers the risk of coronary aneurysms.
''')
add('Community Medicine', '''
The ability of a test to pick up those who have the disease is|sensitivity|specificity|positive predictive value|reliability|Specificity is the ability to pick out those without the disease.
A study that begins with exposed and unexposed people and follows them is a|cohort study|case–control study|cross-sectional study|ecological study|It gives the relative risk.
The measure of association in a case–control study is the|odds ratio|relative risk|attributable risk|incidence rate|Incidence cannot be found in such a study.
Herd immunity does not protect against|tetanus|measles|polio|diphtheria|Tetanus does not spread from person to person.
The incubation period of measles to the rash is about|14 days|2 days|30 days|60 days|Fever begins at about 10 days.
Disability-adjusted life years add years lost to early death and|years lived with disability|years of schooling|years of work|years in hospital|One DALY is one lost year of healthy life.
The normal distribution has what share of values within two standard deviations of the mean?|about 95%|about 68%|about 99.7%|about 50%|One standard deviation covers about 68%.
The number of new cases in a period divided by the population at risk is the|incidence|prevalence|case fatality rate|proportional mortality|Prevalence counts old and new cases.
''')
add('Ophthalmology, ENT and Dermatology', '''
A cherry-red spot at the macula with sudden painless loss of vision suggests|central retinal artery occlusion|central retinal vein occlusion|retinal detachment|acute glaucoma|The rest of the retina is pale.
Acute angle-closure glaucoma presents with|a painful red eye with a mid-dilated pupil|painless loss of vision over years|floaters only|a small pupil with photophobia|The eye feels stony hard.
Bitot's spots are due to lack of|vitamin A|vitamin C|vitamin D|vitamin E|Night blindness comes early.
Rinne's test is negative in|conductive deafness|sensorineural deafness|normal hearing|presbycusis|Bone conduction is better than air conduction.
The most common site of nosebleed is|Little's area|Woodruff's plexus|the sphenoid sinus|the inferior turbinate|It lies on the front of the septum.
Silvery scales over red plaques on the elbows and knees suggest|psoriasis|eczema|pityriasis rosea|scabies|Scraping gives pin-point bleeding (Auspitz sign).
A 'herald patch' is followed by a rash in|pityriasis rosea|psoriasis|lichen planus|tinea corporis|The rash looks like a fir tree on the back.
Burrows in the finger webs with itching at night suggest|scabies|eczema|dermatitis herpetiformis|ringworm|All close contacts are treated.
''')
add('Forensic Medicine and Psychiatry', '''
Rigor mortis usually appears first, to the eye, in the|eyelids and jaw|legs|fingers|abdomen|It passes downwards.
Cherry-red colour of post-mortem staining is typical of poisoning by|carbon monoxide|phosphorus|arsenic|opium|Cyanide gives a similar bright red colour.
Consent for a medical examination can be given in India by a person above|12 years|7 years|10 years|14 years|Below this age a guardian gives it.
The drug of choice for obsessive–compulsive disorder is|an SSRI|haloperidol|lithium|diazepam|Exposure and response prevention is the main therapy.
Low mood and loss of interest must last for at least how long to diagnose a depressive episode?|2 weeks|2 days|2 months|6 months|Other symptoms such as poor sleep and low energy are also present.
The most common side effect that limits high-potency antipsychotics is|extrapyramidal symptoms|weight loss|high blood pressure|cough|Dopamine is blocked in the nigrostriatal pathway.
''')
add('Orthopaedics, Radiology and Anaesthesia', '''
The most common dislocation of the shoulder is|anterior|posterior|inferior|superior|The axillary nerve may be hurt.
A 'dinner fork' deformity is seen in|Colles' fracture|Smith's fracture|Galeazzi fracture|scaphoid fracture|It is a fracture of the distal radius with dorsal displacement.
Tenderness in the anatomical snuffbox after a fall suggests a fracture of the|scaphoid|lunate|radial styloid only|hamate|The proximal part may lose its blood supply.
A 'sunburst' pattern on X-ray in a teenager's distal femur suggests|osteosarcoma|Ewing sarcoma|giant cell tumour|osteoid osteoma|Codman's triangle may also be seen.
'Onion skin' periosteal reaction is typical of|Ewing sarcoma|osteosarcoma|chondrosarcoma|osteochondroma|It arises in the shaft of long bones in children.
The best first imaging for gallstones is|ultrasound|CT|MRI|plain X-ray|It needs no radiation and is very sensitive.
Malignant hyperthermia is treated with|dantrolene|atropine|neostigmine|naloxone|It follows inhaled agents or suxamethonium in people at risk.
The local anaesthetic most toxic to the heart is|bupivacaine|lignocaine|procaine|chloroprocaine|Lipid emulsion is used in severe toxicity.
''')
