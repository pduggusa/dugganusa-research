"""Companion code for methodologies/how-many-dimensions.md. Made-up data only: no DugganUSA records are needed or included.
  python3 how-many-dimensions.py order    how much data each depth of pattern needs (about 2 minutes)
  python3 how-many-dimensions.py memory   how many memories fit, by degree, and softmax from eight Taylor terms
  python3 how-many-dimensions.py judge    the pass-mark comparison used for the registered predictions, on planted blocks
Needs numpy (written with 2.0.2). License: CC BY 4.0, DugganUSA LLC."""
import collections, hashlib, itertools, math, random, sys
import numpy as np
K = 10; PULL = 10.0  # ten held-out groups of whole networks; each cell is pulled toward the average as if it held 10 more blocks
def fold(net): return int(hashlib.sha256(str(net).encode()).hexdigest()[:8], 16) % K
def loss(h, n, p): return -(h * math.log(p) + (n - h) * math.log(1 - p))
def search(rs, dims):
    """rs: (net, values, hit). Returns per network the held-out loss at each order, and what was chosen."""
    rows = collections.defaultdict(lambda: [0, 0])
    for net, v, h in rs: c = rows[(net, v)]; c[0] += h; c[1] += 1
    F = {net: fold(net) for net, _ in rows}; tot = [[0, 0] for _ in range(K)]
    for (net, v), (h, n) in rows.items(): tot[F[net]][0] += h; tot[F[net]][1] += n
    H, N = sum(t[0] for t in tot), sum(t[1] for t in tot); subs = [s for k in range(dims + 1) for s in itertools.combinations(range(dims), k)]; tabs = {}; inner = {}
    base = lambda out: max(1e-4, (H - sum(tot[f][0] for f in out)) / max(1, N - sum(tot[f][1] for f in out)))
    B = {(o, i): base({o, i}) for o in range(K) for i in range(K)}
    for s in subs:
        t = collections.defaultdict(lambda: [[0, 0] for _ in range(K)])
        for (net, v), (h, n) in rows.items(): c = t[tuple(v[i] for i in s)][F[net]]; c[0] += h; c[1] += n
        tabs[s] = t; L = [0.0] * K
        for c in t.values():
            ch, cn = sum(x[0] for x in c), sum(x[1] for x in c)
            for i in range(K):
                if not c[i][1]: continue
                for o in range(K):
                    if o != i: p = (ch - c[i][0] - c[o][0] + PULL * B[o, i]) / (cn - c[i][1] - c[o][1] + PULL); L[o] += loss(c[i][0], c[i][1], p)
        inner[s] = L
    pick = {(k, o): min((s for s in subs if len(s) == k), key=lambda s: inner[s][o]) for k in range(dims + 1) for o in range(K)}
    per = collections.defaultdict(lambda: [0.0] * (dims + 1))
    for (net, v), (h, n) in rows.items():
        o = F[net]
        for k in range(dims + 1):
            s = pick[k, o]; c = tabs[s][tuple(v[i] for i in s)]; a = sum(x[0] for x in c) - c[o][0]; b = sum(x[1] for x in c) - c[o][1]
            per[net][k] += loss(h, n, (a + PULL * B[o, o]) / (b + PULL))
    return per, pick, tabs
def earned(per, dims, times=2000):
    nets = sorted(per, key=str); g = random.Random(20270101); draws = [g.choices(nets, k=len(nets)) for _ in range(times)]; cur, out = 0, []
    for k in range(1, dims + 1):
        d = {n: 2 * (per[n][cur] - per[n][k]) for n in nets}; b = sorted(sum(d[n] for n in x) for x in draws); lo, hi = b[int(.003125 * times)], b[int(.996875 * times) - 1]
        out.append((k, cur, sum(d.values()), lo, hi, lo > 0)); cur = k if lo > 0 else cur
    return cur, out
def planted(order, n, seed):
    g = random.Random(seed); rs = []
    for _ in range(n):
        v = tuple(g.random() < .5 for _ in range(8)); p = .053 if not order else (.09 if sum(v[:order]) % 2 else .016); rs.append(("n%d" % g.randrange(300), v, g.random() < p))
    return rs
