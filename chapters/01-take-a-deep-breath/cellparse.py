"""Read the code cells of a chapter.md and run them, in Python and in R. Used by the builder and by each chapter's check.py."""
import re, subprocess, tempfile

CELL_RE = re.compile(r"^::: cell (\d+) (.*?)\n(.*?)^:::$", re.S | re.M)


def parse(src):
    """The cells of a chapter: [{n, title, code: {python, r}, notes: {python: {line: text}, r: {...}}}]."""
    out = []
    for m in CELL_RE.finditer(src):
        body = m.group(3)
        code = {l: re.search(rf"```{l}\n(.*?)\n```", body, re.S).group(1) for l in ("python", "r")}
        notes = {"python": {}, "r": {}}
        for a, txt in re.findall(r"^note (.*?) :: (.*)$", body, re.M):
            keys = [k.strip() for k in a.split(" | ")]
            for lang, key in zip(("python", "r"), keys if len(keys) == 2 else keys * 2):
                hits = [i for i, ln in enumerate(code[lang].split("\n")) if key in ln]
                assert hits, f"cell {m.group(1)} ({lang}): no line contains {key!r}"
                notes[lang][hits[0]] = txt
        out.append({"n": int(m.group(1)), "title": m.group(2).strip(), "code": code, "notes": notes})
    return out


def run_python(codes):
    """Run code blocks one after another in one namespace; return what each prints."""
    import contextlib, io
    ns, outs = {}, []
    for c in codes:
        b = io.StringIO()
        with contextlib.redirect_stdout(b):
            exec(c, ns)
        outs.append(b.getvalue().rstrip())
    return outs


def run_r(codes):
    sep = "@@next@@"
    with tempfile.NamedTemporaryFile("w", suffix=".R", delete=False) as f:
        f.write(f'\ncat("{sep}\\n")\n'.join(codes))
    r = subprocess.run(["Rscript", "--vanilla", f.name], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return ["\n".join(l.rstrip() for l in p.strip("\n").split("\n")).rstrip() for p in r.stdout.split(sep + "\n")]
