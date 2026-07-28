"""
Core engine for the web app: builds the problem registry from the existing
starter/solutions files and grades submissions against the same test cases
run_tests.py uses.

Also runnable as a CLI (used by app.py so user code runs in an isolated,
timeout-able subprocess):

    python app_core.py grade_py <domain> <fn_name>   # code on stdin -> JSON on stdout
"""

import importlib
import inspect
import io
import json
import os
import re
import sqlite3
import sys
import textwrap
import traceback
import contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
SQL_DIR = os.path.join(HERE, "sql")
PROGRESS_PATH = os.path.join(HERE, ".progress.json")

for p in (HERE, SQL_DIR):
    if p not in sys.path:
        sys.path.insert(0, p)


# --------------------------------------------------------------------------- #
# Problem registry                                                             #
# --------------------------------------------------------------------------- #

DOMAINS = [
    ("numpy", "NumPy"),
    ("pandas", "Pandas"),
    ("stats", "Statistics"),
    ("ml", "Machine Learning"),
    ("algorithms", "Algorithms"),
    ("credit", "Credit Risk"),
]

SQL_SETS = [
    ("sql_general", "SQL — General", "sql_runner", "my_queries", "MY_QUERIES", "schema.sql"),
    ("sql_banking", "SQL — Banking", "banking_runner", "banking_queries", "BANKING_QUERIES", "banking_schema.sql"),
]

SECTIONS = [(d, label, "python") for d, label in DOMAINS] + \
           [(s[0], s[1], "sql") for s in SQL_SETS]


def _parse_problems_md():
    """Pull the full q1..q10 statements out of sql/problems.md."""
    path = os.path.join(SQL_DIR, "problems.md")
    out = {}
    if not os.path.exists(path):
        return out
    text = open(path).read()
    for m in re.finditer(r"\*\*(q\d+)\.\*\*\s*(.*?)(?=\n\*\*q\d+\.\*\*|\Z)", text, re.S):
        out[m.group(1)] = re.sub(r"\s*\n\s*", " ", m.group(2)).strip()
    return out


def build_registry():
    """Return an ordered list of problem dicts (pure data, no callables)."""
    import run_tests as RT

    try:
        from stories import STATEMENTS as RICH
    except Exception:
        RICH = {}

    problems = []
    for domain, label in DOMAINS:
        starter = importlib.import_module(f"starter_{domain}")
        order, counts = [], {}
        for fn, _ in RT.TESTS[domain]:
            counts[fn] = counts.get(fn, 0) + 1
            if fn not in order:
                order.append(fn)
        for fn in order:
            f = getattr(starter, fn)
            sig = inspect.signature(f)
            rich = (RICH.get((domain, fn)) or "").strip()
            problems.append({
                "id": f"py:{domain}:{fn}",
                "kind": "python",
                "section": domain,
                "section_label": label,
                "title": fn,
                "statement": rich or inspect.getdoc(f) or "",
                "rich": bool(rich),
                "stub": (f"def {fn}{sig}:\n"
                         "    # your code here — rename the function if you like,\n"
                         "    # only the returned results are graded\n"
                         "    raise NotImplementedError\n"),
                "n_cases": counts[fn],
                "language": "python",
                "fn": fn,
            })

    md_statements = _parse_problems_md()
    for set_id, label, runner_mod, _, _, _ in SQL_SETS:
        runner = importlib.import_module(runner_mod)
        prefill = _existing_sql_answers(set_id)
        for qid in runner.QIDS:
            rich = (RICH.get((set_id, qid)) or "").strip()
            statement = rich or md_statements.get(qid, runner.PROMPTS[qid])
            problems.append({
                "id": f"sql:{set_id}:{qid}",
                "kind": "sql",
                "section": set_id,
                "section_label": label,
                "title": f"{qid} — {runner.PROMPTS[qid]}",
                "statement": statement,
                "rich": bool(rich),
                "stub": prefill.get(qid) or f"-- {runner.PROMPTS[qid]}\n-- write your query here\n",
                "n_cases": 1,
                "language": "sql",
                "qid": qid,
            })
    return problems


