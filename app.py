"""
Prep Kit web app.

    .venv/bin/streamlit run app.py

Flow: log in (or create an account), pick a career track, practice. The left
pane shows the problem statement (plus schema for SQL), the right pane holds
the editor, test results with expected next to yours, and the solution
reveal. Accounts, career choice and progress live in data/prepkit.db.
"""

import html
import json
import subprocess
import sys
import time

from streamlit import runtime

if not runtime.exists():
    print()
    print("Prep Kit is a Streamlit app, so plain `python app.py` will not start it.")
    print()
    print("From the project folder run:")
    print()
    print("    streamlit run app.py")
    print()
    print("or, if you installed the requirements into the bundled virtual")
    print("environment:")
    print()
    print("    .venv/bin/streamlit run app.py")
    print()
    print("Then open http://localhost:8501 in your browser.")
    sys.exit(1)

import pandas as pd
import streamlit as st
from streamlit_ace import st_ace

from src import ROOT, auth, database, engine as core, tracks

st.set_page_config(page_title="Prep Kit", layout="wide",
                   initial_sidebar_state="expanded")

ACCENT = "#2ec866"

st.markdown(f"""
<style>
  .block-container {{ padding-top: 1.2rem; padding-bottom: 2rem; }}
  .statement {{
      background: rgba(46, 200, 102, 0.05);
      border: 1px solid rgba(46, 200, 102, 0.25);
      border-radius: 8px; padding: 14px 18px; line-height: 1.55;
      white-space: pre-wrap; font-size: 0.95rem;
  }}
  .chip {{
      display: inline-block; padding: 2px 10px; margin-right: 6px;
      border-radius: 999px; font-size: 0.75rem; font-weight: 600;
      background: rgba(46, 200, 102, 0.15); color: {ACCENT};
      border: 1px solid rgba(46, 200, 102, 0.4);
  }}
  .chip.grey {{ background: rgba(140,140,140,.15); color: #aaa; border-color: rgba(140,140,140,.4); }}
  div[data-testid="stSidebarUserContent"] {{ padding-top: 0.5rem; }}
</style>
""", unsafe_allow_html=True)

database.init_db()


# Screen 1: log in or create an account

