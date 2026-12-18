#!/usr/bin/env python3
"""Checks for Chapter 1 of "Is It Really Better?".

1. Runs every Python block in chapter.md exactly as shown, in order, in one namespace, and compares
   each printed output with the text block that follows it.
2. Regenerates the data behind Figures 1.1 and 1.2 (figures/tournament.json) from the shown code.
3. Regenerates the playground (Figure 1.3, figures/playground.json) with numpy and compares every value.
4. Checks the worked example, the activities and the numbers quoted in the prose.
5. Checks that the isitbetter package's compare() gives exactly what the chapter's compare() gives.

Run:  pip install numpy   (tested with Python 3.13 and numpy 2)
      python3 check.py             (add --quick to skip the 90-second playground regeneration)
"""
import contextlib, io, itertools, json, math, pathlib, re, sys

here = pathlib.Path(__file__).parent
text = (here / "chapter.md").read_text()
main_text, extra_text = text.split("<!-- play -->", 1)

ns = {}
checked = 0
def run_blocks(part):
    global checked
    blocks = re.findall(r"```(\w+)\n(.*?)\n```", part, flags=re.S)
    for i, (lang, body) in enumerate(blocks):
        if lang != "python" or body.startswith("# Your turn"):   # the challenge template is meant to be incomplete
            continue
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(body, ns)
        printed = buf.getvalue().rstrip("\n")
        if printed:
            assert i + 1 < len(blocks) and blocks[i + 1][0] == "text", f"block {i} prints but has no output block"
            assert blocks[i + 1][1].rstrip("\n") == printed, f"output mismatch in block {i}:\n{printed}\n---\n{blocks[i+1][1]}"
            checked += 1

run_blocks(main_text)

# ---- 2. tournament data (Figures 1.1 and 1.2)
tour = [{p: sum(ns["run_eval"](p, r)) for p in ns["PROMPTS"]} for r in range(1, 201)]
assert tour == json.loads((here / "figures" / "tournament.json").read_text()), "tournament.json is out of date"
RUN = ns["RUN"]
assert tour[RUN - 1]["breath"] == 27 and tour[RUN - 1]["plain"] == 21          # 67.5% and 52.5%
assert max(tour[0], key=tour[0].get) == "steps" and max(tour[1], key=tour[1].get) == "steps"
assert tour[2]["expert"] == 31 == max(tour[2].values())                          # 'expert wins run 3 with 31'
outright = sum(1 for t in tour if t["steps"] > max(v for p, v in t.items() if p != "steps"))
assert f"wins outright in {outright} of them" in text and f"in the other {200 - outright}" in text

# ---- 4. worked example, activities and prose
P = [0.9, 0.7, 0.5, 0.5, 0.3]
assert abs(sum(P) - 2.9) < 1e-12 and abs(sum(p * (1 - p) for p in P) - 1.01) < 1e-12
assert abs(100 * math.sqrt(1.01) / 5 - 20.1) < 0.05                               # about 20 points
assert abs(100 * math.sqrt(2.5) / 10 - 15.8) < 0.05                               # Activity 1
pool = [1, 0, 0, 1, 1, 1, 1, 0]
gaps = [abs(sum(pool[i] for i in s) - sum(pool[i] for i in range(8) if i not in s)) for s in itertools.combinations(range(8), 4)]
assert len(gaps) == 70 and min(gaps) >= 1                                         # Activity 2: p = 1
p1 = ns["BASE"][0]
assert p1 == 0.39 and abs(math.log(0.39 / 0.61) + 0.447) < 5e-4 and abs(math.log(0.39 / 0.61) + 0.6 - 0.153) < 5e-4
s = sum(p * (1 - p) for p in ns["BASE"])
assert f"{s:.2f}" == "8.33" and f"{100 * math.sqrt(s) / 40:.1f}" == "7.2" and f"{math.sqrt(2) * 100 * math.sqrt(s) / 40:.1f}" == "10.2"
true_steps = 100 * sum(ns["chance"](q, "steps") - ns["chance"](q, "plain") for q in range(40)) / 40
assert f"{true_steps:.1f}" == "11.9" and "11.9" in text
ten = range(1, 11)
a, b = ns["pooled"]("please", ten), ns["pooled"]("plain", ten)
assert round(ns["permutation_p"](a, b), 2) == 0.46                               # quoted in the challenge check
a, b = ns["pooled"]("expert", [23]), ns["pooled"]("plain", [23])
assert ns["score"](a) - ns["score"](b) == -30 and round(ns["permutation_p"](a, b), 3) == 0.011