def _existing_sql_answers(set_id):
    """If the user already wrote queries in my_queries.py / banking_queries.py,
    surface them as the editor prefill so no work is lost."""
    for sid, _, _, mod_name, var_name, _ in SQL_SETS:
        if sid == set_id:
            try:
                mod = importlib.import_module(mod_name)
                d = getattr(mod, var_name, {}) or {}
                return {k: textwrap.dedent(v).strip() + "\n" for k, v in d.items() if (v or "").strip()}
            except Exception:
                return {}
    return {}


def get_solution(problem):
    """Reference solution source for a problem dict."""
    if problem["kind"] == "python":
        mod = importlib.import_module(f"solutions_{problem['section']}")
        return inspect.getsource(getattr(mod, problem["fn"]))
    for set_id, _, runner_mod, _, _, _ in SQL_SETS:
        if set_id == problem["section"]:
            runner = importlib.import_module(runner_mod)
            return textwrap.dedent(runner.SOLUTIONS[problem["qid"]][0]).strip()
    return ""


# --------------------------------------------------------------------------- #
# Grading — Python (run as a subprocess from app.py)                           #
# --------------------------------------------------------------------------- #

def _preview(x, n=800):
    s = repr(x)
    return s if len(s) <= n else s[:n] + " ..."


def _accepts_n_positional(fn, n):
    """Can fn be called with n positional args?"""
    try:
        sig = inspect.signature(fn)
    except (TypeError, ValueError):
        return True
    required = max_pos = 0
    for p in sig.parameters.values():
        if p.kind in (p.POSITIONAL_ONLY, p.POSITIONAL_OR_KEYWORD):
            max_pos += 1
            if p.default is p.empty:
                required += 1
        elif p.kind == p.VAR_POSITIONAL:
            max_pos = 10 ** 9
        elif p.kind == p.KEYWORD_ONLY and p.default is p.empty:
            return False
    return required <= n <= max_pos


def _run_cases(fn, case_specs, values_match, captured):
    """Run one candidate function over every (label, make_args, expected, atol)."""
    out = []
    for label, make_args, expected, atol in case_specs:
        with contextlib.redirect_stdout(captured):
            try:
                got = fn(*make_args())
            except NotImplementedError:
                out.append({"label": label, "status": "TODO"})
                continue
            except Exception:
                tb = traceback.format_exc().strip().splitlines()
                out.append({"label": label, "status": "ERROR", "error": "\n".join(tb[-3:])})
                continue
        if values_match(expected, got, atol=atol, rtol=atol):
            out.append({"label": label, "status": "PASS"})
        else:
            out.append({"label": label, "status": "FAIL",
                        "expected": _preview(expected), "got": _preview(got)})
    return out


def grade_python(domain, fn_name, code):
    """Grade a submission on RESULTS, not names.

    The user's code is exec'd, then every function it defines is a candidate;
    the one whose outputs best match the reference answers is graded (a
    function named `fn_name` is tried first, but any name works).
    Returns (cases, stdout, graded_fn).
    """
    import numpy as np
    import pandas as pd
    import run_tests as RT

    sol = importlib.import_module(f"solutions_{domain}")
    captured = io.StringIO()
    ns = {"np": np, "pd": pd, "numpy": np, "pandas": pd, "__name__": "submission"}

    with contextlib.redirect_stdout(captured):
        try:
            exec(code, ns)
        except Exception:
            tb = traceback.format_exc().strip().splitlines()
            return ([{"label": "your code", "status": "ERROR",
                      "error": "\n".join(tb[-3:])}], captured.getvalue(), None)

    # Build the case specs (expected answers) once.
    case_specs, seen = [], 0
    for name, make_args in RT.TESTS[domain]:
        if name != fn_name:
            continue
        seen += 1
        atol = RT.LOOSE.get(name, 1e-6)
        case_specs.append((f"case {seen}", make_args,
                           getattr(sol, name)(*make_args()), atol))
    n_args = len(case_specs[0][1]())

    # Candidates: every function DEFINED BY the submission (imports excluded),
    # exact-name match first, then most-recently-defined first.
    defined = [(k, v) for k, v in ns.items()
               if callable(v) and getattr(v, "__module__", None) == "submission"
               and not k.startswith("_")]
    candidates = [(k, v) for k, v in defined
                  if k == fn_name and _accepts_n_positional(v, n_args)]
    candidates += [(k, v) for k, v in reversed(defined)
                   if k != fn_name and _accepts_n_positional(v, n_args)]

    if not candidates:
        return ([{"label": "your code", "status": "ERROR",
                  "error": f"No function taking {n_args} argument(s) found — "
                           "define one (any name works; results are what's graded)."}],
                captured.getvalue(), None)

    best = None   # (n_pass, n_attempted, cases, name)
    for name, fn in candidates:
        cases = _run_cases(fn, case_specs, RT.values_match, captured)
        n_pass = sum(1 for c in cases if c["status"] == "PASS")
        n_att = sum(1 for c in cases if c["status"] != "TODO")
        if best is None or (n_pass, n_att) > (best[0], best[1]):
            best = (n_pass, n_att, cases, name)
        if n_pass == len(cases):
            break
    return best[2], captured.getvalue(), best[3]


