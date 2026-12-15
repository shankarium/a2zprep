# A2Z Prep common pool (internal)

The pool keeps **one master copy** of every question and every study section, filed by subject and topic.
It is not published as pages; visitors only see the exam-wise pages (practice, study books, mock tests),
which keep their URLs.

| File | What it holds |
|---|---|
| `questions.json` | Every distinct question once: `id` (PQ…), `subject`, `topic`, `subtopic`, `level`, `q`, `o`, `a`, `m`, `sc`, and `uses` (each exam practice copy and each mock section that uses it). |
| `study.json` | Every section of the shared study library (`tools/books/th/*.md`, shown at `/study/…`): file, page, heading, subject, topic, word count. |
| `topics.json` | Topics per subject with counts of questions (practice / mock) and study sections, and the exams that use each topic. |

The pool is refreshed from the site's sources on every `python3 tools/build.py`, so anything added to
`tools/data.json`, `tools/mocks/` or `tools/books/th/` is picked up automatically. Pool ids stay stable.

## Using the pool

```
python3 tools/pool/pool.py report                         # coverage by subject and topic
python3 tools/pool/pool.py push PQ123                     # after editing PQ123 in questions.json, update every exam copy
python3 tools/pool/pool.py place NTPC "Syllogism" 10      # give an exam 10 more pool questions on a topic
python3 tools/pool/pool.py add new_questions.json         # add new questions; each goes to every exam that covers its topic
python3 tools/pool/pool.py mock "Label" ssc_new_rsn "Reasoning:Syllogism=5,Reasoning:Blood relations=5"
python3 tools/pool/pool.py study "Time and work"          # study sections filed under a topic
```

`add` expects a JSON list of `{subject, topic, q, o, a, m, level?, subtopic?, exams?}`. Without `exams`,
the question is copied to every exam whose practice set already covers that subject and topic.

## Topic filing

Practice questions are filed from their topic labels. Mock questions and study sections are filed by
keyword rules (`KW` in `pool.py`); roughly nine in ten land in the right topic, and some stay `Unsorted`.
To correct one by hand, change its `topic` in `questions.json` and add `"locked": true` so later builds keep it.
New study material should be written once in `tools/books/th/` and listed in `READER` (build.py); exam
books then reuse it.
