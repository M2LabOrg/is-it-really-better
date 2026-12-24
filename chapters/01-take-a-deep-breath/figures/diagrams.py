#!/usr/bin/env python3
"""Figure 1.3, the luck ruler, drawn to scale from the chapter's own numbers.
page() is the version in the text (400 wide); slide() is 1920 x 1080. Run this file to write luck-ruler.svg and .png."""
import json, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
F = json.loads((HERE / "figdata.json").read_text())["facts"]
SE = F["seg"]                      # standard error of a gain on 40 questions, 11.1 points
EVENING, MORNING = 15, -5
INK, MUT, OR, B1, B2 = "#222222", "#5b5b57", "#c4561c", "#a9a69b", "#dedbd1"


def draw(x0, x1, y, s, lo=-35, hi=35):
    """The ruler between x0 and x1 at height y; s scales every size."""
    X = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    o, h = [], 17 * s
    t = lambda x, yy, txt, size=12, col=INK, anchor="middle", w="400", st="normal": o.append(
        f'<text x="{x:.1f}" y="{yy:.1f}" font-size="{size*s:.1f}" fill="{col}" text-anchor="{anchor}" font-weight="{w}" font-style="{st}">{txt}</text>')
    r = lambda a, b, c: o.append(f'<rect x="{X(a):.1f}" y="{y-h:.1f}" width="{X(b)-X(a):.1f}" height="{2*h:.1f}" fill="{c}"/>')
    r(-2 * SE, 2 * SE, B2); r(-SE, SE, B1)
    o.append(f'<line x1="{x0-6*s:.1f}" x2="{x1+6*s:.1f}" y1="{y:.1f}" y2="{y:.1f}" stroke="{INK}" stroke-width="{1.6*s:.1f}"/>')
    for v in range(-30, 31, 10):
        o.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{y-5*s:.1f}" y2="{y+5*s:.1f}" stroke="{INK}" stroke-width="{1.3*s:.1f}"/>')
        t(X(v), y + h + 15 * s, f"{'+' if v > 0 else '−' if v < 0 else ''}{abs(v)}", 12, MUT)
    for v, name, val in ((EVENING, "Maya’s evening", "+15"), (MORNING, "Next morning", "−5")):
        o.append(f'<line x1="{X(v):.1f}" x2="{X(v):.1f}" y1="{y-h-22*s:.1f}" y2="{y:.1f}" stroke="{OR}" stroke-width="{1.4*s:.1f}"/><circle cx="{X(v):.1f}" cy="{y:.1f}" r="{5.5*s:.1f}" fill="{OR}" stroke="#ffffff" stroke-width="{1.5*s:.1f}"/>')
        dx = (9 if v > 0 else -9) * s
        t(X(v) + dx, y - h - 41 * s, name, 13, OR, w="700"); t(X(v) + dx, y - h - 27 * s, val, 13, OR, w="700")
    def brace(a, b, yy, txt):
        d = 5 * s
        o.append(f'<path d="M{X(a):.1f} {yy-d:.1f}V{yy:.1f}H{X(b):.1f}V{yy-d:.1f}" fill="none" stroke="{MUT}" stroke-width="{1.2*s:.1f}"/>'); t(X(0), yy + 14 * s, txt, 12.5)
    t(X(0), y + h + 32 * s, "gain, in points", 12, MUT, st="italic")
    brace(-SE, SE, y + h + 47 * s, "one standard error: ±11")
    brace(-2 * SE, 2 * SE, y + h + 76 * s, "two standard errors: ±22")
    t(X(-29), y - h - 9 * s, "luck rarely", 11.5, MUT, st="italic"); t(X(29), y - h - 9 * s, "luck rarely", 11.5, MUT, st="italic")
    t(X(-29), y - h + 3 * s, "gets here", 11.5, MUT, st="italic"); t(X(29), y - h + 3 * s, "gets here", 11.5, MUT, st="italic")
    return "".join(o)


def page():
    return ('<svg viewBox="0 0 400 226" role="img" aria-label="A ruler of gains from minus 35 to plus 35 points. A dark band covers 11 points on either side of zero and a light band covers 22. '
            'Maya’s evening, plus 15, and the next morning, minus 5, both lie inside the bands." font-family="Georgia, Gelasio, serif">' + draw(18, 382, 92, 1) + "</svg>")


def slide():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" font-family="Georgia, Gelasio, serif"><rect width="1920" height="1080" fill="#ffffff"/>'
            f'<text x="120" y="130" font-size="60" font-weight="700" fill="{INK}">The luck ruler</text>'
            f'<text x="120" y="196" font-size="36" fill="{MUT}">On 40 questions, anything under about 22 points could easily be luck</text>'
            + draw(200, 1720, 560, 3) +
            f'<text x="120" y="1030" font-size="24" fill="{MUT}">Simulated assistant, success rate 56.5%. A result inside the bands does not prove the change is useless. Is It Really Better?, Figure 1.3 · m2lab.io/books</text></svg>')


if __name__ == "__main__":
    sys.path.insert(0, str(HERE.parents[2] / "_build"))
    import render_diagrams
    p = HERE / "luck-ruler.svg"; p.write_text(slide())
    print(render_diagrams.render([p]))
