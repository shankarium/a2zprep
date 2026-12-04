import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
P = os.path.join(os.path.dirname(HERE), 'data.json'); d = json.load(open(P)); Q = d['questions']
import q_sci, q_bio_math_tra, q_law_med
have = {q['id'] for q in Q}
for mod in (q_sci, q_bio_math_tra, q_law_med):
    for (i, s, t, l, ex, q, o, a, m, sc, tr) in mod.Q:
        assert len(o) == 4 and 0 <= a < 4 and len(set(o)) == 4, i
        if i in have: continue
        Q.append(dict(id=i, t=t, ex=list(ex), l=l, q=q, o=o, a=a, m=m, sc=sc, tr=tr, s=s)); have.add(i)
ARITH = {'Percentage', 'Profit, loss and discount', 'Simple and compound interest', 'Ratio and proportion', 'Time and work', 'Time, speed and distance', 'Mixture and alligation', 'Average', 'Number system', 'Algebra', 'Geometry', 'Mensuration', 'Probability', 'Permutation and combination', 'Quadratic equations', 'Data interpretation', 'Statistics', 'Simplification', 'Surds and indices', 'Problems on ages', 'Partnership', 'Boats and streams', 'Pipes and cisterns', 'HCF and LCM', 'Number series'}
RULES = {
 'Quantitative Aptitude': [(('CAT', 'XAT', 'CMAT', 'CUET', 'CUETPG'), ARITH),
                           (('CLAT',), {'Percentage', 'Ratio and proportion', 'Average', 'Data interpretation', 'Profit, loss and discount', 'Mensuration', 'Statistics', 'Simple and compound interest'}),
                           (('GATE',), {'Percentage', 'Ratio and proportion', 'Probability', 'Statistics', 'Data interpretation', 'Number system', 'Time and work', 'Time, speed and distance', 'Algebra', 'Permutation and combination', 'Number series'}),
                           (('CSIRNET',), {'Data interpretation', 'Statistics', 'Probability', 'Number series', 'Percentage', 'Ratio and proportion', 'Geometry', 'Mensuration'}),
                           (('UGCNET',), {'Data interpretation', 'Number series', 'Percentage', 'Average', 'Ratio and proportion', 'Profit, loss and discount', 'Simple and compound interest', 'Problems on ages'})],
 'Reasoning': [(('CAT', 'XAT'), {'Puzzles', 'Seating arrangement', 'Syllogism', 'Statement and conclusion', 'Statement and assumption', 'Order and ranking', 'Blood relations', 'Direction sense', 'Inequality', 'Venn diagram'}),
               (('CMAT', 'CUET', 'CUETPG', 'GATE'), None),
               (('CLAT',), {'Statement and conclusion', 'Statement and assumption', 'Syllogism', 'Analogy', 'Classification', 'Puzzles', 'Seating arrangement'}),
               (('CSIRNET',), {'Puzzles', 'Number and alphabet series', 'Missing number', 'Counting figures', 'Cube and dice', 'Seating arrangement'}),
               (('UGCNET',), {'Syllogism', 'Statement and conclusion', 'Statement and assumption', 'Analogy', 'Number and alphabet series', 'Coding-decoding', 'Venn diagram', 'Classification', 'Blood relations'})],
 'English': [(('CAT', 'XAT'), {'Reading comprehension', 'Sentence rearrangement', 'Cloze test', 'Fill in the blanks', 'Error spotting', 'Sentence improvement', 'Word usage', 'Phrase replacement'}),
             (('CMAT', 'CUET', 'CUETPG', 'CLAT', 'GATE'), None)],
 'General Awareness': [(('CLAT', 'CUET', 'CUETPG', 'CMAT', 'XAT'), {'Art and culture', 'Awards', 'Biology', 'Books and authors', 'Chemistry', 'Economy and banking', 'Geography', 'History', 'Physics', 'Polity', 'Sports'})],
 'Computer': [(('UGCNET',), None)],
}
for q in Q:
    for exams, topics in RULES.get(q['s'], []):
        if topics is None or q['t'] in topics:
            for x in exams:
                if x not in q['ex']: q['ex'].append(x)
json.dump(d, open(P, 'w'), ensure_ascii=False, separators=(',', ':'))
print(len(Q), 'questions')
