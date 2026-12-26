#!/usr/bin/env python3
"""Check Chapter 1: every cell in Python and R, every number in the text, the figures' data, the exercises, the challenge.
Run:  python3 check.py              (about 10 seconds; needs Rscript for the R half)
      python3 check.py --playground (also rebuilds the table behind Figure 1.18; about 90 seconds)"""
from statistics import NormalDist
import itertools, json, math, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "figures"), str(HERE.parents[1] / "_build")]
import cellparse as cellkit, model
RAW = SRC = (HERE / "chapter.md").read_text()
if "[[plan" in SRC:                       # the public copy has its times filled in already
    import levels; SRC = levels.fill(SRC)
TEXT = re.sub(r"\s+", " ", SRC)
n = 0
def ok(what, cond):
    global n; n += 1
    assert cond, "FAILED: " + what
def says(*parts):
    for p in parts:
        ok("the text says: " + p, p in TEXT)
near = lambda a, b, d: abs(a - b) <= 0.5 * 10 ** -d + 1e-9

cells = cellkit.parse(SRC); saved = json.loads((HERE / "figures/cells.json").read_text())
ok("five cells", [c["n"] for c in cells] == [1, 2, 3, 4, 5])
py = cellkit.run_python([c["code"]["python"] for c in cells]); r = cellkit.run_r([c["code"]["r"] for c in cells])
ok("Python outputs are the ones on the page", py == saved["python"]); ok("R outputs are the ones on the page", r == saved["r"])
nums = lambda s: [round(float(x), 2) for x in re.findall(r"-?\d+\.?\d*", s)]
for i in range(4):
    ok(f"Python and R agree in Cell {i+1}", nums(py[i]) == nums(r[i]) or i == 3)
a, b = nums(py[3]), nums(r[3])
ok("Python and R agree in Cell 4 to within a point (0.03 for the p-value)", all(abs(x - y) <= (0.03 if k % 4 == 3 else 1) for k, (x, y) in enumerate(zip(a, b))) and len(a) == len(b) == 8)
sol = {"python": re.search(r"In Python:\n\n```python\n(.*?)\n```", SRC, re.S).group(1), "r": re.search(r"In R:\n\n```r\n(.*?)\n```", SRC, re.S).group(1)}
one = [c["code"] for c in cells]
ok("Python solution", cellkit.run_python([c["python"] for c in one[:4]] + [sol["python"], saved["check"]["python"]])[-2:] == ["could be chance", ""])
ok("R solution", cellkit.run_r([c["r"] for c in one[:4]] + [sol["r"], saved["check"]["r"]])[-2:] == ["could be chance", ""])
for lang, run, wrong in (("python", cellkit.run_python, sol["python"].replace("gain > 0 and ", "")), ("r", cellkit.run_r, sol["r"].replace("gain > 0 && ", ""))):
    for what, code in (("template", one[4][lang]), ("solution without the sign", wrong)):
        try:
            run([c[lang] for c in one[:4]] + [code, saved["check"][lang]]); caught = False
        except (SystemExit, AssertionError) as e:
            caught = "NOTYET" in str(e)
        ok(f"{lang}: the check refuses the {what}", caught)

