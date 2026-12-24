#!/usr/bin/env python3
"""The concept diagrams of Chapter 1, drawn from the chapter's own numbers (figdata.json).
D[name] = (figure number, title, one-line message, height, alt text, draw function); every drawing is 400 wide.
page(name) is the version in the text; slide(name) is 1920 x 1080. Run this file to write NAME.svg and NAME.png for each."""
import json, math, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
DATA = json.loads((HERE / "figdata.json").read_text()); F = DATA["facts"]; SE = F["seg"]
INK, MUT, LN, BLUE, ORA, GRN, GREY, PALE, B1, B2 = "#222222", "#5b5b57", "#bdb9ac", "#1f5fa8", "#c4561c", "#2f7d45", "#8b8b85", "#f3f1ea", "#a9a69b", "#dedbd1"
LBLUE, LORA = "#e8f0fa", "#fbeee6"
FONT = 'font-family="Georgia, Gelasio, serif"'


def t(x, y, s, size=13, col=INK, a="middle", w=None, it=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{col}" text-anchor="{a}"' + (f' font-weight="{w}"' if w else "") + (' font-style="italic"' if it else "") + f'>{s}</text>'
def box(x, y, w, h, fill="#ffffff", st=INK, r=6, sw=1.3, dash=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{st}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def ln(x1, y1, x2, y2, col=INK, sw=1.3, dash=""):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{col}" stroke-width="{sw}"' + (f' stroke-dasharray="{dash}"' if dash else "") + "/>"
def head(x, y, ang, col=INK, k=6):
    p = [(x, y)] + [(x - k * math.cos(ang + d), y - k * math.sin(ang + d)) for d in (.45, -.45)]
    return '<polygon points="' + " ".join(f"{u:.1f},{v:.1f}" for u, v in p) + f'" fill="{col}"/>'
def arrow(x1, y1, x2, y2, col=INK, sw=1.3):
    g = math.atan2(y2 - y1, x2 - x1); return ln(x1, y1, x2 - 4 * math.cos(g), y2 - 4 * math.sin(g), col, sw) + head(x2, y2, g, col)
def path(d, col=INK, sw=1.3, fill="none"): return f'<path d="{d}" fill="{fill}" stroke="{col}" stroke-width="{sw}"/>'
halo = lambda s: s.replace('<text ', '<text paint-order="stroke" stroke="#ffffff" stroke-width="5" ')
def dot(x, y, r, fill, st="none", sw=0): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{st}" stroke-width="{sw}"/>'
def cells(x, y, k, col, cols=20, s=7.4, g=1.6, n=40, order=None):
    on = set(order if order is not None else range(k))
    return "".join(f'<rect x="{x + (i % cols) * (s + g):.1f}" y="{y + (i // cols) * (s + g):.1f}" width="{s}" height="{s}" rx="1" fill="{col if i in on else "#ffffff"}" stroke="{col}" stroke-width=".9"/>' for i in range(n))
sg = lambda v: ("+" if v > 0 else "−" if v < 0 else "") + f"{abs(v):g}"


def story():
    o = box(120, 6, 160, 40, PALE) + t(200, 23, "the same 40 sums", 14, w=700) + t(200, 38, "the same assistant", 12, MUT)
    for x, name, a, b in ((8, "first evening", 21, 27), (211, "next morning", 22, 20)):
        m = x + 90; o += path(f"M{200 + (-30 if x < 100 else 30)} 46 C{200 + (-30 if x < 100 else 30)} 62 {m} 56 {m} 70") + head(m, 74, math.pi / 2)
        o += t(m, 91, name, 15, w=700)
        o += t(x, 116, "without the four words", 12, BLUE, "start") + cells(x, 122, a, BLUE) + t(x, 156, f"{a} of the 40 right", 13, BLUE, "start", 700)
        o += t(x, 184, "with the four words", 12, ORA, "start") + cells(x, 190, b, ORA) + t(x, 224, f"{b} of the 40 right", 13, ORA, "start", 700)
        o += ln(x, 236, x + 180, 236, LN) + t(m, 255, f"{abs(b - a)} {'more' if b > a else 'fewer'} with the words", 14, w=700)
    return o


def kinds():
    o = ""
    for x, name, q, outs, col, sub, lab in ((4, "Deterministic", "240 × 15%", ["36", "36", "36"], BLUE, "a calculator", "same input, same output"),
                                            (206, "Stochastic", "15% off £240?", ["£204", "£204", "£216"], ORA, "an AI assistant", "same input, different outputs")):
        m = x + 95; o += t(m, 18, name, 16, w=700) + t(m, 34, sub, 12.5, MUT, it=True)
        for k, r in enumerate(outs):
            y = 48 + 40 * k; o += box(x, y, 98, 28, PALE, LN) + t(x + 49, y + 18.5, q, 13) + arrow(x + 102, y + 14, x + 128, y + 14)
            odd = r == "£216"; o += box(x + 132, y, 54, 28, LORA if odd else LBLUE, ORA if odd else BLUE) + t(x + 159, y + 19, r, 14, ORA if odd else BLUE, w=700)
        o += t(m, 186, lab, 13, w=700)
    return o + ln(200, 8, 200, 190, LN)


def prompt():
    o = box(8, 8, 262, 88, LORA, ORA) + t(20, 27, "Written once, by the owner", 12, ORA, "start", 700)
    o += t(20, 47, "You help the customers of a bicycle", 13.5, a="start") + t(20, 64, "shop with their sums.", 13.5, a="start") + t(20, 85, "Take a deep breath.", 13.5, ORA, "start", 700)
    o += box(8, 104, 262, 72, LBLUE, BLUE) + t(20, 123, "Written each time, by the customer", 12, BLUE, "start", 700)
    o += t(20, 143, "The bicycle costs £240 and there is", 13.5, a="start") + t(20, 160, "15% off. What do I pay?", 13.5, a="start")
    o += path("M278 10 h8 v164 h-8", MUT) + ln(286, 92, 294, 92, MUT) + t(300, 97, "the prompt", 15, a="start", w=700)
    return o + arrow(139, 180, 139, 200) + t(139, 215, "the assistant reads all of it together", 12.5, MUT, it=True)


def lm():
    o = box(70, 6, 260, 30, PALE, LN) + t(200, 26, "15% of £240 is £ …", 15) + arrow(200, 38, 200, 56)
    o += box(105, 58, 190, 40, LBLUE, BLUE, 8) + t(200, 83, "language model", 16, BLUE, w=700) + arrow(200, 100, 200, 118)
    o += t(60, 134, "next piece", 11.5, MUT) + t(238, 134, "how likely it is", 11.5, MUT)
    for k, (n, p, _, right) in enumerate(DATA["tokens"]):
        y = 142 + 25 * k; o += box(40, y, 40, 19, "#ffffff", BLUE if right else GREY, 3) + t(60, y + 14.5, n, 13.5, BLUE if right else INK, w=700)
        o += f'<rect x="92" y="{y + 2}" width="{p * 260:.1f}" height="15" fill="{BLUE if right else B1}"/>' + t(98 + p * 260, y + 14.5, f"{p * 100:.0f}%", 13, a="start")
    return o


def tokens():
    o, x = t(8, 16, "the answer so far", 12, MUT, "start", it=True), 8
    for s, w in (("15", 36), ("%", 30), ("of", 36), ("£", 26), ("240", 46), ("is", 32), ("£", 26)):
        o += box(x, 24, w, 38, PALE, INK, 4) + t(x + w / 2, 49, s, 17); x += w + 6
    o += box(x + 6, 24, 60, 38, "#ffffff", BLUE, 4, 1.8, "5 3") + t(x + 36, 49, "?", 18, BLUE, w=700) + t(x + 36, 80, "next token", 12.5, BLUE, w=700)
    return o + arrow(8, 76, x - 10, 76, MUT) + t(8, 94, "written from left to right, one tile at a time", 12, MUT, "start", it=True)


SH = [BLUE, "#d3d0c6", "#b7b4a9", "#94918a"]
def wheel():
    o = ""
    for j, (T, name, sub) in enumerate((("0.5", "low", "temperature 0.5"), ("1", "medium", "temperature 1"), ("2", "high", "temperature 2"))):
        cx, cy, r, P = 68 + 132 * j, 101, 54, DATA["temps"][T]; a = -math.pi / 2 - P[0] * math.pi
        o += t(cx, 16, name, 15, w=700) + t(cx, 30, sub, 12, MUT, it=True) + f'<polygon points="{cx - 5},{cy - r - 9} {cx + 5},{cy - r - 9} {cx},{cy - r + 1}" fill="{INK}"/>'
        for k, p in enumerate(P):
            b = a + p * 2 * math.pi; q = lambda g: f"{cx + r * math.cos(g):.2f} {cy + r * math.sin(g):.2f}"
            o += f'<path d="M{cx} {cy}L{q(a)}A{r} {r} 0 {int(b - a > math.pi)} 1 {q(b)}Z" fill="{SH[k]}" stroke="#ffffff" stroke-width="1"/>'
            m = (a + b) / 2
            if k == 0: o += t(cx, cy - 12, "36", 18, "#ffffff", w=700)
            elif p > .1: o += t(cx + r * .72 * math.cos(m), cy + r * .72 * math.sin(m) + 4, DATA["tokens"][k][0], 11.5)
            a = b
        o += t(cx, 177, f"right: {P[0] * 100:.0f}%", 14, BLUE, w=700) + t(cx, 194, f"wrong: {(1 - P[0]) * 100:.0f}%", 13, MUT)
    return o + t(200, 215, "Maya’s assistant uses the wheel in the middle", 12.5, MUT, it=True)


def iceberg():
    o = '<rect x="6" y="84" width="388" height="150" fill="#e8f0fa"/>' + path("M6 84 q12 -5 24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 t24 0 h4", BLUE, 1.4)
    o += '<polygon points="150,84 176,34 200,20 226,46 252,84" fill="#ffffff" stroke="#222222" stroke-width="1.4"/><polygon points="150,84 252,84 322,122 330,168 268,220 150,226 82,186 74,126" fill="#ffffff" fill-opacity=".8" stroke="#222222" stroke-width="1.4"/>'
    o += t(201, 70, "27 of 40", 13.5, w=700) + t(290, 44, "what Maya sees:", 12.5, MUT, "start", it=True) + t(290, 60, "the score", 14, a="start", w=700)
    o += t(202, 120, "the probability of a right", 13.5) + t(202, 137, "answer to each question", 13.5) + t(202, 158, "and", 12.5, MUT, it=True) + t(202, 179, "the part that chance", 13.5) + t(202, 196, "played that evening", 13.5)
    return o + t(12, 78, "in view", 12, MUT, "start", it=True) + t(12, 104, "hidden", 12, BLUE, "start", it=True)


def gain():
    s, g, x0 = 7.6, 1.5, 18; X = lambda k: x0 + k * (s + g)
    row = lambda y, k, col: "".join(f'<rect x="{X(i):.1f}" y="{y}" width="{s}" height="26" rx="1" fill="{col if i < k else "#ffffff"}" stroke="{col}" stroke-width=".9"/>' for i in range(40))
    o = t(x0, 18, "Without the four words", 13.5, BLUE, "start", 700) + t(382, 18, "21 of 40 right = 52.5%", 13.5, BLUE, "end") + row(26, 21, BLUE)
    o += t(x0, 80, "With the four words", 13.5, ORA, "start", 700) + t(382, 80, "27 of 40 right = 67.5%", 13.5, ORA, "end") + row(88, 27, ORA)
    a, b = X(21) - g / 2, X(27) - g / 2; o += ln(a, 26, a, 124, INK, 1.1, "4 3") + ln(b, 88, b, 124, INK, 1.1, "4 3") + path(f"M{a:.1f} 126 v6 H{b:.1f} v-6")
    return o + t((a + b) / 2, 151, "the gain", 15, w=700) + t((a + b) / 2, 169, "6 more right answers = 15 points", 13)


def bias():
    o = ""
    for j, (name, col, sub) in enumerate((("Chance", BLUE, "scattered around the truth"), ("Bias", ORA, "all pulled to one side"))):
        cx, cy = 100 + 200 * j, 112; P = DATA["target"][j]
        o += t(cx, 18, name, 16, col, w=700) + "".join(dot(cx, cy, r, "none" if r > 5 else INK, INK if r > 5 else "none", 1.1 if r > 5 else 0) for r in (78, 52, 26, 3))
        o += "".join(dot(cx + 78 * u, cy - 78 * v, 4.6, col, "#ffffff", 1) for u, v in P)
        mx, my = cx + 78 * sum(u for u, _ in P) / 12, cy - 78 * sum(v for _, v in P) / 12
        o += ln(mx - 7, my - 7, mx + 7, my + 7, "#ffffff", 5) + ln(mx - 7, my + 7, mx + 7, my - 7, "#ffffff", 5) + ln(mx - 7, my - 7, mx + 7, my + 7, INK, 2.4) + ln(mx - 7, my + 7, mx + 7, my - 7, INK, 2.4) + t(cx, 209, sub, 13)
    return o + t(200, 230, "× marks the average of the twelve dots", 12, MUT, it=True)


def ruler():
    x0, x1, y, h = 18, 382, 92, 17; X = lambda v: x0 + (v + 35) / 70 * (x1 - x0); o = ""
    for k, c in ((2, B2), (1, B1)): o += f'<rect x="{X(-k * SE):.1f}" y="{y - h}" width="{X(k * SE) - X(-k * SE):.1f}" height="{2 * h}" fill="{c}"/>'
    o += ln(x0 - 6, y, x1 + 6, y, INK, 1.6)
    for v in range(-30, 31, 10): o += ln(X(v), y - 5, X(v), y + 5) + t(X(v), y + h + 15, sg(v), 12, MUT)
    for v, name in ((15, "Maya’s evening"), (-5, "Next morning")):
        d = 9 if v > 0 else -9
        o += ln(X(v), y - h - 22, X(v), y, ORA, 1.4) + dot(X(v), y, 5.5, ORA, "#ffffff", 1.5) + t(X(v) + d, y - h - 41, name, 13, ORA, w=700) + t(X(v) + d, y - h - 27, sg(v), 13, ORA, w=700)
    o += t(X(0), y + h + 32, "gain, in points", 12, MUT, it=True)
    for k, yy, s in ((1, y + h + 47, "one standard error: ±11"), (2, y + h + 76, "two standard errors: ±22")):
        o += path(f"M{X(-k * SE):.1f} {yy - 5}V{yy}H{X(k * SE):.1f}V{yy - 5}", MUT, 1.2) + t(X(0), yy + 14, s, 12.5)
    for v in (-29, 29): o += t(X(v), y - h - 9, "chance rarely", 11, MUT, it=True) + t(X(v), y - h + 3, "gets here", 11, MUT, it=True)
    return o


def idea():
    import random
    r = random.Random(4); lab = [("b", 1)] * 21 + [("b", 0)] * 19 + [("o", 1)] * 27 + [("o", 0)] * 13; r.shuffle(lab); A, B = lab[:40], lab[40:]
    ra, rb = sum(v for _, v in A), sum(v for _, v in B)
    pile = lambda x, y, on, col: cells(x, y, 0, col, 10, 10, 2, 40, on)
    o = t(12, 16, "1. Maya’s two piles", 13.5, a="start", w=700)
    o += pile(12, 24, range(21), BLUE) + t(70, 88, "without: 21 right", 12, BLUE) + pile(152, 24, range(27), ORA) + t(210, 88, "with: 27 right", 12, ORA)
    o += arrow(140, 96, 140, 114) + t(12, 134, "2. Gather all 80 cards, and shuffle", 13.5, a="start", w=700)
    for k in range(9): o += f'<rect x="{92 + 11 * k}" y="{143 + (k * 7) % 5}" width="18" height="24" rx="2" fill="{GREY if k % 3 else "#ffffff"}" stroke="{MUT}" transform="rotate({(k * 37) % 30 - 15} {101 + 11 * k} 155)"/>'
    o += arrow(140, 176, 140, 194) + t(12, 214, "3. Deal two new piles", 13.5, a="start", w=700)
    o += pile(12, 222, [i for i, c in enumerate(A) if c[1]], GREY) + t(70, 286, f"new pile 1: {ra} right", 12, MUT) + pile(152, 222, [i for i, c in enumerate(B) if c[1]], GREY) + t(210, 286, f"new pile 2: {rb} right", 12, MUT)
    o += arrow(140, 294, 140, 312) + t(12, 332, "4. Write down the gap", 13.5, a="start", w=700) + t(172, 332, f"here {sg(2.5 * (rb - ra))} points", 13, MUT, "start")
    o += path("M288 328 H330 Q344 328 344 314 V168 Q344 154 330 154 H214", INK, 1.5) + head(206, 154, math.pi, INK, 8)
    return o + t(352, 232, "again,", 13, a="start", w=700) + t(352, 248, "2,000", 13, a="start", w=700) + t(352, 264, "times", 13, a="start", w=700)


R = {f["idea"]: f for f in DATA["forest"]}
def anatomy():
    X = lambda v: 24 + (v + 12) / 36 * 352; o = ln(X(0), 34, X(0), 212, MUT, 1.3, "5 4") + t(X(0), 26, "zero: no change", 12.5, MUT, it=True)
    for idea_, y, col, name in (("steps", 92, GRN, "“Step by step”"), ("breath", 176, GREY, "“Take a deep breath”")):
        f = R[idea_]; a, b, m = X(f["lo"]), X(f["hi"]), X(f["gain"])
        o += ln(a, y, b, y, col, 5) + ln(a, y - 8, a, y + 8, col, 2.4) + ln(b, y - 8, b, y + 8, col, 2.4) + dot(m, y, 7, col, "#ffffff", 1.8)
        o += t(a, y + 23, f'{"−" if f["lo"] < 0 else ""}{abs(f["lo"]):.0f}', 13, MUT) + t(b, y + 23, f'{f["hi"]:.0f}', 13, MUT) + halo(t(m, y + 23, f'{"−" if f["gain"] < 0 else ""}{abs(f["gain"]):.2f}', 13, "#6b6b66" if col == GREY else col, w=700))
    a, b, m = X(R["steps"]["lo"]), X(R["steps"]["hi"]), X(R["steps"]["gain"])
    o += t(m, 54, "“Step by step”", 14, GRN, w=700) + t(m, 72, "the whole bar is above zero", 12.5) + halo(t(X(0), 140, "“Take a deep breath”", 14, "#6b6b66", w=700)) + halo(t(X(0), 158, "zero is inside the bar", 12.5))
    o += ln(24, 212, 376, 212) + "".join(ln(X(v), 208, X(v), 216) + t(X(v), 230, sg(v), 12, MUT) for v in (-10, 0, 10, 20))
    return o + t(200, 247, "gain, in points", 12, MUT, it=True)


def bags():
    bag = lambda x, col: path(f"M{x + 14} 34 q-26 34 -10 62 q40 14 92 0 q16 -28 -10 -62 z", col, 1.6, "#ffffff") + path(f"M{x + 10} 34 q36 -9 80 0", col, 3)
    o = t(98, 18, "plain assistant", 13.5, BLUE, w=700) + t(302, 18, "step by step", 13.5, GRN, w=700) + bag(48, BLUE) + bag(252, GRN)
    for x, k, col in ((98, 226, BLUE), (302, 285, GRN)): o += t(x, 62, f"{k} of the 400", 12.5, col, w=700) + t(x, 78, "slips say “right”", 12)
    o += arrow(98, 106, 170, 136, BLUE) + arrow(302, 106, 230, 136, GRN) + t(200, 112, "draw 400", 12.5) + t(200, 126, "from each,", 12.5)
    o += t(200, 154, "putting every slip back: one new gain", 13.5, w=700) + arrow(200, 162, 200, 182) + t(210, 177, "2,000 times", 12.5, MUT, "start", it=True)
    H = {}
    for g in DATA["boot"]: k = math.floor(g / 1.0 + 1e-9); H[k] = H.get(k, 0) + 1
    f = R["steps"]; X = lambda v: 40 + (v - 1) / 28 * 320; mx = max(H.values()); y0 = 268
    for k, c in H.items():
        mid = f["lo"] <= k + .5 <= f["hi"]; h = 74 * c / mx; o += f'<rect x="{X(k) + .6:.1f}" y="{y0 - h:.1f}" width="{320 / 28 - 1.2:.1f}" height="{h:.1f}" fill="{GRN if mid else B2}"/>'
    o += ln(36, y0, 364, y0) + "".join(t(X(v), y0 + 15, sg(v), 12, MUT) for v in (5, 10, 15, 20, 25))
    a, b = X(f["lo"]), X(f["hi"]); o += path(f"M{a:.1f} {y0 + 22} v6 H{b:.1f} v-6", INK) + t((a + b) / 2, y0 + 44, f"the error bar: {f['lo']:.0f} to {f['hi']:.0f} points", 13.5, w=700)
    return o


D = {"story": ("1.1", "Maya’s test, twice", "The same test on the same assistant gave a different score", 262, "The same 40 sums go to the same assistant on two occasions. First evening: 21 of the 40 right without the four words, 27 with them. Next morning: 22 without, 20 with.", story),
     "kinds": ("1.2", "Two kinds of system", "A calculator repeats itself, and an AI assistant may not", 194, "Left, deterministic: a calculator is given 240 times 15% three times and shows 36 each time. Right, stochastic: an AI assistant is asked for 15% off £240 three times and answers £204, £204 and £216.", kinds),
     "prompt": ("1.3", "What is in a prompt", "The assistant reads the instructions and the question together", 222, "A prompt has two parts. The owner writes the first part once: you help the customers of a bicycle shop with their sums, take a deep breath. The customer writes the second part: the bicycle costs £240 and there is 15% off, what do I pay?", prompt),
     "lm": ("1.4", "What a language model does", "It gives a list of possible next pieces, and says how likely each one is", 246, "The text 15% of £240 is £ goes into a language model. Out comes a list of possible next pieces: 36 with 80%, 24 with 8%, 35 with 7% and 30 with 5%.", lm),
     "tokens": ("1.5", "An answer made of tokens", "It writes one tile, looks at everything so far, and only then writes the next", 102, "Seven tiles in a row: 15, %, of, £, 240, is, £. An eighth tile is dashed and holds a question mark: the next token.", tokens),
     "wheel": ("1.6", "Sampling at three temperatures", "Turn the temperature up, and the wrong slices grow", 222, "Three prize wheels with the tokens 36, 24, 35 and 30. The right token, 36, takes 98% of the wheel at a low temperature, 80% at a medium one and 54% at a high one.", wheel),
     "iceberg": ("1.8", "The score, and what lies beneath it", "A score is the visible tip, and chance is hidden underneath", 240, "An iceberg. Above the water: the score, 27 of 40, which Maya sees. Below the water: the probability of a right answer to each question, and the part that chance played that evening.", iceberg),
     "gain": ("1.9", "What a gain is", "New success rate minus old success rate, in points", 176, "Two strips of 40 squares. Without the four words 21 of 40 are right, 52.5%. With them 27 of 40 are right, 67.5%. The bracket between the two ends is the gain: 6 more right answers, or 15 points.", gain),
     "bias": ("1.11", "Chance and bias", "Repeating a test averages out chance. It does not remove bias", 236, "Two targets with twelve dots each. On the left the dots are scattered around the centre and their average is close to it. On the right the dots are close together but away from the centre, and so is their average.", bias),
     "ruler": ("1.12", "The chance ruler", "On 40 questions, chance could easily make any gain under about 22 points", 206, "A ruler of gains from minus 35 to plus 35 points. A dark band covers 11 points on either side of zero and a light band covers 22. Maya’s evening, plus 15, and the next morning, minus 5, both lie inside the bands.", ruler),
     "idea": ("1.13", "The shuffle test", "If the labels mean nothing, shuffling them changes nothing that matters", 340, "Four steps from top to bottom: Maya’s two piles of 40 cards, all 80 cards gathered and shuffled, two new piles dealt, and the gap between them written down. An arrow leads back to the shuffle: again, 2,000 times.", idea),
     "anatomy": ("1.15", "How to read an error bar", "Look at whether the bar touches zero, not only at the dot", 252, "Two error bars on a line of gains. Step by step: 14.75 points, from 8 to 21, all above zero. Take a deep breath: minus 0.75 points, from minus 8 to 6, with zero inside.", anatomy),
     "bags": ("1.16", "Where an error bar comes from", "Draw, write down, put back", 318, "Two bags of 400 slips, with 226 and 285 that say right. 400 slips are drawn from each bag, each one put back, to give one new gain. The 2,000 new gains form a heap, and its middle 95%, from 8 to 21 points, is the error bar.", bags)}


def page(name):
    n, title, msg, h, alt, f = D[name]
    return f'<svg viewBox="0 0 400 {h}" role="img" aria-label="{alt}" {FONT}>{f()}</svg>'


def slide(name):
    n, title, msg, h, alt, f = D[name]; k = min(1680 / 400, 770 / h)
    foot = "A sketch of the idea. " if name in ("tokens", "iceberg", "prompt") else "Simulated assistant, not a real AI model. "
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" {FONT}><rect width="1920" height="1080" fill="#ffffff"/>' + t(120, 115, title, 58, a="start", w=700) + t(120, 172, msg, 34, MUT, "start")
            + f'<g transform="translate({960 - 200 * k:.1f} {215 + (770 - h * k) / 2:.1f}) scale({k:.4f})">{f()}</g>' + t(120, 1045, f"{foot}Is It Really Better?, Figure {n} · m2lab.io/books", 24, MUT, "start") + "</svg>")


if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[2] / "_build"))
    import render_diagrams
    names = [a for a in sys.argv[1:] if a in D] or list(D); ps = []
    for n in names: p = HERE / f"d-{n}.svg"; p.write_text(slide(n)); ps.append(p)
    print(len(render_diagrams.render(ps)), "diagrams")