# the challenge: template fails, solution passes
blocks = re.findall(r"```(\w+)\n(.*?)\n```", extra_text, flags=re.S)
template = [b_ for l, b_ in blocks if l == "python" and b_.startswith("# Your turn")][0]
tns = dict(ns); exec(template.split("print(")[0], tns)
assert tns["verdict"]("please", ten) == "real"                                    # the unfinished template is wrong
run_blocks(extra_text)
assert [ns["verdict"](p_, ten) for p_ in ns["PROMPTS"][1:]] == ["noise"] * 4 + ["real"]
assert ns["verdict"]("breath", [RUN]) == "noise" and ns["verdict"]("expert", [23]) == "noise"

# ---- 5. the package agrees with the chapter
try:
    sys.path.insert(0, str(here.parent.parent / "package"))
    from isitbetter import compare as pkg_compare
    for p_ in ns["PROMPTS"]:
        a, b = ns["pooled"](p_, ten), ns["pooled"]("plain", ten)
        assert pkg_compare(a, b) == ns["compare"](a, b), p_
    pkg_note = "package agrees"
except ImportError:
    pkg_note = "package not found, skipped"

# ---- 3. playground
pg_note = "playground skipped (--quick)"
if "--quick" not in sys.argv:
    import numpy as np
    saved = json.loads((here / "figures" / "playground.json").read_text())
    for nudge, n, k in itertools.product([0.0, 0.3, 0.6, 1.0], [20, 40, 100, 200], [1, 3, 10]):
        rng = np.random.default_rng([int(nudge * 10), n, k, 2026])
        gains, ps, tg = [], [], []
        for _ in range(400):
            base = rng.uniform(0.3, 0.95, size=n)
            trick = 1 / (1 + np.exp(-(np.log(base / (1 - base)) + nudge)))
            A = rng.random((n, k)) < trick[:, None]
            Bm = rng.random((n, k)) < base[:, None]
            g = 100 * (A.mean() - Bm.mean())
            pooled = np.concatenate([A.ravel(), Bm.ravel()]).astype(np.int8)
            m = n * k
            perm = np.argsort(rng.random((400, 2 * m)), axis=1)
            sh = pooled[perm]
            fake = 100 * np.abs(sh[:, :m].mean(axis=1) - sh[:, m:].mean(axis=1))
            pv = float((fake >= abs(g) - 1e-9).mean())
            gains.append(g); ps.append(pv if g > 0 else 1.0); tg.append(100 * (trick - base).mean())
        gains, ps = np.array(gains), np.array(ps)
        hist, _ = np.histogram(np.clip(gains, -30, 40 - 1e-9), bins=np.arange(-30, 45, 5))
        got = saved[f"{nudge}|{n}|{k}"]
        assert got["hist"] == hist.tolist(), (nudge, n, k)
        for key, v in [("mean", gains.mean()), ("se", gains.std(ddof=1)), ("true", np.mean(tg)), ("big", (gains >= 10).mean()),
                       ("flag", (ps < 0.05).mean()), ("wrong_way", (gains <= -10).mean())]:
            assert abs(got[key] - float(v)) < 0.006, (nudge, n, k, key, got[key], float(v))
    assert len(saved) == 48
    # steps' p-value over ten runs is the floor 1/2001
    pg_note = "playground regenerated and matched (48 settings)"

print(f"OK: {checked} outputs matched; tournament.json matched; prose numbers checked; {pkg_note}; {pg_note}.")