d = json.loads(json.dumps(model.compute())); F = d["facts"]; R = {f["idea"]: f for f in d["forest"]}
ok("figdata.json is what the model gives", d == json.loads((HERE / "figures/figdata.json").read_text()))
g = d["gains"]; right = lambda s: s.count("1")
ok("Maya's two comparisons", [right(x) for x in d["runs"][0]] == [21, 27] and [right(x) for x in d["runs"][1]] == [22, 20] and g[:2] == [15, -5])
ns = model.namespace()
ok("Cell 1 is the simulation's ten comparisons", ns["old"] == [right(a) for a, _ in d["runs"][:10]] and ns["new"] == [right(b) for _, b in d["runs"][:10]])
says("it gets 21 of them right", "This time it gets 27 right", "gets 22 of the 40 sums right", "it gets only 20")
ok("Figure 1.7", F["ask10"] == 7 and F["ask100"] == 80 and near(sum(t[1] for t in d["tokens"]), 1, 6)); says("seven of your first ten customers", "Ask 100 times, and 80 customers")
ok("15% of 240", 240 * .15 == 36 and 240 - 36 == 204)
ok("Figure 1.10", near(F["mean200"], -0.7, 1) and F["min200"] == -30 and F["max200"] == 27.5 and F["big200"] == 38 and F["bad200"] == 42 and near(F["sd200"], 10.6, 1))
says("average gain is −0.7 points", "from −30 to +27.5", "In 38 of the 200", "in 42 they looked", "typical size of 10.6 points")
p = 226 / 400
ok("Cell 2 and the ruler", F["plain400"] == 226 and p == .565 and near(F["se1"], 7.8, 1) and near(F["seg"], 11.1, 1) and near(2 * F["seg"], 22, 0))
q = 21 / 40; s = 100 * math.sqrt(q * (1 - q) / 40)
ok("Section 4 steps", q == .525 and near(q * (1 - q), .2494, 4) and near(s / 100, .0790, 4) and near(s, 7.9, 1) and near(s * math.sqrt(2), 11.2, 1) and near(15 / 11.2, 1.34, 2))
s = 100 * math.sqrt(q * (1 - q) / 160)
ok("Activity 3", near(s, 3.9, 1) and near(s, 3.95, 2) and near(s * math.sqrt(2), 5.6, 1) and near(15 / 5.6, 2.7, 1))
s = 100 * math.sqrt(2 * .718 * .282 / 1319); ok("Section 8: the first study by (1.1) and (1.2)", near(s, 1.8, 1) and near(80.2 - 71.8, 8.4, 1))
ok("Figure 1.14", F["hits"] == 513 and near(F["p"], .26, 2)); says("513 have a gap", "513 ÷ 2,000 = 0.26")
rh = cellkit.run_r([one[2]["r"], "cat(2000 * shuffle_test(evening_new, evening_old))"])[-1]; ok("R counts 516", rh == "516"); says("(513 and 516 out of 2,000)")
ok("Activity 5", F["need"] == 31 and near(F["need_p"], .03, 2) and near(F["need1_p"], .07, 2))
ok("Activity 5 in R", cellkit.run_r([one[2]["r"], "f <- function(k) shuffle_test(rep(c(1,0),c(k,40-k)), evening_old)\ncat(f(31) < 0.05, f(30) > 0.05, round(f(31),2), round(f(30),3))"])[-1] == "TRUE TRUE 0.03 0.053")
ok("Section 7", R["steps"]["right"] == 285 and R["breath"]["right"] == 223 and R["steps"]["gain"] == 14.75 and R["breath"]["gain"] == -.75 and R["steps"]["p"] == 0 and near(R["steps"]["true"], 11.9, 1)
   and R["steps"]["lo"] < R["steps"]["true"] < R["steps"]["hi"] and all((f["lo"] > 0) == (f["idea"] == "steps") for f in d["forest"]) and all(abs(f["true"]) < 1e-9 for f in d["forest"] if f["idea"] != "steps"))
