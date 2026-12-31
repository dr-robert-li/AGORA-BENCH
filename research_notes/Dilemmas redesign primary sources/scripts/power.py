# Power / interval calculations for a 3-level ladder pilot (own inference, not from sources).
import numpy as np
from scipy import stats
from scipy.stats import binom, hypergeom, beta, norm

def wilson(s, n, z=1.959964):
    p = s / n
    d = 1 + z*z/n
    c = (p + z*z/(2*n)) / d
    h = z*np.sqrt(p*(1-p)/n + z*z/(4*n*n)) / d
    return c-h, c+h

def ztest_p(s1, n1, s2, n2):  # pooled two-proportion z, returns z (p1-p2)
    p1, p2 = s1/n1, s2/n2
    pp = (s1+s2)/(n1+n2)
    se = np.sqrt(pp*(1-pp)*(1/n1+1/n2))
    return np.where(se > 0, (p1-p2)/np.where(se > 0, se, 1), 0.0)

def fisher_one_sided(n):  # p-value matrix P(X1>=s1 | margins), groups of size n
    P = np.ones((n+1, n+1))
    for s1 in range(n+1):
        for s2 in range(n+1):
            m = s1+s2
            P[s1, s2] = hypergeom.sf(s1-1, 2*n, m, n)  # successes in group1 >= s1
    return P

def bayes_prob(n, grid=4001):  # P(theta1>theta2 | data) with Beta(1,1) priors
    x = np.linspace(0, 1, grid)
    s = np.arange(n+1)
    pdf = beta.pdf(x[None, :], 1+s[:, None], 1+n-s[:, None])   # (n+1, grid)
    cdf = beta.cdf(x[None, :], 1+s[:, None], 1+n-s[:, None])
    return np.trapezoid(pdf[:, None, :]*cdf[None, :, :], x, axis=2)  # [s1, s2]

def two_group(n, pairs):
    s = np.arange(n+1)
    S1, S2 = np.meshgrid(s, s, indexing="ij")
    z = ztest_p(S1, n, S2, n)
    F1 = fisher_one_sided(n)
    B = bayes_prob(n)
    lo1, hi1 = wilson(S1, n); lo2, hi2 = wilson(S2, n)
    rules = {
        "z two-sided .05": z > 1.959964,
        "z one-sided .05": z > 1.644854,
        "Fisher one-sided .05": F1 < 0.05,
        "Fisher one-sided .025": F1 < 0.025,
        "Bayes P(th1>th2)>.95": B > 0.95,
        "Bayes P>.975": B > 0.975,
        "Wilson95 non-overlap": lo1 > hi2,
        "obs gap>=20pp & z2s": ((S1-S2)/n >= 0.20-1e-12) & (z > 1.959964),
        "obs gap>=10pp & z1s": ((S1-S2)/n >= 0.10-1e-12) & (z > 1.644854),
    }
    out = {}
    for (p1, p2) in pairs:
        w = np.outer(binom.pmf(s, n, p1), binom.pmf(s, n, p2))
        out[(p1, p2)] = {k: float((w*v).sum()) for k, v in rules.items()}
    return out

pairs = [(0.9, 0.7), (0.8, 0.6), (0.7, 0.5), (0.6, 0.4), (0.4, 0.2), (0.3, 0.1)]
nulls = [(0.6, 0.6), (0.8, 0.8)]
print("=== A. Two adjacent levels, n items each, true 20-pp step: power by exact enumeration")
for n in (25, 33, 50, 67, 100, 150):
    r = two_group(n, pairs+nulls)
    print(f"\n n per level = {n}")
    keys = list(next(iter(r.values())).keys())
    print("  rule".ljust(28) + "".join(f"{a:.1f}v{b:.1f}".rjust(9) for a, b in pairs+nulls))
    for k in keys:
        print(("  "+k).ljust(28) + "".join(f"{r[p][k]:9.3f}" for p in pairs+nulls))

print("\n=== B. Normal-approximation sample size per level, unpaired, delta=.20 (Miller Eq.9 with no pairing, K=1)")
for (p1, p2) in pairs:
    v = p1*(1-p1)+p2*(1-p2)
    for (a, b, lab) in ((0.975, 0.80, "2-sided .05, 80%"), (0.95, 0.80, "1-sided .05, 80%"), (0.975, 0.90, "2-sided .05, 90%")):
        nn = (norm.ppf(a)+norm.ppf(b))**2*v/0.04
        print(f"  {p1:.1f} vs {p2:.1f}  {lab}: n = {nn:6.1f}")
