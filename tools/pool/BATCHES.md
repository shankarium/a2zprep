# Common pool: batch plan and log

Each batch = 2 new full library chapters (about 3 topics each, 1,500–2,500 words per topic) + about 60 new original questions
on the same topics, added to the pool and sent to every exam that covers those topics. One batch a day, approved by Shankar
before it goes live. Pick the next "planned" batch below, mark it "drafted" with the branch name, and log it.

## Plan (most students helped first)

| # | Topics | Status |
|---|---|---|
| 1 | Simple and compound interest · Average and ages · Time and work, pipes · Syllogism · Blood relations · Clock and calendar | live (15 Dec 2026) |
| 2 | English: Synonyms and antonyms · One-word substitution · Idioms and phrases · Active and passive voice · Direct and indirect speech · Spelling | live (17 Dec 2026) |
| 3 | English: Sentence improvement · Sentence rearrangement · Cloze test · Word swap · Reading comprehension strategy · Error spotting (advanced) | drafted (branch pool-batch/3) |
| 4 | Computer: Basics and history · Input/output devices · Memory and storage · Operating systems and shortcuts · MS Office · Internet, email, networking and cyber security | planned |
| 5 | Quant (bank): Quadratic equations · Number series · Data interpretation (table, bar, pie, line, caselet) · Approximation | planned |
| 6 | Quant: Mixture and alligation · Boats and streams · Percentage (advanced) · Profit, loss and discount (advanced) · Surds, indices and logarithms | planned |
| 7 | Reasoning: Seating arrangement (linear, circular) · Puzzles (floor, box, scheduling) · Inequality (direct and coded) · Coding-decoding (new pattern) | planned |
| 8 | Reasoning: Venn diagram · Missing number · Mathematical operations · Mirror and water image · Cube and dice · Paper folding and counting figures | planned |
| 9 | Quant: Geometry · Mensuration · Trigonometry · Heights and distances · Statistics · Probability | planned |
| 10–20 | Class 11–12: Mathematics (31 topics), Physics (15), Chemistry (15), Biology (9), 6–7 topics per batch, NCERT order | planned |
| 21–26 | Legal reasoning (10) · Commerce and accountancy (10) · Teaching and research aptitude (10) · Child development and pedagogy (8) · Medical sciences (14) | planned |
| 27–30 | General Awareness in depth: history, polity, geography, economy, science, each in exam-ready depth | planned |

Re-check gaps any time: `python3 tools/pool/pool.py report` and tools/pool/topics.json (study_words per topic, exams per topic).

## How to make a batch

1. Chapters: write `tools/books/th/pool_<area><n>.md` (H1 title, one `## ` section per topic, `### ` subsections: idea, rules or
   formulas (tables), shortcuts, worked examples at basic / standard / advanced level, common traps). Original writing only.
   Add an entry to `tools/pool/new_study.json` with slug, title, group (a READER group such as "Mathematics", "Reasoning",
   "English and Hindi", "Science and Computers") and the exact [subject, topic] pairs from tools/pool/topics.json.
2. Questions: write `tools/pool/new/batch<N>.py` in the style of batch1.py (compute every numerical answer in code; four options;
   explanation without option letters; level E/M/H). Run it to make batch<N>.json.
3. Checks: no near-repeat of any pool question (difflib ≥ 0.9 against tools/pool/questions.json, with the same numbers);
   avoid well-known textbook and past-paper problems (change numbers and setups); web-search the exact wording of about
   10 questions and rewrite any that match another site. Facts need an official or reputable source.
4. `python3 tools/pool/pool.py add tools/pool/new/batch<N>.json`, then `python3 tools/build.py` and `python3 tools/audit.py`
   (must say 0 gaps).

## Log

- Batch 1, 15 Dec 2026: chapters pool_qa1 (interest, averages, work), pool_rsn1 (syllogism, blood relations, clocks and calendars);
  57 questions to 52 exams. Live.
- Batch 2, 16 Dec 2026: chapters pool_eng1 (synonyms and antonyms, one-word substitution, idioms and phrases), pool_eng2 (active and passive voice,
  direct and indirect speech, spelling); 63 questions to 27 exams. Also fixed pool.py filing English headings such as "One-Word Substitution" under
  Computer. Sources only (no auth.json in the drafting run, so the site build is left to the publishing step). Live (17 Dec 2026).
- Batch 3, 17 Dec 2026: chapters pool_eng3 (sentence improvement, error spotting advanced, word swap and phrase replacement), pool_eng4 (para jumbles,
  cloze test, reading comprehension strategy); 63 questions to 30 exams (793 exam copies). Reading and cloze passages are original. Sources only
  (no auth.json in the drafting run, so the site build and the 390 px page check are left to the publishing step); audit 0 gaps. Waiting for approval.
