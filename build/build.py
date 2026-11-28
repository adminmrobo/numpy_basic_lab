"""보면서 배우는 NumPy — 카드마다 코드를 실제로 실행해 출력과 배열 그림 데이터를 만들고 index.html을 조립한다.

사용:
  python3 build/build.py            # 모든 부 → index.html
  python3 build/build.py p3         # 한 부만 시험 (build/_preview/p3.json)

카드 형식은 build/CARDS_GUIDE.md. 페이지의 숫자는 항상 실행 결과에서 온다.
"""
import contextlib, glob, importlib.util, io, json, os, re, sys, tempfile, traceback
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BUILD = os.path.join(ROOT, "build")


def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fmt(v):
    """원소 하나를 NumPy 출력과 비슷한 짧은 글자로."""
    if isinstance(v, (bool, np.bool_)):
        return "True" if v else "False"
    if isinstance(v, (np.complexfloating, complex)):
        z = complex(v)
        return f"{fmt(z.real)}{'+' if z.imag >= 0 else '-'}{fmt(abs(z.imag))}j"
    if isinstance(v, (float, np.floating)):
        f = float(v)
        if np.isnan(f):
            return "nan"
        if np.isinf(f):
            return "inf" if f > 0 else "-inf"
        if f.is_integer() and abs(f) < 1e12:
            return f"{int(f)}."
        return f"{f:.4g}" if abs(f) >= 1e-4 else f"{f:.3g}"
    if isinstance(v, (int, np.integer)):
        return str(int(v))
    return str(v)


def fmts(v):
    """값 하나(배열 밖): 1.0처럼 소수점 뒤 0을 보인다 (NumPy의 스칼라 출력과 같게)."""
    if isinstance(v, (float, np.floating)) and not isinstance(v, bool):
        f = float(v)
        if not (np.isnan(f) or np.isinf(f)) and f.is_integer() and abs(f) < 1e12:
            return f"{f:.1f}"
    return fmt(v)


def node(v, title=None, mask=None):
    """값 하나를 그림 데이터로. 배열은 격자, 배열 목록은 묶음, 나머지는 값 상자."""
    if isinstance(v, (list, tuple)) and v and all(isinstance(x, np.ndarray) for x in v):
        return {"t": "list", "title": title, "items": [node(x) for x in v]}
    if isinstance(v, np.ndarray):
        a = v
        if a.ndim == 0:
            return {"t": "val", "title": title, "v": fmts(a.item()), "dtype": str(a.dtype)}
        cells = [fmt(x) for x in a.reshape(-1).tolist()] if a.dtype.kind not in "fc" else [fmt(x) for x in a.reshape(-1)]
        n = {"t": "arr", "title": title, "shape": list(a.shape), "cells": cells, "dtype": str(a.dtype)}
        if mask is not None:
            m = np.asarray(mask)
            if m.dtype == bool and m.shape == a.shape:
                n["hl"] = [bool(x) for x in m.reshape(-1)]
            else:  # 평탄한 위치 목록
                hl = [False] * a.size
                for i in np.asarray(mask).reshape(-1).tolist():
                    hl[int(i)] = True
                n["hl"] = hl
        return n
    if isinstance(v, str):
        return {"t": "text", "title": title, "v": v}
    if isinstance(v, tuple):
        return {"t": "val", "title": title, "v": "(" + ", ".join(fmt(x) for x in v) + ("," if len(v) == 1 else "") + ")"}
    if isinstance(v, np.dtype) or isinstance(v, type):
        return {"t": "val", "title": title, "v": str(np.dtype(v)) if not isinstance(v, np.dtype) else str(v)}
    return {"t": "val", "title": title, "v": fmts(v) if not isinstance(v, (list, dict)) else str(v)}


PH = re.compile(r"\{([^{}]+)\}")


def fill(text, ns):
    """설명 문장 속 {식}을 실행 결과 값으로 바꾼다."""
    def rep(m):
        expr = m.group(1)
        spec = ""
        if re.search(r":[.0-9,]*[fgd%]$", expr):
            expr, spec = expr.rsplit(":", 1)
        v = eval(expr, ns)
        if spec:
            return format(float(v) if spec[-1] in "fg%" else int(v), spec)
        if isinstance(v, np.ndarray):
            if v.ndim == 1:
                return "[" + ", ".join(fmt(x) for x in v) + "]"
            return np.array2string(v, separator=", ")
        if isinstance(v, tuple):
            return "(" + ", ".join(fmt(x) for x in v) + ("," if len(v) == 1 else "") + ")"
        return fmts(v) if not isinstance(v, (str, list)) else str(v)
    return PH.sub(rep, text)


def run_code(code, tag):
    ns = {"__name__": "__main__"}
    buf = io.StringIO()
    cwd = os.getcwd()
    tmp = tempfile.mkdtemp()
    try:
        os.chdir(tmp)
        with contextlib.redirect_stdout(buf):
            exec(compile(code, tag, "exec"), ns)
    finally:
        os.chdir(cwd)
    return ns, buf.getvalue().rstrip("\n")