def check():
    print("planted: order hidden in the data, blocks, order the search says is enough (3 tries)")
    for order in (0, 1, 2, 3, 5, 8):
        for n in (1000, 4500, 20000): print("  hidden %d  blocks %5d  found %s" % (order, n, [earned(search(planted(order, n, s), 8)[0], 8, 800)[0] for s in (1, 2, 3)]), flush=True)
taylor = lambda z, n=8: sum(z ** k / math.factorial(k) for k in range(n + 1))
def fits():
    sizes = [2 ** k for k in range(3, 17)]; rules = [("degree %d" % n, lambda c, n=n: c ** (n - 1)) for n in range(2, 13)]
    for b in (4, 16, 64): rules += [("softmax, sharpness %d" % b, lambda c, b=b: np.exp(b * (c - 1))), ("  its 8 Taylor terms, %d" % b, lambda c, b=b: taylor(b * c) / taylor(float(b))), ("  halved 5 times, squared, %d" % b, lambda c, b=b: (taylor(b * c / 32) / taylor(b / 32)) ** 32)]
    print("most memories recalled".ljust(28) + "64 values  128 values")
    got = {}
    for N in (64, 128):
        g = np.random.default_rng(N); X = g.choice([-1., 1.], (sizes[-1], N)); flip = g.random((200, N)) < .15
        for M in sizes:
            live = [r for r in rules if got.get((r[0], N), (0, True))[1]]
            if not live: break
            who = g.integers(0, M, 200); cue = np.where(flip, -X[who], X[who]); c = cue @ X[:M].T / N
            for name, f in live:
                good = ((np.sign(f(c) @ X[:M]) == X[who]).mean(1) >= .99).mean() >= .95
                got[name, N] = (M, True) if good else (got.get((name, N), (0, True))[0], False)
    for name, _ in rules: print(name.ljust(28) + "%9s  %10s" % tuple(("%d%s" % (got[name, N][0], "+" if got[name, N][1] else "")) for N in (64, 128)))
T_SEED = 20270101
def ratio(t):  # Mantel-Haenszel over strata; t: strata x (yes hits, yes, no hits, no)
    n = t[:, 1] + t[:, 3]; n = np.where(n > 0, n, 1); num = (t[:, 0] * t[:, 3] / n).sum(); den = (t[:, 2] * t[:, 1] / n).sum(); return num / den if den else (float("inf") if num else float("nan"))
def compare(rs, flag, stratum):
    st = sorted({stratum(r) for r in rs}); nets = sorted({r["asn"] for r in rs}); ix = {s: i for i, s in enumerate(st)}; jx = {n: i for i, n in enumerate(nets)}; C = np.zeros((len(nets), len(st), 4))
    for r in rs: c = C[jx[r["asn"]], ix[stratum(r)]]; i = 0 if r[flag] else 2; c[i] += r["hit"]; c[i + 1] += 1
    t = C.sum(0); v = ratio(t); g = np.random.default_rng(T_SEED); b = [ratio(C[g.integers(0, len(nets), len(nets))].sum(0)) for _ in range(4000)]; b = np.sort(np.where(np.isnan(b), 0, b)); lo, hi = b[50], b[3949]; s = t.sum(0)
    mark = "UNKNOWN" if s[1] < 20 or s[0] + s[2] < 5 or np.isnan(v) else "PASS" if v >= 1.5 and lo > 1 else "FAIL"; return "%d of %d against %d of %d, %.2f times, 97.5%% range %.2f to %.2f: %s" % (s[0], s[1], s[2], s[3], v, lo, hi, mark)
def judge():
    for lift in (1, 3):
        g = random.Random(5); rows = []
        for i in range(4500): y = g.random() < .5; rows.append(dict(asn="n%d" % g.randrange(900), flag=y, month=g.randrange(6), hit=g.random() < .03 * (lift if y else 1)))
        print("planted %d times:" % lift, compare(rows, "flag", lambda r: r["month"]))
if __name__ == "__main__": {"order": check, "memory": fits, "judge": judge}[sys.argv[1]]()