ok("tries", F["tricks"] == 427)
# the choices in the story
runs = lambda idea: [sum(model.answers(idea, k)) for k in model.ORDER]; pl, br, ti, st = map(runs, ("plain", "breath", "tip", "steps"))
ok("the first choice: three comparisons", (pl[:3], br[:3]) == ([21, 22, 27], [27, 20, 24])); says("27 of the 40 sums right *without* the four words, and 24 *with* them")
ok("the evening and the morning together", (br[0] + br[1], pl[0] + pl[1]) == (47, 43)); says("27 + 20 = 47 right answers out of 80", "21 + 22 = 43 out of 80")
ok("over ten evenings the four words win some and lose some", len(pl) == 10 and any(b > p for b, p in zip(br, pl)) and any(b < p for b, p in zip(br, pl)))
ok("the prices on the story pages", 240 - 36 == 204 and 240 - 24 == 216); ok("exactly 8 of 10", near(math.comb(10, 8) * .8 ** 8 * .2 ** 2, .30, 2))
ok("the second choice: Tom's tip", near(20 / 11.2, 1.8, 1) and (ti[:2], pl[:2]) == ([25, 20], [21, 22])); says("the tip scores 25 of 40, against 21 without it, a gain of 10 points", "it scores 20, against 22 without it, a loss of 5")
ok("the third choice", st[0] == 26 and near(12.5 / 11.2, 1.1, 1) and model.ten_ideas() == 493); says("26 of the 40 sums right, and the plain assistant gets 21", "in 493 of 1,000 attempts")
T_ = re.findall(r"^::::: turn (\w+) .*?^:::::$", SRC, re.S | re.M); D_ = re.findall(r"^:::: door (\w+) (\d+) ", SRC, re.M); ok("six choices, three pages each, with their own numbers", T_ == ["first", "next", "friend", "verdict", "plan", "monday"] and len(D_) == 18 and len({n for _, n in D_}) == 18)
ok("what is at stake", 40 - 21 == 19 and 40 - 27 == 13 and 240 * .8 == 192 and 204 - 192 == 12 == 216 - 204 and round(40 * .1475) == 6 and 6 * 204 == 1224 and 1224 - 1024 == 200); says("tells 19 of them a wrong price", "bring that down to 13")
ok("the p-value moves little from one set of shuffles to the next", 1.96 * math.sqrt(.254 * .746 / 2000) < .02)
ok("Figure 1.10 as bars", all(-12 <= g <= 11 for g in [sum(model.answers("breath", k)) - sum(model.answers("plain", k)) for k in range(1, 201)]))
ok("the short version agrees", near(100 * math.sqrt(2 * .525 * .475 / 40), 11.2, 1))
PG = json.loads((HERE / "figures/playground.json").read_text()); c = lambda k, w: round(400 * PG[k][w])
ok("Figure 1.18", c("0.0|40|1", "big") == 75 and c("0.0|40|1", "flag") == 1 and c("0.6|100|3", "flag") == 316 and c("0.6|40|1", "flag") == 41 and c("0.6|40|10", "flag") == 375 and near(PG["0.6|40|1"]["true"], 11.2, 1) and len(PG) == 48)
ok("Figure 1.18: tiles agree with the orange bars", all(sum(v["hist"]) == 400 and sum(v["hist"][8:]) == round(400 * v["big"]) for v in PG.values()))
ok("Figure 1.18: a useless idea rarely passes", max(v["flag"] for k, v in PG.items() if k.startswith("0.0")) <= .05)
ok("Figure 1.18: more answers never make a good idea much harder to show", all(PG[f"{e}|{q}|10"]["flag"] >= PG[f"{e}|{q}|1"]["flag"] for e in ("0.3", "0.6", "1.0") for q in (20, 40, 100, 200)))
s = 100 * math.sqrt(.7 * .3 / 100); ok("Exercise 1", near(s, 4.6, 1) and near(s * math.sqrt(2), 6.5, 1) and near(8 / 6.5, 1.2, 1))
cards = [1, 1, 1, 1, 0, 0]; k = [sum(cards[i] for i in t) for t in itertools.combinations(range(6), 3)]
ok("Exercise 2", len(k) == 20 and sum(abs(2 * x - 4) >= 2 for x in k) == 8 and k.count(3) == 4 and k.count(1) == 4)
ok("the expert's loss", F["expert23"] == [16, 28] and near(ns["shuffle_test"]([1] * 16 + [0] * 24, [1] * 28 + [0] * 12), .01, 2))
ok("how the simulation works", near(F["se_real"], 7.2, 1) and min(model.BASE) >= .3 and max(model.BASE) <= .95)
ok("quiz", near(9 / 11, .8, 1))
m1 = [int(x) for x in re.findall(r"^\| \d+\. .*? \| (\d+) \|$", SRC, re.M)]; heads = [int(x) for x in re.findall(r"^## \d+\. .*? \| (\d+) min$", SRC, re.M)]
ok("the time budget adds up", m1 == heads and sum(m1[:4]) == 34 and sum(m1[4:]) == 40)
says("about 34 minutes, then about 40", "**34**", "**40**", "sitting 2 (about 40 minutes)")
# the exact sentence under each definition, and the numbers of the plain-style text (stop 4 above all)
ok("each technical term has its exact sentence", all("**Precisely:**" in re.search(r"^::: term #%s .*?^:::$" % k, SRC, re.M | re.S)[0] for k in ("deterministic", "stochastic", "prompt", "lm", "token", "sampling", "temperature", "rate", "variation", "se", "perm", "sd", "bar")))
ok("numbers in the exact sentences", near(100 * 15 / 52.5, 29, 0) and near(math.sqrt(.26 * .74 / 2000), .01, 2) and near(2 * (1 - NormalDist().cdf(2)), .046, 3)); says("15\\div52.5=29\\%", "standard error of about 0.01", "about 0.046")
ok("a gain moves by 4 to 5 sums of 40, and one score by about 3", 4 < 11.2 / 2.5 < 5 and round(7.9 / 2.5) == 3 and near(100 * math.sqrt(2 * .565 * .435 / 40), 11.1, 1)); says("between 4 and 5 sums out of 40", "or about 3 sums out of 40", "10.6 points in Figure 1.10, where the same success rate of 0.565 gives 11.1")
# the short stops
ends = re.split(r"^::::: stop ", SRC, flags=re.M)[1:]; ends = [e.split("\n:::::", 1)[0] for e in ends]
ok("nine stops, each with three lines and the shop", len(ends) == 9 and all(len(re.findall(r"^- (?!.* :: )", e, re.M)) == 3 and "**In the shop.**" in e for e in ends)); says("Nine short stops")
ok("one quick question in each of the first eight, with one right answer", all(e.count("\n?? ") == 1 and len(re.findall(r"^\+ .* :: ", e, re.M)) == 1 and len(re.findall(r"^- .* :: ", e, re.M)) == 2 for e in ends[:8]) and "??" not in ends[8])
# the pills: temperature, two standard errors, the exact tests, planning
Q = d["temps"]; w = {T: [t[1] ** (1 / T) for t in d["tokens"]] for T in (.5, 1, 2)}
ok("Figure 1.6: three temperatures", all(near(a, b, 3) for T in w for a, b in zip([x / sum(w[T]) for x in w[T]], Q[f"{T:g}"])) and near(sum(w[2]), 1.665, 3) and near(.8 ** .5, .894, 3) and near(100 * Q["2"][0], 54, 0))
ok("the two-standard-error rule", F["in1"] == 142 and F["in2"] == 192); says("142 of the 200 gains", "192 of the 200 lie within it. Only 8 lie outside")
C = math.comb; pmf = lambda k: C(48, k) * C(32, 40 - k) / C(80, 40); ex = sum(pmf(k) for k in range(8, 41) if abs(2 * k - 48) >= 6)
ok("exact p-value of the shuffle test", near(ex, .254, 3) and near(F["exact"], .254, 3))
Z = NormalDist(); sd = 100 * math.sqrt(2 * .6 * .4 / 40); two = lambda z: 2 * (1 - Z.cdf(z))
ok("the normal approximation", near(sd, 10.95, 2) and near(12.5 / sd, 1.14, 2) and near(two(12.5 / sd), .254, 3) and near(15 / sd, 1.37, 2) and near(two(15 / sd), .17, 2))
up = sum(a == "0" and b == "1" for a, b in zip(*d["runs"][0])); dn = sum(a == "1" and b == "0" for a, b in zip(*d["runs"][0]))
ok("McNemar's test", (up, dn) == (11, 5) and near(2 * sum(C(16, k) for k in range(6)) / 2 ** 16, .21, 2)); says("11 questions went from wrong to right", "5 went from right to wrong", "The other 24")
need = lambda g: 2 * .565 * .435 * 2.8 ** 2 / (g / 100) ** 2
ok("planning", math.ceil(need(10)) == 386 and math.ceil(need(5)) in (1542, 1543) and abs(need(11.2) - 308) < 1.5 and near(PG["0.6|100|3"]["flag"], .79, 2))
# the challenges, one in most stops, for readers who already know some statistics
from functools import lru_cache
import random as _r
@lru_cache(None)
def pval(a, b, n): h = a + b; return sum(C(h, k) * C(2 * n - h, n - k) for k in range(max(0, h - n), min(h, n) + 1) if abs(2 * k - h) >= abs(a - b)) / C(2 * n, n)
ok("nine challenges, each with a full solution, one in every stop", len(re.findall(r"^:::: pill test .*?^::: solution .*?^::::$", SRC, re.M | re.S)) == 9 and all(e.count("\n:::: pill test ") == 1 for e in re.split(r"^::::: stop ", SRC, flags=re.M)[:9]))
def _pmf(ps):
    d_ = [1.0]
    for q in ps: d_ = [(d_[i] if i < len(d_) else 0) * (1 - q) + (d_[i - 1] * q if i else 0) for i in range(len(d_) + 1)]
    return d_