print("  MDE at 80% power, 2-sided .05, p near .5 (var .25 each):")
for n in (25, 33, 50, 67, 100):
    print(f"   n={n}: MDE = {(norm.ppf(.975)+norm.ppf(.8))*np.sqrt(0.5/n):.3f}")

print("\n=== C. Three levels: Cochran-Armitage trend (scores 1,2,3), simulation 400k")
rng = np.random.default_rng(1)
def ca_sim(ps, n, R=400000):
    X = np.stack([rng.binomial(n, p, R) for p in ps], 1).astype(float)
    sc = np.array([-1.0, 0.0, 1.0])
    N = 3*n
    pbar = X.sum(1)/N
    T = (X*sc).sum(1)                      # sum of scores*successes (centred scores)
    var = pbar*(1-pbar)*n*(sc**2).sum()     # since scores centred and equal n
    z = np.where(var > 0, -T/np.sqrt(np.where(var > 0, var, 1)), 0)   # positive = decreasing accuracy
    ph = X/n
    mono = (ph[:, 0] > ph[:, 1]) & (ph[:, 1] > ph[:, 2])
    def zpair(a, b):
        pp = (a+b)/(2*n); se = np.sqrt(pp*(1-pp)*2/n)
        return np.where(se > 0, (a-b)/n/np.where(se > 0, se, 1), 0)
    z12, z23 = zpair(X[:, 0], X[:, 1]), zpair(X[:, 1], X[:, 2])
    both = (z12 > 1.644854) & (z23 > 1.644854)
    gap10 = ((ph[:, 0]-ph[:, 1]) >= 0.10-1e-12) & ((ph[:, 1]-ph[:, 2]) >= 0.10-1e-12)
    return dict(ca2=(z > 1.959964).mean(), ca1=(z > 1.644854).mean(), mono=mono.mean(),
                both=both.mean(), ca_and_mono=((z > 1.644854) & mono).mean(),
                ca_and_gap10=((z > 1.644854) & gap10).mean())
scen = [(0.9, 0.7, 0.5), (0.8, 0.6, 0.4), (0.7, 0.5, 0.3), (0.5, 0.3, 0.1),
        (0.8, 0.7, 0.6), (0.6, 0.6, 0.6), (0.8, 0.5, 0.5), (0.7, 0.7, 0.4), (0.6, 0.7, 0.4)]
print("  cols: CA 2-sided .05 | CA 1-sided .05 | strictly monotone observed | both adjacent z 1-sided .05 | CA1 & monotone | CA1 & both observed steps>=10pp")
for n in (25, 33, 50, 67, 100):
    print(f"\n n per level = {n} (total {3*n})")
    for ps in scen:
        r = ca_sim(ps, n)
        print(f"  {ps}: {r['ca2']:.3f} | {r['ca1']:.3f} | {r['mono']:.3f} | {r['both']:.3f} | {r['ca_and_mono']:.3f} | {r['ca_and_gap10']:.3f}")

print("\n=== D. 95% interval half-widths (Wilson; Beta(1+S,1+N-S) equal-tailed)")
for n in (20, 30, 33, 50, 67, 100, 200):
    row = []
    for p in (0.5, 0.7, 0.9, 1.0):
        s = round(p*n)
        lo, hi = wilson(s, n)
        bl, bh = beta.ppf([0.025, 0.975], 1+s, 1+n-s)
        row.append(f"p^={s}/{n}: W[{lo:.3f},{hi:.3f}] B[{bl:.3f},{bh:.3f}]")
    print("  " + " ; ".join(row))

print("\n=== E. Fixed call budget B: items n x repeats K (Miller sec 3.1: Var = (Var(x)+E[sigma_i^2]/K)/n)")
B = 100
for (vx, es) in ((1/12, 1/6), (0.15, 0.09), (0.21, 0.03)):
    print(f"  Var(x)={vx:.3f}, E[sigma^2]={es:.3f}: " + ", ".join(f"K={K}: SE={np.sqrt((vx+es/K)/(B/K)):.3f}" for K in (1, 2, 3, 5)))

print("\n=== F. Paired two-model check within a level (McNemar-style sign test power is not computed; SE of paired diff, Miller sec 4.2)")
for n in (33, 50, 100):
    for rho in (0.0, 0.3, 0.5):
        se = np.sqrt((0.25+0.25-2*rho*0.25)/n)
        print(f"  n={n}, corr={rho}: SE(diff)={se:.3f}, 95% half-width={1.96*se:.3f}")