def account_screen():
    st.title("Prep Kit")
    st.write("Practice for data science, machine learning and software "
             "engineering interviews. Log in to keep your progress.")
    login_tab, signup_tab = st.tabs(["Log in", "Create account"])

    with login_tab:
        with st.form("login"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            if st.form_submit_button("Log in", type="primary"):
                user, err = auth.login(username, password)
                if err:
                    st.error(err)
                else:
                    st.session_state.user = user
                    st.rerun()

    with signup_tab:
        with st.form("signup"):
            username = st.text_input("Pick a username")
            password = st.text_input("Pick a password", type="password")
            confirm = st.text_input("Repeat the password", type="password")
            if st.form_submit_button("Create account", type="primary"):
                if password != confirm:
                    st.error("The passwords do not match.")
                else:
                    user, err = auth.register(username, password)
                    if err:
                        st.error(err)
                    else:
                        st.session_state.user = user
                        st.rerun()


# Screen 2: pick a track for this session

def track_screen(user):
    st.title(f"Welcome, {user['username']}")
    st.write("Pick a track for this session. Your choice is saved as your "
             "career preference, and you can switch any time from the sidebar.")

    ids = [t["id"] for t in tracks.TRACKS]
    saved = user.get("career_track")
    default = ids.index(saved) if saved in ids else 0
    choice = st.radio(
        "Track", ids, index=default,
        format_func=lambda tid: tracks.get(tid)["label"],
        captions=[t["blurb"] for t in tracks.TRACKS],
    )
    if st.button("Start practicing", type="primary"):
        database.set_career_track(user["id"], choice)
        st.session_state.user["career_track"] = choice
        st.session_state.track = choice
        st.rerun()


if "user" not in st.session_state:
    account_screen()
    st.stop()

USER = st.session_state.user

if "track" not in st.session_state:
    track_screen(USER)
    st.stop()

TRACK = tracks.get(st.session_state.track)


# Problem data and per user progress

@st.cache_data
def registry():
    return core.build_registry()

ALL_PROBLEMS = registry()
PROBLEMS = [p for p in ALL_PROBLEMS if p["section"] in TRACK["sections"]]
BY_ID = {p["id"]: p for p in PROBLEMS}

if "progress" not in st.session_state:
    st.session_state.progress = database.load_progress(USER["id"])
PROGRESS = st.session_state.progress


def prog(pid):
    return PROGRESS.setdefault(pid, {})


def set_saved(pid, **kw):
    prog(pid).update(kw)
    database.save_progress(USER["id"], pid, **kw)


def status_icon(pid):
    s = prog(pid).get("status")
    return {"solved": "✅", "attempted": "🟡"}.get(s, "⚪")


# Sidebar: account, track, section and problem picker

st.sidebar.markdown(f"## Prep Kit")
st.sidebar.caption(f"{USER['username']} · {TRACK['label']}")

a_col, b_col = st.sidebar.columns(2)
if a_col.button("Switch track", use_container_width=True):
    st.session_state.pop("track", None)
    st.rerun()
if b_col.button("Log out", use_container_width=True):
    for key in ("user", "track", "progress"):
        st.session_state.pop(key, None)
    st.rerun()

solved = sum(1 for p in PROBLEMS if prog(p["id"]).get("status") == "solved")
st.sidebar.progress(solved / len(PROBLEMS), text=f"**{solved} / {len(PROBLEMS)} solved**")

SECTIONS = [s for s in core.SECTIONS if s[0] in TRACK["sections"]]

section_labels = []
for sec_id, label, _kind in SECTIONS:
    n = sum(1 for p in PROBLEMS if p["section"] == sec_id)
    k = sum(1 for p in PROBLEMS
            if p["section"] == sec_id and prog(p["id"]).get("status") == "solved")
    section_labels.append(f"{label}  ({k}/{n})")

sec_idx = st.sidebar.radio("Topic", range(len(SECTIONS)),
                           format_func=lambda i: section_labels[i],
                           label_visibility="collapsed")
sec_id, sec_label, sec_kind = SECTIONS[sec_idx]
sec_problems = [p for p in PROBLEMS if p["section"] == sec_id]

st.sidebar.markdown("---")
pid = st.sidebar.radio(
    "Problem", [p["id"] for p in sec_problems],
    format_func=lambda i: f"{status_icon(i)} {BY_ID[i]['title']}",
    key=f"picker_{sec_id}", label_visibility="collapsed",
)
P = BY_ID[pid]

st.sidebar.markdown("---")
st.sidebar.caption("✅ solved 🟡 attempted ⚪ not started. Code autosaves "
                   "to your account.")


# Grading helpers

def run_python_tests(problem, code):
    try:
        r = subprocess.run(
            [sys.executable, "-m", "src.engine", "grade_py",
             problem["section"], problem["fn"]],
            input=code, capture_output=True, text=True, timeout=25, cwd=ROOT,
        )
        if r.returncode != 0:
            return {"cases": [{"label": "grader", "status": "ERROR",
                               "error": r.stderr.strip()[-800:]}], "stdout": ""}
        return json.loads(r.stdout)
    except subprocess.TimeoutExpired:
        return {"cases": [{"label": "all cases", "status": "ERROR",
                           "error": "Timed out after 25s. Infinite loop?"}], "stdout": ""}


def grade(problem, code):
    graded_fn = None
    if problem["kind"] == "python":
        out = run_python_tests(problem, code)
        cases, stdout = out["cases"], out.get("stdout", "")
        graded_fn = out.get("graded_fn")
    else:
        r = core.grade_sql(problem["section"], problem["qid"], code)
        cases, stdout = [dict(r, label="query")], ""
    statuses = [c["status"] for c in cases]
    all_pass = statuses and all(s == "PASS" for s in statuses)
    return cases, stdout, all_pass, graded_fn


# Main layout

left, right = st.columns([5, 7], gap="large")

with left:
    st.markdown(f"### {P['title']}")
    kind_chip = "Python · " + P["section_label"] if P["kind"] == "python" else P["section_label"]
    cases_chip = f"{P['n_cases']} test case{'s' if P['n_cases'] > 1 else ''}"
    st.markdown(f"<span class='chip'>{kind_chip}</span>"
                f"<span class='chip grey'>{cases_chip}</span>",
                unsafe_allow_html=True)
    st.markdown("")
    if P.get("rich"):
        with st.container(border=True):
            st.markdown(P["statement"])
    else:
        st.markdown(f"<div class='statement'>{html.escape(P['statement'])}</div>",
                    unsafe_allow_html=True)

    if P["kind"] == "sql":
        with st.expander("Database schema and data"):
            for tname, cols, rows in core.schema_tables(P["section"]):
                st.markdown(f"**{tname}** ({len(rows)} rows)")
                st.dataframe(pd.DataFrame(rows, columns=cols),
                             hide_index=True, height=min(38 + 35 * len(rows), 250))
        with st.expander("Scratch query (explore the data)"):
            scratch = st.text_area("SQL", key=f"scratch_{P['section']}",
                                   placeholder="SELECT * FROM ...",
                                   label_visibility="collapsed", height=90)
            if st.button("Run query", key=f"scratch_btn_{P['section']}") and scratch.strip():
                try:
                    cols, rows = core.run_sql(P["section"], scratch)
                    st.dataframe(pd.DataFrame(rows, columns=cols), hide_index=True)
                    st.caption(f"{len(rows)} rows")
                except Exception as e:
                    st.error(f"SQL error: {e}")

    with st.expander("Reveal reference solution"):
        if st.checkbox("Yes, show me. I've genuinely tried.", key=f"peek_{pid}"):
            st.code(core.get_solution(P), language=P["language"])
            st.caption("Redo it from scratch later, no peeking on the second pass.")


with right:
    nonce = st.session_state.get(f"nonce_{pid}", 0)
    initial = prog(pid).get("code") or P["stub"]
    code = st_ace(
        value=initial,
        language="python" if P["kind"] == "python" else "sql",
        theme="tomorrow_night",
        font_size=14, tab_size=4, wrap=False,
        auto_update=True, show_print_margin=False,
        min_lines=18, max_lines=32,
        key=f"editor_{pid}_{nonce}",
    )
    code = code if code is not None else initial

    if code.strip() and code != P["stub"] and code != prog(pid).get("code"):
        set_saved(pid, code=code)

    b1, b2, _sp = st.columns([2, 2, 5])
    run_clicked = b1.button("Run tests", type="primary", key=f"run_{pid}",
                            use_container_width=True)
    if b2.button("Reset", key=f"reset_{pid}", use_container_width=True):
        prog(pid).pop("code", None)
        prog(pid).pop("status", None)
        st.session_state.pop(f"results_{pid}", None)
        database.clear_progress(USER["id"], pid)
        st.session_state[f"nonce_{pid}"] = nonce + 1
        st.rerun()

    if P["kind"] == "python":
        st.caption("Graded on **results**, not names. Call your function "
                   "anything; it just has to return the right answers.")
    else:
        st.caption("Graded on **row values**. Your column aliases don't have "
                   "to match.")

    if run_clicked:
        with st.spinner("Running tests..."):
            t0 = time.time()
            cases, stdout, all_pass, graded_fn = grade(P, code)
        st.session_state[f"results_{pid}"] = {
            "cases": cases, "stdout": stdout, "graded_fn": graded_fn,
            "all_pass": all_pass, "secs": time.time() - t0,
        }
        set_saved(pid, code=code, status="solved" if all_pass else "attempted")
        st.rerun()  # refresh sidebar icons

    res = st.session_state.get(f"results_{pid}")
    if res:
        n_pass = sum(1 for c in res["cases"] if c["status"] == "PASS")
        n_all = len(res["cases"])
        if res["all_pass"]:
            st.success(f"**Accepted**: {n_pass}/{n_all} test cases passed "
                       f"({res['secs']:.1f}s)")
        else:
            st.error(f"**{n_pass}/{n_all} test cases passed** ({res['secs']:.1f}s)")
        if res.get("graded_fn") and res["graded_fn"] != P.get("fn"):
            st.caption(f"Graded your function `{res['graded_fn']}`.")

        for c in res["cases"]:
            icon = {"PASS": "✅", "FAIL": "❌", "ERROR": "💥", "TODO": "⚪"}[c["status"]]
            with st.container(border=True):
                st.markdown(f"{icon} **{c['label']}**: {c['status']}")
                if c["status"] == "ERROR":
                    st.code(c.get("error", ""), language="text")
                elif c["status"] == "TODO":
                    st.caption("Still raising NotImplementedError. Write your solution.")
                elif c["status"] == "FAIL":
                    if "expected_rows" in c:   # SQL: show tables side by side
                        e_col, g_col = st.columns(2)
                        order = "row order matters" if c.get("order_sensitive") else "any row order"
                        e_col.markdown(f"**Expected** *({order})*")
                        e_col.dataframe(pd.DataFrame(c["expected_rows"],
                                                     columns=c["expected_cols"]),
                                        hide_index=True)
                        g_col.markdown("**Your result**")
                        g_col.dataframe(pd.DataFrame(c["got_rows"],
                                                     columns=c["got_cols"]),
                                        hide_index=True)
                    else:
                        st.markdown("**Expected**")
                        st.code(c.get("expected", ""), language="text")
                        st.markdown("**Your output**")
                        st.code(c.get("got", ""), language="text")

        if res.get("stdout"):
            with st.expander("Console output (your prints)"):
                st.code(res["stdout"], language="text")