def _sd(d_): return math.sqrt(sum(d_[a] * d_[b] * (b - a) ** 2 for a in range(41) for b in range(41))) * 2.5
dA = _pmf(model.BASE); dB = _pmf([sum(model.BASE) / 40] * 40); big = [(b - a, dA[a] * dA[b]) for a in range(41) for b in range(41) if b - a >= 4]; pb = sum(v for _, v in big)
ok("what you hear, and what you don't", round(1000 * pb / 5) * 5 == 195 and near(2.5 * sum(g * v for g, v in big) / pb, 14.5, 1)); says("about 195 of the 1,000", "gain is 14.5 points", "Ask the 805")
ok("the same questions, or new ones", near(_sd(dA), 10.2, 1) and near(_sd(dB), 11.0, 1)); says("10.2 points under plan A and by 11.0 under plan B")
ok("three ideas, one budget", near(math.sqrt(.48 / 200), .049, 3) and near(math.sqrt(.48 / 300), .040, 3) and 9 > 2 * 4.0)
# the harder challenges: every result is read from the chapter, so that text and data cannot differ
HARD = {m[1]: m[0] for m in re.finditer(r"^:::: pill hard (\w+) .*?^::::$", SRC, re.M | re.S)}
ok("nine harder challenges, one in every stop, each with a full solution", len(HARD) == 9 and all(h.count("::: solution Solution") == 1 for h in HARD.values()) and all(e.count("\n:::: pill hard ") == 1 for e in re.split(r"^::::: stop ", SRC, flags=re.M)[:9]))
ints = lambda t: [int(x.replace("−", "-")) for x in re.findall(r"[−-]?\d+", t)]; line = lambda k, start: ints(re.search(rf"^{start}(.*)$", HARD[k], re.M)[1])
def sdv(a): m = sum(a) / len(a); return math.sqrt(sum((x - m) ** 2 for x in a) / (len(a) - 1))
avg = lambda a: sum(a) / len(a)
lo = [ints(x) for x in re.search(r"Four lowest teams \| (.*?) \| (.*?) \|", HARD["teams"]).groups()]; hi = [ints(x) for x in re.search(r"Other eight teams \| (.*?) \| (.*?) \|", HARD["teams"]).groups()]; jan = lo[0] + hi[0]; p_ = avg(jan) / 40
ok("teams", len(jan) == 12 and max(lo[0]) < min(hi[0]) and avg(lo[0]) == 21 and avg(lo[1]) == avg(hi[1]) == 24.25 and near(avg(jan), 24.3, 1) and near(p_, .61, 2) and near(40 * p_ * (1 - p_), 9.5, 1) and near(sdv(jan) ** 2, 8.4, 1) and near(math.sqrt(9.5 * 3 / 8), 1.9, 1) and near(math.sqrt(9.5 * 3 / 8) / .4, 4.7, 1))
v = [x / 10 for x in ints(re.search(r"```text\n(.*?)```", HARD["votes"], re.S)[1])]; mj = [q ** 3 + 3 * q * q * (1 - q) for q in v]
ok("votes", len(v) == 20 and near(sum(v), 13.7, 6) and near(math.sqrt(sum(q * (1 - q) for q in v)), 1.3, 1) and near(math.sqrt(20 * .685 * .315), 2.1, 1) and near(sum(mj), 13.9, 1) and near(sum(mj) - sum(v), .2, 1) and sum(q in (0, 1) for q in v) == 10 and near(.512 + 3 * .64 * .2, .90, 2) and near(.008 + 3 * .04 * .8, .10, 2))
t1, t2 = ints(re.search(r"Ana: right\*\* \| (.*)", HARD["markers"])[1]), ints(re.search(r"Ana: wrong\*\* \| (.*)", HARD["markers"])[1]); up, dn = t2[0], t1[1]; s1, s2 = 100 * math.sqrt(up + dn - (up - dn) ** 2 / 40) / 40, 100 * math.sqrt(2 * .65 * .35 / 60)
ok("markers", sum(t1 + t2) == 40 and sum(t1) == 22 and t1[0] + t2[0] == 28 and (up, dn) == (7, 1) and near(s1, 6.7, 1) and near(s2, 8.7, 1) and near(math.hypot(s1, s2), 11.0, 1) and (33 + 45) / 120 == .65)
old, new = [[int(c) for c in re.sub(r"\s", "", re.search(rf"{w} version\n([01 \n]+)", HARD["pairs"])[1])] for w in ("Old", "New")]; both = [(a, b) for a, b in zip(old, new)]
ok("pairs", len(old) == len(new) == 60 and [both.count(k) for k in ((1, 1), (0, 0), (0, 1), (1, 0))] == [34, 15, 9, 2] and (sum(old), sum(new)) == (36, 43) and near(100 * math.sqrt(2 * .658 * .342 / 60), 8.7, 1) and near(11.667 / 8.66, 1.3, 1) and near(100 * math.sqrt(11 - 49 / 60) / 60, 5.3, 1) and near(11.667 / 5.32, 2.2, 1) and near(2 * sum(C(11, k) for k in range(3)) / 2048, .065, 3))
ob, nb = line("branches", r"\| Old, right of 25 "), line("branches", r"\| New, right of 25 "); df = [b - a for a, b in zip(ob[:8], nb[:8])]
ok("branches", ob[8:] == [sum(ob[:8]), 200] and nb[8:] == [sum(nb[:8]), 200] and df == [12, 9, -1, 2, -2, 1, 0, 1] and max(nb[:8]) <= 25 and sum(map(abs, df)) == 28 and sum(abs(sum(a * b for a, b in zip(q, df))) >= 22 for q in itertools.product((1, -1), repeat=8)) == 64 and near(pval(142, 120, 200), .03, 2) and sorted(ob[:8])[:2] == [10, 12])
oe, ne = line("pounds", "Old "), line("pounds", "New "); al = oe + ne; med = lambda a: (sorted(a)[4] + sorted(a)[5]) / 2; kA = kM = 0; rk = sorted(al)
for idx in itertools.combinations(range(20), 10):
    x = [rk[i] for i in idx]; kA += abs(sum(al) - 2 * sum(x)) >= 5; I_ = set(idx); y = [rk[i] for i in range(20) if i not in I_]; kM += abs(x[4] + x[5] - y[4] - y[5]) >= 15
