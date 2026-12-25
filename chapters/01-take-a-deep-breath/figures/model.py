#!/usr/bin/env python3
"""Every number shown in Chapter 1: the simulated assistant, the figures' data and the facts quoted in the text.

  python3 figures/model.py      writes figures/figdata.json (every figure except 1.18, and the videos) from scratch
The playground table (figures/playground.json, Figure 1.18) is made by playground() below; it takes about 90 seconds,
so it is rebuilt only with   python3 figures/model.py --playground
The code cells of the chapter are the source of the shuffle test and the error bars: they are read from chapter.md.
"""
import contextlib, io, itertools, json, math, pathlib, random, re, statistics, sys

HERE = pathlib.Path(__file__).resolve().parent
CHAPTER = HERE.parent / "chapter.md"

# ------------------------------------------------------------------ the simulated assistant
IDEAS = ["plain", "please", "tip", "expert", "breath", "steps"]
NUDGE = {"plain": 0, "please": 0, "tip": 0, "expert": 0, "breath": 0, "steps": 0.6}   # the truth: only "steps" helps
_maker = random.Random(1)
BASE = [round(_maker.uniform(0.3, 0.95), 2) for q in range(40)]                         # each question's own chance
ORDER = [9, 10, 1, 2, 3, 4, 5, 6, 7, 8]        # Maya's ten comparisons: simulated run 9 is her first evening, 10 the next morning


def chance(q, idea):
    log_odds = math.log(BASE[q] / (1 - BASE[q])) + NUDGE[idea]
    return 1 / (1 + math.exp(-log_odds))


def answers(idea, run):
    dice = random.Random(f"{idea}-{run}")
    return [int(dice.random() < chance(q, idea)) for q in range(40)]


# ------------------------------------------------------------------ the chapter's own code cells
def cells(lang="python"):
    src = CHAPTER.read_text()
    out = {}
    for m in re.finditer(r"^::: cell (\d+) .*?\n(.*?)^:::$", src, flags=re.S | re.M):
        b = re.search(r"```" + lang + r"\n(.*?)\n```", m.group(2), flags=re.S)
        out[int(m.group(1))] = b.group(1)
    return out


def namespace():
    ns, c = {}, cells()
    with contextlib.redirect_stdout(io.StringIO()):
        for k in (1, 2, 3, 4):
            exec(c[k], ns)
    return ns


def shuffles(ns, new, old, times=2000):
    """The chapter's shuffle_test, keeping every shuffled gap (number of right answers in each new pile)."""
    rng = random.Random(1)
    cards, out = new + old, []
    for _ in range(times):
        rng.shuffle(cards)
        out.append(sum(cards[:len(new)]))
    return out


def ten_ideas(times=1000):
    """The third choice, "test ten ideas, once each": how often the best of nine useless ideas scores at least as high as "step by step"."""
    dice = random.Random(1)
    run = lambda idea: sum(dice.random() < chance(q, idea) for q in range(40))
    return sum(run("steps") <= max(run("breath") for _ in range(9)) for _ in range(times))