# --------------------------------------------------------------------------- #
# Grading — SQL (safe to run in-process)                                       #
# --------------------------------------------------------------------------- #

def _build_db(schema_file):
    conn = sqlite3.connect(":memory:", check_same_thread=False)
    with open(os.path.join(SQL_DIR, schema_file)) as f:
        conn.executescript(f.read())
    return conn


def _sql_set(set_id):
    for s in SQL_SETS:
        if s[0] == set_id:
            return s
    raise KeyError(set_id)


def run_sql(set_id, query):
    """Run an arbitrary query against the set's sandbox. -> (cols, rows) or raises."""
    _, _, _, _, _, schema_file = _sql_set(set_id)
    conn = _build_db(schema_file)
    try:
        cur = conn.execute(query)
        cols = [d[0] for d in cur.description] if cur.description else []
        return cols, cur.fetchall()
    finally:
        conn.close()


def schema_tables(set_id):
    """-> list of (table_name, cols, rows) for the sandbox database."""
    _, _, _, _, _, schema_file = _sql_set(set_id)
    conn = _build_db(schema_file)
    try:
        names = [r[0] for r in conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name")]
        out = []
        for t in names:
            cur = conn.execute(f"SELECT * FROM {t}")
            out.append((t, [d[0] for d in cur.description], cur.fetchall()))
        return out
    finally:
        conn.close()


def grade_sql(set_id, qid, query):
    """-> dict with status / expected / got, ready for the UI."""
    _, _, runner_mod, _, _, schema_file = _sql_set(set_id)
    runner = importlib.import_module(runner_mod)
    sol_sql, order_sensitive = runner.SOLUTIONS[qid]

    conn = _build_db(schema_file)
    try:
        cur = conn.execute(sol_sql)
        ecols = [d[0] for d in cur.description]
        expected = cur.fetchall()
        try:
            cur = conn.execute(query)
            gcols = [d[0] for d in cur.description] if cur.description else []
            got = cur.fetchall()
        except Exception as e:
            return {"status": "ERROR", "error": f"{type(e).__name__}: {e}"}
        ok = runner.same(expected, got, order_sensitive)
        return {"status": "PASS" if ok else "FAIL",
                "order_sensitive": order_sensitive,
                "expected_cols": ecols, "expected_rows": expected,
                "got_cols": gcols or ecols, "got_rows": got}
    finally:
        conn.close()


# --------------------------------------------------------------------------- #
# Progress persistence                                                         #
# --------------------------------------------------------------------------- #

def load_progress():
    try:
        with open(PROGRESS_PATH) as f:
            return json.load(f)
    except Exception:
        return {}


def save_progress(progress):
    with open(PROGRESS_PATH, "w") as f:
        json.dump(progress, f, indent=1)


# --------------------------------------------------------------------------- #
# CLI (subprocess entry point for isolated python grading)                     #
# --------------------------------------------------------------------------- #

if __name__ == "__main__":
    if len(sys.argv) == 4 and sys.argv[1] == "grade_py":
        code = sys.stdin.read()
        cases, stdout, graded_fn = grade_python(sys.argv[2], sys.argv[3], code)
        print(json.dumps({"cases": cases, "stdout": stdout, "graded_fn": graded_fn}))
    else:
        print("usage: python app_core.py grade_py <domain> <fn_name>  (code on stdin)",
              file=sys.stderr)
        sys.exit(1)