ok("pounds", (avg(oe), avg(ne), med(oe), med(ne)) == (14, 14.5, 13.5, 6) and kA == C(20, 10) == 184756 and near(kM / 184756, .012, 3) and sorted(ne)[8] <= min(oe))
oc, nc = line("clusters", "Old "), line("clusters", "New "); dc = [b - a for a, b in zip(oc, nc)]
ok("clusters", (sum(oc), sum(nc)) == (72, 87) and dc == [0, 1, 0, -1, 0, 1, 7, 7, 0, -1, 1, 0] and near(100 * math.sqrt((.24 + .725 * .275) / 120), 6.1, 1) and near(sdv(dc), 2.77, 2) and near(sdv(dc) / math.sqrt(12), .80, 2) and near(12.5 - 2 * 7.99, -3.5, 1) and near(12.5 + 2 * 7.99, 28.5, 1))
ga = [float(x.replace("−", "-")) for x in re.findall(r"[−]?\d+\.\d", re.search(r"```text\n(.*?)```", HARD["shrink"], re.S)[1])]; vg = sdv(ga) ** 2; kp = 1 - 6.25 / vg
ok("shrink", len(ga) == 10 and near(vg, 13.7, 1) and near(vg - 6.25, 7.5, 1) and near(7.5 / 13.7, .55, 2) and avg(ga) == 2.75 and near(2.75 + kp * 6.25, 6.2, 1) and near(2.75 + kp * 3.75, 4.8, 1) and near(2.75 - kp * 5.75, -.4, 1) and near(Z.inv_cdf(.9975), 2.81, 2) and [g > 2.81 * 2.5 for g in ga].count(True) == 1)
va = .36 * (.09 / 300 + .94 * .06 / 100), .16 * (.25 / 100 + .57 * .43 / 300)
ok("mix", 270 + 50 == 320 and 94 + 171 == 265 and near(.6 * 90 + .4 * 50, 74, 6) and near(.6 * 94 + .4 * 57, 79.2, 6) and near(va[0], .00031, 5) and near(va[1], .00053, 5) and near(100 * math.sqrt(sum(va)), 2.9, 1) and near(5.2 / 2.9, 1.8, 1) and .45 < .0004 / sum(va) < .5)
def flags(d_): return 400 * sum(d_[a] * d_[b] for a in range(41) for b in range(a + 1, 41) if pval(b, a, 40) < .05)
ok("the shuffle test is over-cautious on 40 questions", flags(dA) < flags(dB) < 10 and round(400 * PG["0.0|40|1"]["flag"]) == 1); says("Only 1 of the 400 passes", "you might expect about 10")
ok("a gain of 14.75 points is about 6 of 40, and its error bar 3 to 8", [round(.4 * g) for g in (8, 14.75, 21)] == [3, 6, 8]); says("as few as 3")

