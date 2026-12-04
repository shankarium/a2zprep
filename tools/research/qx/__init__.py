"""Exam-specific practice questions. Each question belongs to exactly one exam.
All questions are original, written for A2Z Prep in the style of each exam's
official syllabus and previous papers (no past-paper question is copied)."""
QS = []
_seen = set()


def Q(x, s, sec, t, l, q, o, a, m, sc='', tr='', set=None):
    qid = f'{x}-{sum(1 for z in QS if z["x"] == x) + 1:03d}'
    assert len(o) in (4, 5) and 0 <= a < len(o) and len(set_(o)) == len(o), (x, q[:60])
    assert l in 'EMH'
    d = dict(id=qid, x=x, ex=[x], s=s, sec=sec, t=t, l=l, q=q, o=list(o), a=a, m=m, sc=sc, tr=tr)
    if set:
        d['set'] = f'{x}-{set}'
    QS.append(d)


set_ = set