def compute():
    ns = namespace()
    order200 = ORDER + list(range(11, 201))
    runs = [[answers("plain", r), answers("breath", r)] for r in order200]
    gains = [2.5 * (sum(b) - sum(a)) for a, b in runs]
    # Figures 1.6 and 1.7: the next token after "15% of £240 is £"
    tokens = [["36", 0.80, "204", True], ["24", 0.08, "216", False], ["35", 0.07, "205", False], ["30", 0.05, "210", False]]
    rng = random.Random(134)
    picks = rng.choices(range(4), weights=[t[1] for t in tokens], k=200)
    # Figure 1.14
    e_old, e_new = [1] * 21 + [0] * 19, [1] * 27 + [0] * 13
    top = shuffles(ns, e_new, e_old)
    # Figure 1.17
    forest = []
    plain = sum(sum(answers("plain", r)) for r in ORDER)
    pl = [1] * plain + [0] * (400 - plain)
    for idea in ("please", "tip", "expert", "breath", "steps"):
        k = sum(sum(answers(idea, r)) for r in ORDER)
        x = [1] * k + [0] * (400 - k)
        lo, hi = ns["error_bar"](x, pl)
        forest.append({"idea": idea, "right": k, "gain": ns["score"](x) - ns["score"](pl), "lo": lo, "hi": hi,
                       "p": ns["shuffle_test"](x, pl), "true": 100 * sum(chance(q, idea) - BASE[q] for q in range(40)) / 40})
    tricks = 0
    for r in range(1, 1001):
        b = sum(answers("plain", r))
        tricks += max(2.5 * (sum(answers(i, r)) - b) for i in ("please", "tip", "expert", "breath")) >= 10
    # the sampling temperature: P(T) is proportional to P(1) to the power 1/T
    temps = {}
    for T in (0.5, 1, 2):
        w = [t[1] ** (1 / T) for t in tokens]
        temps[str(T)] = [x / sum(w) for x in w]
    # Figure 1.16 and Video 1.11: the 2,000 gains that Cell 4 sorts for "step by step"
    st, rng = [1] * 285 + [0] * 115, random.Random(1)
    boot = [ns["score"](rng.choices(st, k=400)) - ns["score"](rng.choices(pl, k=400)) for _ in range(2000)]
    assert (sorted(boot)[50], sorted(boot)[-51]) == (forest[-1]["lo"], forest[-1]["hi"])
    # Video 1.6: scores of runs of 40 and of 160 different questions, true success rate 56.5%
    rng = random.Random(6)
    long_runs = {str(n): [100 * sum(rng.random() < .565 for _ in range(n)) / n for _ in range(100)] for n in (40, 160)}
    # Figure 1.11: twelve results scattered by chance around the truth, and twelve pulled to one side
    rng = random.Random(3)
    target = [[(rng.gauss(m, sd), rng.gauss(k, sd)) for _ in range(12)] for m, k, sd in ((0, 0, .36), (.5, -.38, .13))]
    e0, e1 = runs[0]
    seg = 100 * math.sqrt(2 * .565 * .435 / 40)
    from math import comb
    exact = sum(comb(48, k) * comb(32, 40 - k) for k in range(8, 41) if abs(2 * k - 48) >= 6) / comb(80, 40)
    need = next(k for k in range(22, 41) if ns["shuffle_test"]([1] * k + [0] * (40 - k), e_old) < 0.05)
    P = lambda k: ns["shuffle_test"]([1] * k + [0] * (40 - k), e_old)
    var = sum(b * (1 - b) for b in BASE)
    facts = {
        "ask10": sum(p == 0 for p in picks[:10]), "ask100": sum(p == 0 for p in picks[:100]),
        "mean200": statistics.mean(gains), "sd200": statistics.stdev(gains), "min200": min(gains), "max200": max(gains),
        "big200": sum(g >= 10 for g in gains), "bad200": sum(g <= -10 for g in gains),
        "hits": sum(abs(2 * t - 48) >= 6 for t in top), "p": P(27),
        "need": need, "need_p": P(need), "need1_p": P(need - 1), "tricks": tricks, "plain400": plain,
        "se1": 100 * math.sqrt(.565 * .435 / 40), "seg": 100 * math.sqrt(2 * .565 * .435 / 40),
        "in1": sum(abs(g) <= seg for g in gains), "in2": sum(abs(g) <= 2 * seg for g in gains),
        "up": sum(a < b for a, b in zip(e0, e1)), "down": sum(a > b for a, b in zip(e0, e1)), "exact": exact,
        "se_real": 100 * math.sqrt(var) / 40, "expert23": [sum(answers("expert", 23)), sum(answers("plain", 23))],
    }
    return {"tokens": tokens, "picks": picks,
            "runs": [["".join(map(str, a)), "".join(map(str, b))] for a, b in runs], "gains": gains,
            "tops": top, "forest": forest, "temps": temps, "boot": boot, "long_runs": long_runs, "target": target, "facts": facts}


# ------------------------------------------------------------------ the playground (Figure 1.18)
NUDGES, NQ, KRUNS = [0.0, 0.3, 0.6, 1.0], [20, 40, 100, 200], [1, 3, 10]


def playground():
    import numpy as np
    res = {}
    for nudge, n, k in itertools.product(NUDGES, NQ, KRUNS):
        rng = np.random.default_rng([int(nudge * 10), n, k, 2026])
        gains, ps, tg = [], [], []
        for _ in range(400):
            base = rng.uniform(0.3, 0.95, size=n)
            new = 1 / (1 + np.exp(-(np.log(base / (1 - base)) + nudge)))
            a = rng.random((n, k)) < new[:, None]
            b = rng.random((n, k)) < base[:, None]
            g = 100 * (int(a.sum()) - int(b.sum())) / (n * k)          # from whole counts, so a gain of exactly 10 counts as 10
            pooled = np.concatenate([a.ravel(), b.ravel()]).astype(np.int8)
            m = n * k
            sh = pooled[np.argsort(rng.random((400, 2 * m)), axis=1)]
            fake = 100 * np.abs(sh[:, :m].mean(axis=1) - sh[:, m:].mean(axis=1))
            p = float((fake >= abs(g) - 1e-9).mean())
            gains.append(g); ps.append(p if g > 0 else 1.0); tg.append(100 * (new - base).mean())
        gains, ps = np.array(gains), np.array(ps)
        hist, _ = np.histogram(np.clip(gains, -30, 40 - 1e-9), bins=np.arange(-30, 45, 5))
        res[f"{nudge}|{n}|{k}"] = {"hist": hist.tolist(), "mean": round(float(gains.mean()), 2), "se": round(float(gains.std(ddof=1)), 2),
                                   "true": round(float(np.mean(tg)), 2), "big": round(float((gains >= 10).mean()), 4),
                                   "flag": round(float((ps < 0.05).mean()), 4), "wrong_way": round(float((gains <= -10).mean()), 4)}
    return res


if __name__ == "__main__":
    if "--playground" in sys.argv:
        (HERE / "playground.json").write_text(json.dumps(playground()))
    d = compute()
    (HERE / "figdata.json").write_text(json.dumps(d))
    print(json.dumps(d["facts"], indent=1)); print(json.dumps(d["forest"], indent=1)); print(d["gains"][:10], d["picks"][:10])