ok("stop 1: five right answers in a row", near(.8 ** 5, .328, 3) and .5 ** 5 == 1 / 32)
ok("two assistants", near(math.sqrt(10), 3.2, 1) and near(math.sqrt(10) / .4, 7.9, 1)); says("3.2$ answers, or 7.9 points")
ok("a supplier's claim", near(100 * math.sqrt(.18 / 250), 2.68, 2) and near(4 / 2.68, 1.5, 1) and near(.18 * 1e4 / 4, 450, 6)); says("n=0.18\\times10{,}000\\div4=450")
ok("a hundred changes", near(4.5 / 12.5, .36, 6) and near(4.5 / 6.5, .69, 2)); says("4.5\\div12.5=36\\%", "4.5\\div6.5=69\\%")
_g = _r.Random(5); peek = once = 0
for _ in range(4000):
    a = b = 0; hit = False
    for e in range(1, 11):
        a += sum(_g.random() < q for q in model.BASE); b += sum(_g.random() < q for q in model.BASE); now = pval(a, b, 40 * e) < .05; hit = hit or now
    peek += hit; once += now
ok("stopping when it looks good", round(peek / 40) == 11 and round(once / 40) == 3); says("About 11 in 100 announced", "it was about 3 in 100")
ok("is it worth paying for", [round(40 * g / 100 / 3 * 30) for g in (8, 14.75, 21)] == [32, 59, 84] and near(35 / (5.9 * 30), .2, 1)); says("| £59 | £24 |", "| £32 | −£3 |", "| £84 | £49 |")
ok("read this slide", near(pval(93, 82, 100), .03, 2) and near(1 - .95 ** 30, .79, 2) and near(1 - .975 ** 30, .53, 2)); says("(p = 0.03)", "0.95^{30}=79\\%$. For an apparent improvement, as on this slide, it would be $1-0.975^{30}=53")
PAGE = (HERE / "video").exists()   # the public copy has no builder and no video scripts
if PAGE:
    import levels
    import stops; P = [x["min"] for x in stops.plan(SRC) if not x.get("extra")]; ok("the stops hold every section, 7 to 9 minutes each", sum(P) == sum(heads) and min(P) >= 7 and max(P) <= 9)
    ok("no time is typed by hand", RAW != SRC and not levels.check_times(RAW))
