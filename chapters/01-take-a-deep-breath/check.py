#!/usr/bin/env python3
"""Check Chapter 1: every cell in Python and R, every number in the text, the figures' data, the exercises, the challenge.
Run:  python3 check.py              (about 10 seconds; needs Rscript for the R half)
      python3 check.py --playground (also rebuilds the table behind Figure 1.6; about 90 seconds)"""
import itertools, json, math, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path[:0] = [str(HERE / "figures"), str(HERE.parents[1] / "_build")]
import cellparse as cellkit, model
SRC = (HERE / "chapter.md").read_text(); TEXT = re.sub(r"\s+", " ", SRC)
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
ok("Python solution", cellkit.run_python([c["python"] for c in one[:4]] + [sol["python"], saved["check"]["python"]])[-2:] == ["could be luck", ""])
ok("R solution", cellkit.run_r([c["r"] for c in one[:4]] + [sol["r"], saved["check"]["r"]])[-2:] == ["could be luck", ""])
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
says("it gets 21 right", "it gets 27", "gets 22 right without", "only 20 with them")
ok("Figure 1.1", F["ask10"] == 7 and F["ask100"] == 80 and near(sum(t[1] for t in d["tokens"]), 1, 6)); says("seven of the ten customers", "after 100 tries 80 are")
ok("15% of 240", 240 * .15 == 36 and 240 - 36 == 204)
ok("Figure 1.2", near(F["mean200"], -0.7, 1) and F["min200"] == -30 and F["max200"] == 27.5 and F["big200"] == 38 and F["bad200"] == 42 and near(F["sd200"], 10.6, 1))
says("average gain is −0.7 points", "from −30 to +27.5", "In 38 of the 200", "in 42 they looked", "typical size of 10.6 points")
p = 226 / 400
ok("Cell 2 and the ruler", F["plain400"] == 226 and p == .565 and near(F["se1"], 7.8, 1) and near(F["seg"], 11.1, 1) and near(2 * F["seg"], 22, 0))
q = 21 / 40; s = 100 * math.sqrt(q * (1 - q) / 40)
ok("Section 4 steps", q == .525 and near(q * (1 - q), .2494, 4) and near(s / 100, .0790, 4) and near(s, 7.9, 1) and near(s * math.sqrt(2), 11.2, 1) and near(15 / 11.2, 1.34, 2))
s = 100 * math.sqrt(q * (1 - q) / 160)
ok("Activity 1", near(s, 3.9, 1) and near(s, 3.95, 2) and near(s * math.sqrt(2), 5.6, 1) and near(15 / 5.6, 2.7, 1))
s = 100 * math.sqrt(2 * .718 * .282 / 1319); ok("Section 8: the first study by (1.1) and (1.2)", near(s, 1.8, 1) and near(80.2 - 71.8, 8.4, 1))
ok("Figure 1.4", F["hits"] == 513 and near(F["p"], .26, 2)); says("513 have a gap", "513 ÷ 2,000 = 0.26")
rh = cellkit.run_r([one[2]["r"], "cat(2000 * shuffle_test(evening_new, evening_old))"])[-1]; ok("R counts 516", rh == "516"); says("(513 and 516 out of 2,000)")
ok("Activity 2", F["need"] == 31 and near(F["need_p"], .03, 2) and near(F["need1_p"], .07, 2))
ok("Activity 2 in R", cellkit.run_r([one[2]["r"], "f <- function(k) shuffle_test(rep(c(1,0),c(k,40-k)), evening_old)\ncat(f(31) < 0.05, f(30) > 0.05, round(f(31),2), round(f(30),3))"])[-1] == "TRUE TRUE 0.03 0.053")
ok("Section 7", R["steps"]["right"] == 285 and R["breath"]["right"] == 223 and R["steps"]["gain"] == 14.75 and R["breath"]["gain"] == -.75 and R["steps"]["p"] == 0 and near(R["steps"]["true"], 11.9, 1)
   and R["steps"]["lo"] < R["steps"]["true"] < R["steps"]["hi"] and all((f["lo"] > 0) == (f["idea"] == "steps") for f in d["forest"]) and all(abs(f["true"]) < 1e-9 for f in d["forest"] if f["idea"] != "steps"))
ok("tries", F["lucky"] == 427)
PG = json.loads((HERE / "figures/playground.json").read_text()); c = lambda k, w: round(400 * PG[k][w])
ok("Figure 1.6", c("0.0|40|1", "big") == 75 and c("0.0|40|1", "flag") == 1 and c("0.6|100|3", "flag") == 316 and c("0.6|40|1", "flag") == 41 and c("0.6|40|10", "flag") == 375 and near(PG["0.6|40|1"]["true"], 11.2, 1) and len(PG) == 48)
ok("Figure 1.6: tiles agree with the orange bars", all(sum(v["hist"]) == 400 and sum(v["hist"][8:]) == round(400 * v["big"]) for v in PG.values()))
ok("Figure 1.6: a useless idea rarely passes", max(v["flag"] for k, v in PG.items() if k.startswith("0.0")) <= .05)
ok("Figure 1.6: more answers never make a good idea much harder to show", all(PG[f"{e}|{q}|10"]["flag"] >= PG[f"{e}|{q}|1"]["flag"] for e in ("0.3", "0.6", "1.0") for q in (20, 40, 100, 200)))
s = 100 * math.sqrt(.7 * .3 / 100); ok("Exercise 1", near(s, 4.6, 1) and near(s * math.sqrt(2), 6.5, 1) and near(8 / 6.5, 1.2, 1))
cards = [1, 1, 1, 1, 0, 0]; k = [sum(cards[i] for i in t) for t in itertools.combinations(range(6), 3)]
ok("Exercise 2", len(k) == 20 and sum(abs(2 * x - 4) >= 2 for x in k) == 8 and k.count(3) == 4 and k.count(1) == 4)
ok("the expert's loss", F["expert23"] == [16, 28] and near(ns["shuffle_test"]([1] * 16 + [0] * 24, [1] * 28 + [0] * 12), .01, 2))
ok("find out more", near(F["se_real"], 7.2, 1) and min(model.BASE) >= .3 and max(model.BASE) <= .95)
ok("quiz", near(9 / 11, .8, 1))
m1 = [int(x) for x in re.findall(r"^\| \d+\. .*? \| (\d+) \|$", SRC, re.M)]; heads = [int(x) for x in re.findall(r"^## \d+\. .*? \| (\d+) min$", SRC, re.M)]
ok("the time budget adds up", m1 == heads and sum(m1[:4]) == 21 and sum(m1[4:]) == 31)
ok("no em dashes", "—" not in SRC)
from statistics import NormalDist
ok("Figure 1.6: a lucky gain of 10 points is as common as Figure 1.2 and the formula say", abs(PG["0.0|40|1"]["big"] - (1 - NormalDist(0, 10.4).cdf(8.75))) < .05 and abs(PG["0.0|40|1"]["big"] - F["big200"] / 200) < .05)
if "--playground" in sys.argv:
    ok("playground.json is what the model gives", json.loads(json.dumps(model.playground())) == PG)
print(f"check.py: {n} checks passed")
