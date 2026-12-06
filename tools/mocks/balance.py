"""Even out answer positions in a mock pool file by swapping option lines.
Usage: python3 tools/mocks/balance.py pool_name [pool_name ...]
Questions whose options must stay in order can opt out with a line 'KEEP' after ANS.
Explanations must not refer to option letters."""
import re, sys, os, collections

D = os.path.dirname(os.path.abspath(__file__))


def run(name):
    path = os.path.join(D, name + '.txt')
    blocks = open(path, encoding='utf-8').read().split('\n\n')
    qidx = [i for i, b in enumerate(blocks) if b.lstrip().startswith('Q:')]
    info = []
    for i in qidx:
        lines = blocks[i].split('\n')
        opt = [k for k, l in enumerate(lines) if re.match(r'^[A-E]\) ', l)]
        ans = next(k for k, l in enumerate(lines) if l.startswith('ANS:'))
        if lines[ans][4:].strip() not in list('ABCDE'):
            continue
        a = 'ABCDE'.index(lines[ans][4:].strip())
        keep = any(l.strip() == 'KEEP' for l in lines)
        info.append([i, lines, opt, ans, a, keep])
    n = len(info)
    cnt = collections.Counter(x[4] for x in info)
    target = n / 4
    for x in info:
        i, lines, opt, ans, a, keep = x
        if keep or len(opt) != 4:
            continue
        if cnt[a] > target + 0.5:
            b = min(range(4), key=lambda k: cnt[k])
            if cnt[b] >= target - 0.5:
                continue
            la, lb = lines[opt[a]], lines[opt[b]]
            lines[opt[a]] = 'ABCD'[a] + ') ' + lb[3:]
            lines[opt[b]] = 'ABCD'[b] + ') ' + la[3:]
            lines[ans] = 'ANS: ' + 'ABCD'[b]
            cnt[a] -= 1; cnt[b] += 1; x[4] = b
        blocks[i] = '\n'.join(lines)
    open(path, 'w', encoding='utf-8').write('\n\n'.join(blocks))
    print(name, n, dict(sorted(cnt.items())))


for nm in sys.argv[1:]:
    run(nm)