def run_card(c, part):
    c = dict(c)
    ns, out = run_code(c["code"], c["id"])
    c["output"] = out
    stages = []
    for st in c.pop("steps", []):
        label, caption, exprs = st[0], st[1], st[2]
        nodes = []
        for e in exprs:
            if isinstance(e, tuple):
                expr, mexpr = e
                nodes.append(node(eval(expr, ns), expr, eval(mexpr, ns)))
            else:
                nodes.append(node(eval(e, ns), e))
        stages.append({"label": label, "caption": fill(caption, ns), "nodes": nodes})
    c["stages"] = stages
    c["desc"] = fill(c.get("desc", ""), ns)
    if "math" in c:
        mt = dict(c["math"])
        mt["calc"] = fill(mt.get("calc", ""), ns)
        c["math"] = mt
    if "ai" in c:
        c["ai"] = {k: fill(v, ns) for k, v in c["ai"].items()}
    c["talk"] = [{"who": w, "mood": m, "text": fill(t, ns)} for (w, m, t) in c.get("talk", [])]
    c["part"] = part
    c.setdefault("tip", "")
    c["tip"] = fill(c["tip"], ns)
    return c


def run_exam(ex):
    """시험 문제: code를 실행하고 ans 식의 값을 정답 글자로 만든다. 보기 순서는 고정."""
    out = []
    for q in ex["qs"]:
        q = dict(q)
        if "code" in q and "ans" in q:
            ns, printed = run_code(q["code"], "exam")
            right = fill("{" + q["ans"] + "}", ns)
            opts = list(q.get("wrong", []))
            pos = q.get("pos", 0) % (len(opts) + 1)
            opts.insert(pos, right)
            assert len(set(opts)) == len(opts), ("보기 중복", q["q"], opts)
            q["o"], q["a"] = opts, pos
            q["why"] = fill(q.get("why", ""), ns)
            q.pop("wrong"); q.pop("ans"); q.pop("pos", None)
        out.append(q)
    e = dict(ex)
    e["qs"] = out
    return e


def build_part(m):
    P = dict(m.PART)
    cards, bad = [], []
    for c in m.CARDS:
        try:
            cards.append(run_card(c, P["no"]))
        except Exception:
            bad.append(c["id"])
            print("FAIL", c["id"])
            traceback.print_exc()
    P["cards"] = cards
    if "exam" in P:
        P["exam"] = run_exam(P["exam"])
    if "quiz" in P:
        P["quiz"] = [dict(q, why=q.get("why", "")) for q in P["quiz"]]
    return P, bad


def main(only):
    files = sorted(glob.glob(os.path.join(BUILD, "parts", "p*.py")))
    parts, bad = [], []
    for p in files:
        key = os.path.basename(p)[:-3]
        if only and key not in only:
            continue
        P, b = build_part(load(p))
        parts.append(P)
        bad += b
        print("ok  ", key, len(P["cards"]), "cards", "fail:", b)
    ids = [c["id"] for P in parts for c in P["cards"]]
    assert len(ids) == len(set(ids)), "같은 id가 두 번"
    if only:
        os.makedirs(os.path.join(BUILD, "_preview"), exist_ok=True)
        for P in parts:
            json.dump(P, open(os.path.join(BUILD, "_preview", "p%d.json" % P["no"]), "w"), ensure_ascii=False, indent=1)
        return bad
    tpl = open(os.path.join(BUILD, "template.html"), encoding="utf-8").read()
    data = json.dumps(parts, ensure_ascii=False).replace("</", "<\\/")
    html = (tpl.replace("__DATA__", data)
               .replace("__CARD_COUNT__", str(len(ids)))
               .replace("__NUMPY_VERSION__", np.__version__)
               .replace("__IMGS__", json.dumps(sorted(f for f in os.listdir(os.path.join(ROOT, "assets", "img")) if f.endswith(".webp")))))
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(html)
    # Colab 한 번에 붙여 넣기용 전체 코드
    with open(os.path.join(ROOT, "assets", "all_examples.py"), "w", encoding="utf-8") as f:
        f.write("# 보면서 배우는 NumPy — 모든 예제 코드 (NumPy %s에서 실행 확인)\n" % np.__version__)
        for P in parts:
            for c in P["cards"]:
                f.write("\n# %s ── %d부 · %s (%s)\n" % ("=" * 8, P["no"], c["title"], c["cmd"]))
                f.write(c["code"].rstrip() + "\n")
    print(len(ids), "cards -> index.html", "fail:", bad)
    return bad


if __name__ == "__main__":
    bad = main(set(sys.argv[1:]))
    if not sys.argv[1:]:
        r = os.path.join(ROOT, "kg", "reapply.py")
        if os.path.exists(r):
            import subprocess
            subprocess.run([sys.executable, r, ROOT])
    sys.exit(1 if bad else 0)
