"""Round 4, set 4: more dental and nursing questions."""
from r4_new2 import rows as _r, ITEMS as _I
ITEMS = []; MED = 'Medical Sciences'
def rows(ex, s, t, sec, txt):
    a = len(_I); _r(ex, s, t, sec, txt); ITEMS.extend(_I[a:]); del _I[a:]
D, N = (['NEETMDS'], MED), (['NORCET'], MED)
rows(*D, 'Dental anatomy and oral histology', None, """
The largest permanent tooth by crown width in the mouth is usually the:|first molar|canine|second premolar|third molar|The mandibular first molar is the widest from front to back.
The longest tooth in the mouth is the:|maxillary canine|mandibular canine|maxillary first molar|mandibular lateral incisor|Its root is also the longest.
The cusp of Carabelli is found on the:|maxillary first molar|mandibular first molar|maxillary canine|mandibular second premolar|It lies on the mesiolingual cusp.
Enamel is formed by:|ameloblasts|odontoblasts|cementoblasts|fibroblasts|Ameloblasts come from ectoderm and are lost after eruption.
Dentin is formed by:|odontoblasts|ameloblasts|osteoclasts|cementoclasts|They stay alive at the edge of the pulp.
Cementum with cells is found mainly at the:|apical third of the root|cervical third|crown|enamel surface|The cervical part is mostly acellular.
The hardest tissue of the body is:|enamel|dentin|cementum|cortical bone|About 96% of it by weight is mineral.
Dentin formed after the root is complete, at a slow rate, is:|secondary dentin|primary dentin|mantle dentin|predentin|Tertiary dentin forms in reply to injury.
The neonatal line is seen in:|primary teeth and first permanent molars|all permanent teeth|third molars only|incisors of adults only|It marks the change at birth.
Enamel spindles are:|odontoblast processes that cross into enamel|fractures|lines of Retzius|protein bands|They are found at the dentinoenamel junction.
A premolar that often has two roots is the:|maxillary first premolar|maxillary second premolar|mandibular first premolar|mandibular second premolar|One root is buccal and the other palatal.
The fibres that enter cementum and bone are called:|Sharpey's fibres|Tomes' fibres|Korff fibres|oxytalan fibres|They anchor the tooth in its socket.
The first evidence of tooth development in the embryo is seen at about:|6 weeks|12 weeks|20 weeks|2 weeks|It appears as the dental lamina.
The stage of tooth development after the bud stage is the:|cap stage|bell stage|crown stage|root stage|The order is bud, cap, bell.
Root shape is guided by:|Hertwig's epithelial root sheath|the enamel knot|the dental papilla alone|the oral mucosa|Its remains are the cell rests of Malassez.
Taste buds are most numerous in the:|circumvallate papillae|filiform papillae|gingiva|hard palate|Filiform papillae have none.
""")
rows(*D, 'Oral pathology and oral medicine', None, """
Pindborg tumour is another name for:|calcifying epithelial odontogenic tumour|ameloblastoma|adenomatoid odontogenic tumour|odontoma|It shows Liesegang rings and amyloid.
The adenomatoid odontogenic tumour is most common in the:|anterior maxilla of young females|posterior mandible of old men|condyle|hard palate|It is often around an unerupted canine.
Which virus is most linked with cancer of the oropharynx?|HPV 16|HSV 1|EBV|CMV|It is seen more in younger patients who do not smoke.
A white patch that can be wiped off is usually:|candidiasis|leukoplakia|lichen planus|leukoedema|It leaves a red surface.
Which has the highest chance of being malignant or turning so?|Erythroplakia|Leukoedema|Linea alba|Geographic tongue|Many lesions show dysplasia or carcinoma at biopsy.
Fordyce spots are:|ectopic sebaceous glands|early cancer|fungal colonies|fat cells|They are harmless yellow spots.
A blue swelling on the floor of the mouth from the sublingual gland is a:|ranula|epulis|torus|haematoma of the tongue|It is a type of mucocele.
Koplik spots are a sign of:|measles|mumps|scarlet fever|diphtheria|They come before the skin rash.
Hutchinson's incisors and mulberry molars are seen in:|congenital syphilis|fluorosis|rickets|amelogenesis imperfecta|Eye and ear problems complete Hutchinson's triad.
"Moth-eaten" bone on a radiograph suggests:|osteomyelitis|fibrous dysplasia|osteoma|torus|Dead bone is called a sequestrum.
Medication-related osteonecrosis of the jaw is linked with:|bisphosphonates|penicillins|antacids|statins|Denosumab can also cause it.
Burning mouth in a patient with a smooth red tongue suggests lack of:|iron or vitamin B₁₂|vitamin K|vitamin D|iodine|Atrophic glossitis is the sign.
""")
rows(*D, 'Conservative dentistry and endodontics', None, """
The most common cause of failure of root canal treatment is:|incomplete cleaning and sealing of canals|allergy|use of a rubber dam|a short appointment|Bacteria left behind keep the infection alive.
The working length of a canal usually ends at the:|apical constriction|radiographic crown|middle of the root|pulp chamber floor|It lies about 0.5 to 1 mm short of the apex.
Rubber dam is used mainly to:|isolate the tooth|whiten the tooth|hold the tongue still for X-rays|cool the bur|It also stops swallowing of small instruments.
Internal bleaching can lead to:|external cervical resorption|caries|attrition|fluorosis|A barrier below the crown lowers the risk.
A pink tooth is a sign of:|internal resorption|fluorosis|tetracycline stain|caries arrest|Pulp tissue shows through the thin crown.
The C-factor in composite restorations is the ratio of:|bonded to unbonded surfaces|filler to resin|light to time|length to width|A high value gives more shrinkage stress.
Composite shrinks during setting. The effect is lowered by:|placing it in increments|using more light at once|skipping etching|adding water|Small layers reduce stress.
Which irrigant removes the inorganic part of the smear layer?|EDTA|Sodium hypochlorite|Saline|Hydrogen peroxide|It is a chelating agent used at about 17%.
Zinc oxide eugenol should not be used under composite because eugenol:|stops the resin from setting well|stains enamel|dissolves dentin|expands|It interferes with polymerisation.
An avulsed tooth dry for over an hour most often later shows:|replacement resorption|normal ligament healing|caries|pulp stones|The dead ligament cells lead to ankylosis.
""")
rows(*D, 'Periodontics', None, """
The first cells to reach the site in early gingivitis are:|neutrophils|plasma cells|lymphocytes only|fibroblasts|Plasma cells mark the established lesion.
Bleeding on probing is mainly a sign of:|inflammation|healthy gums|tooth decay|bone growth|Its absence is a good sign of stability.
A furcation that a probe can pass through completely is Glickman grade:|III|I|II|0|In grade IV the opening can also be seen.
A pocket with its base below the bone crest is:|infrabony|suprabony|gingival|false|It is often linked with vertical bone loss.
The best aid to clean between teeth with open spaces is:|an interdental brush|dental floss only|a toothpick|mouthwash|Floss is better for tight contacts.
Chlorhexidine mouthwash commonly causes:|brown staining of teeth|loss of teeth|bleeding|bad breath|Taste may also change for a time.
Which systemic disease is most linked with severe periodontitis?|Diabetes mellitus|Migraine|Asthma|Myopia|Poor sugar control makes the disease worse.
The junctional epithelium attaches to the tooth by:|hemidesmosomes|Sharpey's fibres|cementum|tight junctions only|It renews itself quickly.
""")
rows(*D, 'Orthodontics and pedodontics', None, """
The distance between the upper and lower incisors in the horizontal plane is:|overjet|overbite|crossbite|open bite|Overbite is the vertical overlap.
Thumb sucking over a long time commonly leads to:|anterior open bite and proclined upper incisors|deep bite|class III profile|crowded lower molars|The palate may also become narrow.
In cephalometrics, the angle ANB shows the relation of the:|upper and lower jaws|teeth and lips|skull and spine|molars|The normal value is about 2°.
Frankel's behaviour rating 4 means a child who is:|definitely positive|definitely negative|negative|asleep|The scale runs from 1 to 4.
"Tell, show, do" was introduced by:|Addelston|Frankel|Skinner|Pinkham|It prepares the child step by step.
Stainless steel crowns in children are mainly used for:|badly decayed primary molars|incisor whitening|space closure|deep bite|They cover the whole crown.
A pit and fissure sealant is best placed:|soon after the tooth erupts|after ten years|after caries starts deeply|only in adults|It blocks food and bacteria from the fissures.
The sum of the widths of the lower incisors is used to predict canines and premolars in:|Moyers' analysis|Bolton's analysis|Pont's index|Wits appraisal|Bolton compares upper and lower tooth size.
Serial extraction usually starts with the:|primary canines|permanent canines|second molars|central incisors|The order is primary canine, primary first molar, first premolar.
A functional appliance works best during:|the growth period|old age|infancy|after 25 years|It uses growth to correct the jaw relation.
""")
rows(*D, 'Prosthodontics and dental materials', None, """
The retention of a complete denture depends most on:|adhesion, cohesion and peripheral seal|the colour of teeth|the weight of the denture|tooth size|Saliva forms the thin film needed.
The freeway space is the difference between:|vertical dimension at rest and in occlusion|centric relation and centric occlusion|upper and lower ridge width|two condyles|It is usually 2 to 4 mm.
Centric relation is a relation of:|the mandible to the maxilla|tooth to tooth|lip to tooth|tongue to palate|It does not depend on tooth contact.
Which margin design is preferred for a full metal crown?|Chamfer|Shoulder with bevel only|Knife edge always|No margin|A shoulder is used for all-ceramic crowns.
The rest of a removable partial denture mainly gives:|support|colour|flexibility|speech|It stops the denture from sinking into the tissue.
The setting expansion of dental plaster is controlled by:|potassium sulphate and borax|sugar|alcohol|fluoride|Accelerators and retarders change the setting behaviour.
Heat-cured acrylic becomes porous if:|it is heated too fast|it is polished|water is cold|it is trimmed|The monomer boils and leaves bubbles.
The most suitable cement for a translucent ceramic veneer is:|resin cement|zinc phosphate|zinc oxide eugenol|polycarboxylate|It bonds well and matches the shade.
Titanium is used for implants because it:|joins with bone|is magnetic|dissolves slowly|is the cheapest metal|This is osseointegration, described by Brånemark.
An immediate denture is one that is:|placed just after extraction|made in a day for old patients|kept only at night|made of metal|The patient is not left without teeth.
""")
rows(*D, 'Oral surgery and radiology', None, """
The first step in managing a conscious patient who faints in the chair is to:|lay the patient flat with legs raised|give adrenaline|start chest compressions|give insulin|Blood flow to the brain improves.
The drug of choice in anaphylaxis is:|adrenaline given intramuscularly|hydrocortisone tablet|paracetamol|atropine|The usual adult dose is 0.5 ml of 1:1000.
The space that lies between the medial pterygoid and the ramus is the:|pterygomandibular space|submental space|canine space|parotid space|The inferior alveolar nerve block is given here.
Trismus after a nerve block is usually due to injury of the:|medial pterygoid|masseter|temporalis|digastric|It gets better with heat and exercises.
Winter's classification is used for:|impacted third molars|jaw fractures|caries|cysts|It is based on the angle of the tooth.
Oroantral communication most often follows removal of the:|upper first molar|lower first molar|upper lateral incisor|lower canine|Its roots are close to the sinus.
The Caldwell–Luc approach opens the:|maxillary sinus|frontal sinus|orbit|temporomandibular joint|It goes through the canine fossa.
In dental X-ray tubes, the target is made of:|tungsten|copper|aluminium|lead|It has a high melting point and atomic number.
Aluminium filters in an X-ray machine:|remove soft, low-energy rays|increase the dose|colour the film|stop all rays|The patient's skin dose falls.
A film that is too light may be due to:|underexposure|overdevelopment|too much current|a hot developer|Too short a developing time gives the same result.
The best view for fractures of the mandibular condyle is the:|reverse Towne's view|Waters' view|bitewing|occlusal view|Waters' view shows the maxillary sinuses.
Osteoradionecrosis is most common in the:|mandible|maxilla|zygoma|nasal bone|It has a poorer blood supply.
""")
rows(*D, 'Public health dentistry', None, """
The DMFT index measures:|caries experience|gum disease|malocclusion|fluorosis|It counts decayed, missing and filled teeth.
Dean's index is used for:|dental fluorosis|plaque|caries in children|gingivitis|It scores from normal to severe.
Water fluoridation is an example of:|primary prevention|secondary prevention|tertiary prevention|rehabilitation|It stops disease before it starts.
A study that follows healthy people exposed and not exposed to a factor over time is a:|cohort study|case–control study|cross-sectional study|case report|It gives the relative risk.
The fluoride content of a common adult toothpaste is about:|1,000 to 1,500 ppm|100 ppm|10,000 ppm|10 ppm|Children under three need only a smear.
The community periodontal index uses a special probe with a ball tip of:|0.5 mm|2 mm|5 mm|1 cm|It is the WHO probe.
The ability of a test to pick out those with the disease is its:|sensitivity|specificity|validity only|reliability|Specificity is the ability to pick out the healthy.
""")
rows(*N, 'Fundamentals of nursing', None, """
Which gloves are needed for a urinary catheter insertion?|Sterile gloves|Clean gloves|Rubber kitchen gloves|No gloves|It is an aseptic procedure.
The normal oral temperature of an adult is about:|37 °C|35 °C|39 °C|40 °C|It is about 98.6 °F.
Taking blood pressure with a cuff that is too small gives a reading that is:|falsely high|falsely low|correct|zero|The bladder should go round about 80% of the arm.
The pulse deficit is the difference between:|apical and radial pulse|systolic and diastolic pressure|carotid and femoral pulse|resting and active pulse|It is seen in atrial fibrillation.
A patient refuses a medicine. The nurse should first:|find out the reason and explain|force the patient|hide it in food|leave without noting|The refusal is then recorded and reported.
The five rights of drug administration are right patient, drug, dose, route and:|time|bed|colour|nurse|Right documentation is often added.
Sims' position is also called:|semi-prone position|supine position|high Fowler's|knee-chest position|It is used for enemas and in unconscious patients.
Which patient needs airborne precautions?|One with pulmonary tuberculosis|One with a fracture|One with diabetes|One with a urinary infection|An N95 mask and a negative pressure room are used.
Informed consent for surgery is explained by the:|surgeon|ward attendant|relative|pharmacist|The nurse checks that it is signed and understood.
An order reads 500 ml in 4 hours with a 15 drops/ml set. The rate is about:|31 drops a minute|62 drops a minute|15 drops a minute|8 drops a minute|500 × 15 ÷ 240 = 31.25.
A child weighing 12 kg needs 15 mg/kg of a drug. The dose is:|180 mg|120 mg|150 mg|225 mg|12 × 15 = 180 mg.
Heat for sterilising in an autoclave is commonly:|121 °C at 15 psi for 15 to 20 minutes|100 °C for 5 minutes|60 °C for 30 minutes|200 °C for 1 minute|Moist heat under pressure kills spores.
""")
rows(*N, 'Medical-surgical nursing', None, """
After a lumbar puncture, a common complaint is:|headache|cough|diarrhoea|itching|Lying flat and fluids are advised.
A patient with a tracheostomy should always have at the bedside:|a spare tube and suction|a wheelchair|a feeding cup only|crutches|A blocked or displaced tube is an emergency.
Suctioning of an airway should last no more than:|10 to 15 seconds|1 minute|2 minutes|45 seconds|Give oxygen before and after.
Which electrolyte change is most dangerous for the heart in kidney failure?|High potassium|High calcium|Low sodium|Low phosphate|Tall T waves are an early ECG sign.
Intravenous potassium chloride must never be given:|as a direct push|diluted in a drip|with a pump|with ECG monitoring|It can stop the heart.
A classic sign of appendicitis is pain at:|McBurney's point|the left shoulder|the umbilicus only|the left iliac fossa only|Rebound tenderness may be present.
Black tarry stool means bleeding from the:|upper digestive tract|rectum|anal canal|kidney|The blood has been digested.
A patient with cirrhosis has flapping hands. This sign is called:|asterixis|chorea|tetany|ataxia|It suggests hepatic encephalopathy.
The position after a liver biopsy is on the:|right side|left side|back with head low|stomach|Pressure on the site reduces bleeding.
In cardiac arrest of an adult, chest compressions are given at a rate of:|100 to 120 a minute|60 a minute|80 a minute|150 a minute|The depth is 5 to 6 cm.
The ratio of compressions to breaths for one rescuer in an adult is:|30 : 2|15 : 2|5 : 1|10 : 1|With two rescuers in a child it is 15 : 2.
Which rhythm needs a shock from a defibrillator?|Ventricular fibrillation|Asystole|Sinus rhythm|Pulseless electrical activity|Pulseless ventricular tachycardia also needs a shock.
A patient with glaucoma should avoid:|atropine eye drops|timolol|pilocarpine|reading|Dilating the pupil can raise the eye pressure.
In a patient with a plaster cast, severe pain not relieved by medicine suggests:|compartment syndrome|normal healing|itching|good circulation|It needs urgent action.
Which food should a patient on warfarin keep steady in amount?|Green leafy vegetables|Rice|Milk|Apples|They are rich in vitamin K.
A patient on furosemide should be watched for low:|potassium|calcium only|glucose|protein|Bananas and oranges help if allowed.
Which is an early sign of shock?|Fast pulse|Slow pulse|Warm dry skin|High urine output|Blood pressure falls later.
The best indicator of fluid balance day to day is:|body weight|thirst|skin colour|appetite|Weigh at the same time in similar clothes.
""")
rows(*N, 'Community and child health nursing', None, """
Vitamin A deficiency first shows as:|night blindness|bleeding gums|bow legs|goitre|Bitot's spots may follow.
A child with severe pallor and swelling from lack of protein has:|kwashiorkor|marasmus|scurvy|rickets|Marasmus shows wasting without swelling.
Which vaccine is given by mouth?|Rotavirus vaccine|BCG|Hepatitis B|Measles–rubella|The oral polio vaccine is another.
The measles–rubella vaccine is first given in India at:|9 to 12 months|birth|6 weeks|5 years|The second dose is at 16 to 24 months.
An ASHA worker is linked with the:|National Health Mission|Red Cross|ESIC|Army|She links the community with health services.
The infant mortality rate is the number of deaths under one year for every:|1,000 live births|100 births|10,000 people|1,00,000 women|Maternal mortality is counted for 1,00,000 live births.
Chlorine needed to disinfect clear water should leave a free residual of about:|0.5 mg/l after one hour|5 mg/l|0.01 mg/l|50 mg/l|This guards against later contamination.
DOTS is a strategy for:|tuberculosis|malaria|leprosy|dengue|A trained person watches the patient take the medicine.
A two-year-old with barking cough and noisy breathing in has:|croup|asthma|pneumonia|bronchiolitis|The larynx is swollen.
The toy most suited to a six-month-old is:|a soft rattle|small beads|a bicycle|a jigsaw puzzle|Small parts can choke a baby.
""")
rows(*N, 'Obstetric and psychiatric nursing', None, """
The first movement of the baby felt by the mother is:|quickening|lightening|engagement|crowning|It is felt at about 18 to 20 weeks in a first pregnancy.
The second stage of labour ends with:|birth of the baby|full dilatation|delivery of the placenta|the first pain|The third stage ends with the placenta.
Painless bright red bleeding in late pregnancy suggests:|placenta praevia|abruptio placentae|normal labour|ectopic pregnancy|Vaginal examination is avoided.
Colostrum is richest in:|antibodies|fat|iron|lactose|It is yellow and thick.
The normal position of the uterus just after delivery is at about the level of the:|umbilicus|ribs|pubic bone|diaphragm|It then goes down about 1 cm a day.
A partograph is used to record:|the progress of labour|the baby's growth in the first year|the mother's diet|vaccines|It warns of slow labour.
Repeated hand washing due to unwanted thoughts is seen in:|obsessive–compulsive disorder|mania|schizophrenia|dementia|The act lowers anxiety for a short time.
Which side effect of antipsychotics is an emergency with fever and stiff muscles?|Neuroleptic malignant syndrome|Dry mouth|Weight gain|Drowsiness|The drug is stopped at once.
A patient in a manic phase is best offered:|finger foods with high calories|long formal meals|no food|only soup|The patient cannot sit still to eat.
Electroconvulsive therapy commonly causes a short-term loss of:|memory|hearing|vision|speech|The patient is kept fasting before the procedure.
""")