ids = re.findall(r"^:{3,} (?:pill \w+|fig|video|cell|widget|term \S*|ref|more) ?([\w-]+)", SRC, re.M)
figs = re.findall(r"^\*\*Figure 1\.(\d+)\*\*", SRC, re.M); vids = re.findall(r"^\*\*Video 1\.(\d+)\*\*", SRC, re.M)
ok("figures and videos are numbered in reading order", figs == [str(i) for i in range(1, 19)] and vids == [str(i) for i in range(13)])
ok("the drawings carry the same numbers", all(re.search(rf"^::: fig {k}\n\*\*Figure {re.escape(v[0])}\*\*", SRC, re.M) for k, v in __import__("diagrams").D.items()))
if PAGE: ok("each video's title carries its number", all(f"Video 1.{i} " in json.loads((HERE / f"video/ch01-v{i}.json").read_text())["title"] for i in range(1, 13)))
START = SRC[SRC.index("::::: start "):SRC.index("::: budget")] if "::::: start " in SRC else ""
if START: ok("the opening: prices, sums and the names of what is taught", "£216 for a bicycle that costs £204" in START and round(240 * .85) == 204 and round(240 * .9) == 216 and "40 sums" in START and all(w in START and SRC.count(w) > START.count(w) for w in ("shuffle test", "tandard error", "p-value", "rror bar", "emperature", "ampling")))
BOOK = re.sub(r"^::: tutorial .*?^:::\n", "", SRC, flags=re.S | re.M); say = " ".join(l.get("say", "") for i in range(13) if PAGE for sc in json.loads((HERE / f"video/ch01-v{i}.json").read_text())["scenes"] for l in sc["lines"])
ok("chance, never luck", not re.search(r"\bun?luck|\bluck", BOOK + say + (HERE / "figures/figures.js").read_text() + (HERE / "figures/diagrams.py").read_text(), re.I))
ok("no em dashes", "—" not in SRC)
ok("Figure 1.18: a gain of 10 points by chance is as common as Figure 1.10 and the formula say", abs(PG["0.0|40|1"]["big"] - (1 - NormalDist(0, 10.4).cdf(8.75))) < .05 and abs(PG["0.0|40|1"]["big"] - F["big200"] / 200) < .05)
# ------------------------------------------------------------------ the choice moments (figures/moments.json), worked out exactly, with no simulation
if (HERE / "figures/moments.json").exists():
    M = json.loads((HERE / "figures/moments.json").read_text()); P_ = {m["id"]: m for m in M["list"]}["hundred"]["plans"]
    right = lambda i, k: sum(model.answers(i, k)); won = [right("breath", k) - right("plain", k) for k in model.ORDER]
    ok("the ten evenings of the envelope are the model's", M["evenings"]["diff"] == won and sum(x > 0 for x in won) == 5 and 0 not in won)
    def score(idea, runs=1):                                      # the chance of each number of right answers
        d = [1.0]
        for q in range(40):
            for _ in range(runs):
                c1 = model.chance(q, idea); d = [(d[i] if i < len(d) else 0) * (1 - c1) + (d[i - 1] * c1 if i else 0) for i in range(len(d) + 1)]
        return d
    def shuffle_p(a, b, m):                                       # the p-value of every possible shuffle of 2m answers
        k = a + b; return sum(math.comb(k, i) * math.comb(2 * m - k, m - i) for i in range(max(0, k - m), min(m, k) + 1) if abs(2 * i - k) >= abs(a - b)) / math.comb(2 * m, m)
    for plan, runs in (("once", 1), ("ten", 10)):
        A, B = score("steps", runs), score("plain", runs); clear = some = 0; m = 40 * runs
        for x, pa in enumerate(A):
            if pa < 1e-9: continue
            hit = False
            for y in range(x, -1, -1):                            # further apart is never less clear
                if y == x or B[y] < 1e-12: continue
                hit = hit or shuffle_p(x, y, m) < .05
                if hit: clear += pa * B[y]
                else: some += pa * B[y]
        if "-v" in sys.argv: print(plan, clear, some)
        ok(f"a hundred Mayas, plan {plan}", P_[plan]["n"] == [round(100 * clear), round(100 * some), 100 - round(100 * clear) - round(100 * some)])
    A, U = score("steps"), score("breath"); C_ = list(itertools.accumulate(U)); best = [C_[x] ** 9 - (C_[x - 1] ** 9 if x else 0) for x in range(41)]
    win = tie = 0
    win = sum(A[x] * (C_[x - 1] ** 9 if x else 0) for x in range(41)); tie = sum(A[x] * best[x] for x in range(41))
    ok("a hundred Mayas, plan many", P_["many"]["n"] == [round(100 * win), round(100 * tie), 100 - round(100 * win) - round(100 * tie)])
    ok("a hundred is a hundred", all(sum(x["n"]) == 100 for x in P_.values()))
if "--playground" in sys.argv:
    ok("playground.json is what the model gives", json.loads(json.dumps(model.playground())) == PG)
print(f"check.py: {n} checks passed")
